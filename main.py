"""مدقق أرقام الهاتف — النافذة الرئيسية."""

import csv
import sys
from datetime import datetime
from pathlib import Path

from PySide6.QtCore import (
    QObject,
    QRunnable,
    QSettings,
    QSortFilterProxyModel,
    Qt,
    QThreadPool,
    QTimer,
    QUrl,
    Signal,
)
from PySide6.QtGui import QDesktopServices, QStandardItem, QStandardItemModel
from PySide6.QtWidgets import (
    QAbstractItemView,
    QApplication,
    QDialog,
    QFileDialog,
    QLabel,
    QMainWindow,
    QMessageBox,
)

from core.update_scheduler import should_check
from core.updater import UpdateCheckResult, check_for_update
from core.validator import validate_phone
from storage.db import HistoryDB, HistoryEntry
from ui.details_dialog_ui import Ui_DetailsDialog
from ui.ui_main import Ui_MainWindow
from version import GITHUB_REPO, __version__

SETTINGS_ORG = "PhoneValidator"
SETTINGS_APP = "App"
KEY_LAST_CHECK = "updater/last_check"
KEY_LAST_SEEN = "updater/last_seen_version"

COLUMNS = ["التاريخ", "الرقم", "الحالة", "الدولة", "المشغل", "ملاحظة"]
COL_DATE, COL_RAW, COL_STATUS, COL_COUNTRY, COL_OPERATOR, COL_NOTE = range(len(COLUMNS))
ROLE_ENTRY_ID = Qt.UserRole
ROLE_IS_VALID = Qt.UserRole + 1


class HistoryFilterProxy(QSortFilterProxyModel):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._search = ""
        self._validity = "all"
        self.setSortRole(Qt.DisplayRole)
        self.setDynamicSortFilter(True)

    def set_search(self, text: str):
        self._search = (text or "").strip().lower()
        self.invalidateFilter()

    def set_validity(self, mode: str):
        self._validity = mode
        self.invalidateFilter()

    def filterAcceptsRow(self, source_row, source_parent):
        model = self.sourceModel()
        if model is None:
            return True
        if self._search:
            haystack = ""
            for col in (COL_RAW, COL_COUNTRY, COL_OPERATOR, COL_NOTE):
                idx = model.index(source_row, col, source_parent)
                haystack += " " + str(model.data(idx, Qt.DisplayRole) or "")
            if self._search not in haystack.lower():
                return False
        if self._validity != "all":
            idx = model.index(source_row, COL_STATUS, source_parent)
            is_valid = bool(model.data(idx, ROLE_IS_VALID))
            if self._validity == "valid" and not is_valid:
                return False
            if self._validity == "invalid" and is_valid:
                return False
        return True


class DetailsDialog(QDialog):
    note_saved = Signal(int)

    def __init__(self, entry: HistoryEntry, db: HistoryDB, parent=None):
        super().__init__(parent)
        self.ui = Ui_DetailsDialog()
        self.ui.setupUi(self)
        self._entry = entry
        self._db = db
        self._populate()
        self._connect_signals()

    def _populate(self):
        e = self._entry
        self.ui.value_raw.setText(e.raw_number or "-")
        self.ui.value_status.setText("✅ صالح" if e.is_valid else "❌ غير صالح")
        self.ui.value_country.setText(e.country or "-")
        self.ui.value_operator.setText(e.operator or "-")
        self.ui.value_formatted.setText(e.formatted or "-")
        self.ui.value_date.setText(e.created_at or "-")
        self.ui.note_edit.setPlainText(e.note or "")
        self.ui.save_note_btn.setEnabled(False)
        self.ui.save_note_btn.setText("حفظ الملاحظة")
        self.ui.note_edit.textChanged.connect(lambda: self.ui.save_note_btn.setEnabled(True))

    def _connect_signals(self):
        self.ui.copy_btn.clicked.connect(self._on_copy)
        self.ui.close_btn.clicked.connect(self.accept)
        self.ui.save_note_btn.clicked.connect(self._on_save_note)

    def _on_copy(self):
        QApplication.clipboard().setText(self._entry.formatted or self._entry.raw_number)
        self.ui.copy_btn.setText("تم النسخ ✓")
        self.ui.copy_btn.setEnabled(False)

    def _on_save_note(self):
        note = self.ui.note_edit.toPlainText().strip() or None
        self._db.update_note(self._entry.id, note)
        self._entry.note = note
        self.note_saved.emit(self._entry.id)
        self.ui.save_note_btn.setText("تم الحفظ ✓")
        self.ui.save_note_btn.setEnabled(False)


class _UpdateSignals(QObject):
    done = Signal(object)


class UpdateCheckWorker(QRunnable):
    def __init__(self, repo: str, current_version: str):
        super().__init__()
        self._repo = repo
        self._current = current_version
        self.signals = _UpdateSignals()

    def run(self):
        try:
            result = check_for_update(self._repo, self._current)
        except Exception as e:
            result = UpdateCheckResult(
                status="network_error",
                current_version=self._current,
                message=f"خطأ غير متوقع: {type(e).__name__}",
            )
        self.signals.done.emit(result)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.db = HistoryDB()
        self._settings = QSettings(SETTINGS_ORG, SETTINGS_APP)
        self._pending_update = None
        self._update_worker = None

        self._setup_model()
        self._setup_timers()
        self._populate_countries_and_filters()
        self._connect_signals()
        self._reload_from_db()
        self._setup_version_indicator()
        self._maybe_auto_check_update()

    def _setup_model(self):
        self.model = QStandardItemModel(0, len(COLUMNS), self)
        self.model.setHorizontalHeaderLabels(COLUMNS)
        self.proxy = HistoryFilterProxy(self)
        self.proxy.setSourceModel(self.model)

        table = self.ui.history_table
        table.setModel(self.proxy)
        table.setSortingEnabled(True)
        table.setSelectionBehavior(QAbstractItemView.SelectRows)
        table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        table.horizontalHeader().setStretchLastSection(True)
        table.sortByColumn(COL_DATE, Qt.DescendingOrder)

    def _setup_timers(self):
        self._pending_search = ""
        self._search_timer = QTimer(self)
        self._search_timer.setSingleShot(True)
        self._search_timer.setInterval(150)
        self._search_timer.timeout.connect(self._apply_search)

    def _populate_countries_and_filters(self):
        self.ui.country_combo.addItems(
            ["TN", "MA", "DZ", "EG", "SA", "AE", "FR", "DE", "GB", "US", "TR", "IN"]
        )
        self.ui.filter_combo.addItems(["الكل", "صالح فقط", "غير صالح فقط"])

    def _connect_signals(self):
        self.ui.validate_btn.clicked.connect(self.on_validate)
        self.ui.phone_input.returnPressed.connect(self.on_validate)
        self.ui.clear_btn.clicked.connect(self.on_clear)
        self.ui.delete_selected_btn.clicked.connect(self.on_delete_selected)
        self.ui.search_input.textChanged.connect(self.on_search_changed)
        self.ui.filter_combo.currentIndexChanged.connect(self.on_filter_changed)
        self.ui.view_details_btn.clicked.connect(self.on_view_details)
        self.ui.history_table.doubleClicked.connect(self._open_details_for_index)
        self.ui.export_btn.clicked.connect(self.on_export_csv)
        self.ui.check_update_btn.clicked.connect(self.on_check_update)

    def _reload_from_db(self):
        self.model.removeRows(0, self.model.rowCount())
        for entry in self.db.all():
            self.model.appendRow(self._make_row(entry))
        self._update_status()

    def _make_row(self, entry: HistoryEntry):
        date_item = QStandardItem(entry.created_at)
        raw_item = QStandardItem(entry.raw_number)
        raw_item.setData(entry.id, ROLE_ENTRY_ID)
        status_item = QStandardItem("✅ صالح" if entry.is_valid else "❌ غير صالح")
        status_item.setData(entry.is_valid, ROLE_IS_VALID)
        country_item = QStandardItem(entry.country or "-")
        operator_item = QStandardItem(entry.operator or "-")
        note_item = QStandardItem(self._note_preview(entry.note))
        return [date_item, raw_item, status_item, country_item, operator_item, note_item]

    @staticmethod
    def _note_preview(note: str) -> str:
        if not note:
            return "-"
        first = note.split("\n")[0].strip()
        return "📝 " + (first[:40] + "…" if len(first) > 40 else first)

    def _setup_version_indicator(self):
        lbl = QLabel(f"v{__version__}")
        lbl.setStyleSheet("color:#888; padding:0 8px; font-family:monospace;")
        lbl.setToolTip("إصدار التطبيق")
        self.statusBar().addPermanentWidget(lbl)
        self.setWindowTitle(f"{self.windowTitle()} — v{__version__}")

    # ============ Validation ============
    def on_validate(self):
        raw = self.ui.phone_input.text().strip()
        region = self.ui.country_combo.currentText()
        result = validate_phone(raw, region)

        if result.is_valid:
            text = (
                f"{result.message}\nالدولة: {result.country}\n"
                f"المشغل: {result.operator}\nالتنسيق: {result.formatted}"
            )
        else:
            text = result.message
        self.ui.result_label.setText(text)

        entry = self.db.add(
            raw_number=raw,
            is_valid=result.is_valid,
            country=result.country,
            operator=result.operator,
            formatted=result.formatted,
        )
        self.model.insertRow(0, self._make_row(entry))
        self._update_status()

    # ============ Search/Filter ============
    def on_search_changed(self, text: str):
        self._pending_search = text
        self._search_timer.start()

    def _apply_search(self):
        self.proxy.set_search(self._pending_search)
        self._update_status()

    def on_filter_changed(self, index: int):
        self.proxy.set_validity(["all", "valid", "invalid"][index])
        self._update_status()

    # ============ Details ============
    def on_view_details(self):
        self._open_details_for_index(self.ui.history_table.currentIndex())

    def _open_details_for_index(self, proxy_index):
        if not proxy_index.isValid():
            return
        source_idx = self.proxy.mapToSource(proxy_index)
        raw_item = self.model.item(source_idx.row(), COL_RAW)
        if raw_item is None:
            return
        entry_id = raw_item.data(ROLE_ENTRY_ID)
        if entry_id is None:
            return
        entry = self.db.get(entry_id)
        if entry is None:
            QMessageBox.warning(self, "خطأ", "لم يتم العثور على السجل.")
            return
        dialog = DetailsDialog(entry, self.db, self)
        dialog.note_saved.connect(lambda eid: self._refresh_note_row(eid))
        dialog.exec()

    def _refresh_note_row(self, entry_id: int):
        entry = self.db.get(entry_id)
        if entry is None:
            return
        for row in range(self.model.rowCount()):
            item = self.model.item(row, COL_RAW)
            if item and item.data(ROLE_ENTRY_ID) == entry_id:
                self.model.item(row, COL_NOTE).setText(self._note_preview(entry.note))
                break
        self._update_status()

    # ============ Delete/Clear ============
    def on_delete_selected(self):
        proxy_idx = self.ui.history_table.currentIndex()
        if not proxy_idx.isValid():
            QMessageBox.information(self, "تنبيه", "اختر صفًا أولًا")
            return
        source_idx = self.proxy.mapToSource(proxy_idx)
        raw_item = self.model.item(source_idx.row(), COL_RAW)
        entry_id = raw_item.data(ROLE_ENTRY_ID) if raw_item else None
        if entry_id is None:
            return
        if (
            QMessageBox.question(
                self,
                "تأكيد",
                "هل تريد حذف هذا السجل؟",
                QMessageBox.Yes | QMessageBox.No,
            )
            == QMessageBox.Yes
        ):
            self.db.delete(entry_id)
            self.model.removeRow(source_idx.row())
            self._update_status()

    def on_clear(self):
        if self.model.rowCount() == 0:
            return
        if (
            QMessageBox.question(
                self,
                "تأكيد",
                "هل تريد مسح كل السجل؟",
                QMessageBox.Yes | QMessageBox.No,
            )
            == QMessageBox.Yes
        ):
            self.db.clear()
            self._reload_from_db()

    # ============ CSV Export ============
    def on_export_csv(self):
        if self.proxy.rowCount() == 0:
            QMessageBox.information(self, "تنبيه", "لا توجد نتائج للتصدير")
            return
        path, _ = QFileDialog.getSaveFileName(
            self,
            "حفظ CSV",
            str(Path.home() / "history.csv"),
            "CSV Files (*.csv)",
        )
        if not path:
            return
        if not path.lower().endswith(".csv"):
            path += ".csv"

        all_entries = {e.id: e for e in self.db.all()}
        headers = [
            "التاريخ",
            "الرقم المدخل",
            "التنسيق الدولي",
            "الحالة",
            "الدولة",
            "المشغل",
            "ملاحظة",
        ]
        try:
            with open(path, "w", encoding="utf-8-sig", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(headers)
                for proxy_row in range(self.proxy.rowCount()):
                    source_idx = self.proxy.mapToSource(self.proxy.index(proxy_row, 0))
                    raw_item = self.model.item(source_idx.row(), COL_RAW)
                    eid = raw_item.data(ROLE_ENTRY_ID) if raw_item else None
                    e = all_entries.get(eid)
                    if e is None:
                        continue
                    writer.writerow(
                        [
                            e.created_at,
                            e.raw_number,
                            e.formatted or "",
                            "صالح" if e.is_valid else "غير صالح",
                            e.country or "",
                            e.operator or "",
                            e.note or "",
                        ]
                    )
        except OSError as ex:
            QMessageBox.critical(self, "خطأ", f"تعذّر حفظ الملف:\n{ex}")
            return
        QMessageBox.information(self, "تم", f"تم تصدير {self.proxy.rowCount()} سجل إلى:\n{path}")

    # ============ Updates ============
    def _maybe_auto_check_update(self):
        last = self._settings.value(KEY_LAST_CHECK, "")
        if not should_check(last):
            seen = self._settings.value(KEY_LAST_SEEN, "")
            if seen:
                self._show_pending_update_badge(seen)
            return
        self._settings.setValue(KEY_LAST_CHECK, datetime.now().isoformat())
        QTimer.singleShot(2000, lambda: self._start_update_check(silent=True))

    def on_check_update(self):
        if self._pending_update is not None:
            self._show_update_dialog(self._pending_update)
            return
        self._start_update_check(silent=False)

    def _start_update_check(self, silent: bool):
        btn = self.ui.check_update_btn
        btn.setEnabled(False)
        if not silent:
            btn.setText("جارٍ الفحص...")
        worker = UpdateCheckWorker(GITHUB_REPO, __version__)
        worker.signals.done.connect(lambda r: self._on_update_check_done(r, silent=silent))
        self._update_worker = worker
        QThreadPool.globalInstance().start(worker)

    def _on_update_check_done(self, result, silent: bool):
        btn = self.ui.check_update_btn
        btn.setEnabled(True)
        btn.setText("فحص التحديثات")
        if silent:
            if result.status == "newer":
                seen = self._settings.value(KEY_LAST_SEEN, "")
                if seen != result.latest_version:
                    self._pending_update = result
                    self._show_pending_update_badge(result.latest_version)
            return
        if result.status == "newer":
            self._show_update_dialog(result)
        elif result.status == "current":
            QMessageBox.information(self, "التحديثات", result.message)
        else:
            QMessageBox.warning(self, "التحديثات", result.message)

    def _show_pending_update_badge(self, version: str):
        btn = self.ui.check_update_btn
        btn.setText(f"🎉 تحديث {version}")
        btn.setToolTip(f"إصدار جديد متوفر: {version}\nإصدارك الحالي: {__version__}\nاضغط للتفاصيل.")
        btn.setStyleSheet("QPushButton { color: #1a73e8; font-weight: bold; }")

    def _show_update_dialog(self, result):
        answer = QMessageBox.question(
            self,
            "تحديث متوفر",
            f"🎉 إصدار جديد متوفر: {result.latest_version}\n"
            f"لديك حاليًا: {result.current_version}\n\n"
            f"هل تريد فتح صفحة الإصدار في المتصفح؟",
            QMessageBox.Yes | QMessageBox.No,
        )
        if answer == QMessageBox.Yes and result.html_url:
            QDesktopServices.openUrl(QUrl(result.html_url))
            self._settings.setValue(KEY_LAST_SEEN, result.latest_version)
            self._pending_update = None
            self.ui.check_update_btn.setText("فحص التحديثات")
            self.ui.check_update_btn.setStyleSheet("")

    def _update_status(self):
        visible = self.proxy.rowCount()
        total = self.model.rowCount()
        self.statusBar().showMessage(f"عرض {visible} من {total} سجل")


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
