# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QSpacerItem, QStatusBar,
    QTableView, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(950, 700)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.rootLayout = QVBoxLayout(self.centralwidget)
        self.rootLayout.setObjectName(u"rootLayout")
        self.inputLayout = QHBoxLayout()
        self.inputLayout.setObjectName(u"inputLayout")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")

        self.inputLayout.addWidget(self.label)

        self.country_combo = QComboBox(self.centralwidget)
        self.country_combo.setObjectName(u"country_combo")
        self.country_combo.setMinimumWidth(90)

        self.inputLayout.addWidget(self.country_combo)

        self.phone_input = QLineEdit(self.centralwidget)
        self.phone_input.setObjectName(u"phone_input")

        self.inputLayout.addWidget(self.phone_input)

        self.validate_btn = QPushButton(self.centralwidget)
        self.validate_btn.setObjectName(u"validate_btn")
        self.validate_btn.setMinimumWidth(100)

        self.inputLayout.addWidget(self.validate_btn)


        self.rootLayout.addLayout(self.inputLayout)

        self.result_label = QLabel(self.centralwidget)
        self.result_label.setObjectName(u"result_label")
        self.result_label.setWordWrap(True)
        self.result_label.setMinimumHeight(90)
        self.result_label.setStyleSheet(u"background-color:#f5f5f5; border:1px solid #ccc; border-radius:6px; padding:10px; font-size:14px;")

        self.rootLayout.addWidget(self.result_label)

        self.searchLayout = QHBoxLayout()
        self.searchLayout.setObjectName(u"searchLayout")
        self.search_label = QLabel(self.centralwidget)
        self.search_label.setObjectName(u"search_label")

        self.searchLayout.addWidget(self.search_label)

        self.search_input = QLineEdit(self.centralwidget)
        self.search_input.setObjectName(u"search_input")
        self.search_input.setClearButtonEnabled(True)

        self.searchLayout.addWidget(self.search_input)

        self.filter_label = QLabel(self.centralwidget)
        self.filter_label.setObjectName(u"filter_label")

        self.searchLayout.addWidget(self.filter_label)

        self.filter_combo = QComboBox(self.centralwidget)
        self.filter_combo.setObjectName(u"filter_combo")
        self.filter_combo.setMinimumWidth(120)

        self.searchLayout.addWidget(self.filter_combo)


        self.rootLayout.addLayout(self.searchLayout)

        self.history_table = QTableView(self.centralwidget)
        self.history_table.setObjectName(u"history_table")
        self.history_table.setAlternatingRowColors(True)
        self.history_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.history_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.history_table.setSortingEnabled(True)

        self.rootLayout.addWidget(self.history_table)

        self.actionsLayout = QHBoxLayout()
        self.actionsLayout.setObjectName(u"actionsLayout")
        self.delete_selected_btn = QPushButton(self.centralwidget)
        self.delete_selected_btn.setObjectName(u"delete_selected_btn")

        self.actionsLayout.addWidget(self.delete_selected_btn)

        self.view_details_btn = QPushButton(self.centralwidget)
        self.view_details_btn.setObjectName(u"view_details_btn")

        self.actionsLayout.addWidget(self.view_details_btn)

        self.clear_btn = QPushButton(self.centralwidget)
        self.clear_btn.setObjectName(u"clear_btn")

        self.actionsLayout.addWidget(self.clear_btn)

        self.export_btn = QPushButton(self.centralwidget)
        self.export_btn.setObjectName(u"export_btn")

        self.actionsLayout.addWidget(self.export_btn)

        self.check_update_btn = QPushButton(self.centralwidget)
        self.check_update_btn.setObjectName(u"check_update_btn")
        self.check_update_btn.setMinimumWidth(130)

        self.actionsLayout.addWidget(self.check_update_btn)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.actionsLayout.addItem(self.horizontalSpacer)


        self.rootLayout.addLayout(self.actionsLayout)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u0645\u062f\u0642\u0642 \u0623\u0631\u0642\u0627\u0645 \u0627\u0644\u0647\u0627\u062a\u0641 \u2014 \u0645\u0634\u0631\u0648\u0639 \u062a\u0639\u0644\u064a\u0645\u064a", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"\u0627\u0644\u062f\u0648\u0644\u0629:", None))
        self.phone_input.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u0623\u062f\u062e\u0644 \u0631\u0642\u0645 \u0627\u0644\u0647\u0627\u062a\u0641... \u0645\u062b\u0644\u0627\u064b +216 20 123 456", None))
        self.validate_btn.setText(QCoreApplication.translate("MainWindow", u"\u062a\u062d\u0642\u0642", None))
        self.result_label.setText(QCoreApplication.translate("MainWindow", u"\u0627\u0644\u0646\u062a\u064a\u062c\u0629 \u0633\u062a\u0638\u0647\u0631 \u0647\u0646\u0627", None))
        self.search_label.setText(QCoreApplication.translate("MainWindow", u"\u0628\u062d\u062b:", None))
        self.search_input.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u0627\u0628\u062d\u062b \u0641\u064a \u0627\u0644\u0631\u0642\u0645 \u0623\u0648 \u0627\u0644\u062f\u0648\u0644\u0629 \u0623\u0648 \u0627\u0644\u0645\u0634\u063a\u0644...", None))
        self.filter_label.setText(QCoreApplication.translate("MainWindow", u"\u062a\u0635\u0641\u064a\u0629:", None))
        self.delete_selected_btn.setText(QCoreApplication.translate("MainWindow", u"\u062d\u0630\u0641 \u0627\u0644\u0645\u062d\u062f\u062f", None))
        self.view_details_btn.setText(QCoreApplication.translate("MainWindow", u"\u0639\u0631\u0636 \u0627\u0644\u062a\u0641\u0627\u0635\u064a\u0644", None))
        self.clear_btn.setText(QCoreApplication.translate("MainWindow", u"\u0645\u0633\u062d \u0627\u0644\u0633\u062c\u0644", None))
        self.export_btn.setText(QCoreApplication.translate("MainWindow", u"\u062a\u0635\u062f\u064a\u0631 CSV", None))
        self.check_update_btn.setText(QCoreApplication.translate("MainWindow", u"\u0641\u062d\u0635 \u0627\u0644\u062a\u062d\u062f\u064a\u062b\u0627\u062a", None))
    # retranslateUi

