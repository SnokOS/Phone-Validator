# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'details_dialog.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QFormLayout, QGroupBox,
    QHBoxLayout, QLabel, QPlainTextEdit, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_DetailsDialog(object):
    def setupUi(self, DetailsDialog):
        if not DetailsDialog.objectName():
            DetailsDialog.setObjectName(u"DetailsDialog")
        DetailsDialog.resize(520, 500)
        self.rootLayout = QVBoxLayout(DetailsDialog)
        self.rootLayout.setObjectName(u"rootLayout")
        self.infoGroup = QGroupBox(DetailsDialog)
        self.infoGroup.setObjectName(u"infoGroup")
        self.formLayout = QFormLayout(self.infoGroup)
        self.formLayout.setObjectName(u"formLayout")
        self.title_raw = QLabel(self.infoGroup)
        self.title_raw.setObjectName(u"title_raw")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.title_raw)

        self.value_raw = QLabel(self.infoGroup)
        self.value_raw.setObjectName(u"value_raw")
        self.value_raw.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.value_raw)

        self.title_status = QLabel(self.infoGroup)
        self.title_status.setObjectName(u"title_status")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.title_status)

        self.value_status = QLabel(self.infoGroup)
        self.value_status.setObjectName(u"value_status")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.value_status)

        self.title_country = QLabel(self.infoGroup)
        self.title_country.setObjectName(u"title_country")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.title_country)

        self.value_country = QLabel(self.infoGroup)
        self.value_country.setObjectName(u"value_country")
        self.value_country.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.value_country)

        self.title_operator = QLabel(self.infoGroup)
        self.title_operator.setObjectName(u"title_operator")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.title_operator)

        self.value_operator = QLabel(self.infoGroup)
        self.value_operator.setObjectName(u"value_operator")
        self.value_operator.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.value_operator)

        self.title_formatted = QLabel(self.infoGroup)
        self.title_formatted.setObjectName(u"title_formatted")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.title_formatted)

        self.value_formatted = QLabel(self.infoGroup)
        self.value_formatted.setObjectName(u"value_formatted")
        self.value_formatted.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.value_formatted.setStyleSheet(u"font-family:monospace; font-size:14px;")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.value_formatted)

        self.title_note = QLabel(self.infoGroup)
        self.title_note.setObjectName(u"title_note")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.title_note)

        self.note_edit = QPlainTextEdit(self.infoGroup)
        self.note_edit.setObjectName(u"note_edit")
        self.note_edit.setMaximumHeight(90)

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.note_edit)

        self.title_date = QLabel(self.infoGroup)
        self.title_date.setObjectName(u"title_date")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.LabelRole, self.title_date)

        self.value_date = QLabel(self.infoGroup)
        self.value_date.setObjectName(u"value_date")

        self.formLayout.setWidget(6, QFormLayout.ItemRole.FieldRole, self.value_date)


        self.rootLayout.addWidget(self.infoGroup)

        self.actionsLayout = QHBoxLayout()
        self.actionsLayout.setObjectName(u"actionsLayout")
        self.copy_btn = QPushButton(DetailsDialog)
        self.copy_btn.setObjectName(u"copy_btn")
        self.copy_btn.setMinimumWidth(120)

        self.actionsLayout.addWidget(self.copy_btn)

        self.spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.actionsLayout.addItem(self.spacer)

        self.save_note_btn = QPushButton(DetailsDialog)
        self.save_note_btn.setObjectName(u"save_note_btn")
        self.save_note_btn.setMinimumWidth(130)

        self.actionsLayout.addWidget(self.save_note_btn)

        self.close_btn = QPushButton(DetailsDialog)
        self.close_btn.setObjectName(u"close_btn")
        self.close_btn.setMinimumWidth(100)

        self.actionsLayout.addWidget(self.close_btn)


        self.rootLayout.addLayout(self.actionsLayout)


        self.retranslateUi(DetailsDialog)

        QMetaObject.connectSlotsByName(DetailsDialog)
    # setupUi

    def retranslateUi(self, DetailsDialog):
        DetailsDialog.setWindowTitle(QCoreApplication.translate("DetailsDialog", u"\u062a\u0641\u0627\u0635\u064a\u0644 \u0627\u0644\u0633\u062c\u0644", None))
        self.infoGroup.setTitle(QCoreApplication.translate("DetailsDialog", u"\u0645\u0639\u0644\u0648\u0645\u0627\u062a \u0627\u0644\u0631\u0642\u0645", None))
        self.title_raw.setText(QCoreApplication.translate("DetailsDialog", u"\u0627\u0644\u0631\u0642\u0645 \u0627\u0644\u0645\u062f\u062e\u0644:", None))
        self.value_raw.setText(QCoreApplication.translate("DetailsDialog", u"-", None))
        self.title_status.setText(QCoreApplication.translate("DetailsDialog", u"\u0627\u0644\u062d\u0627\u0644\u0629:", None))
        self.value_status.setText(QCoreApplication.translate("DetailsDialog", u"-", None))
        self.title_country.setText(QCoreApplication.translate("DetailsDialog", u"\u0627\u0644\u062f\u0648\u0644\u0629:", None))
        self.value_country.setText(QCoreApplication.translate("DetailsDialog", u"-", None))
        self.title_operator.setText(QCoreApplication.translate("DetailsDialog", u"\u0627\u0644\u0645\u0634\u063a\u0644:", None))
        self.value_operator.setText(QCoreApplication.translate("DetailsDialog", u"-", None))
        self.title_formatted.setText(QCoreApplication.translate("DetailsDialog", u"\u0627\u0644\u062a\u0646\u0633\u064a\u0642 \u0627\u0644\u062f\u0648\u0644\u064a:", None))
        self.value_formatted.setText(QCoreApplication.translate("DetailsDialog", u"-", None))
        self.title_note.setText(QCoreApplication.translate("DetailsDialog", u"\u0645\u0644\u0627\u062d\u0638\u0629:", None))
        self.note_edit.setPlaceholderText(QCoreApplication.translate("DetailsDialog", u"\u0623\u0636\u0641 \u0645\u0644\u0627\u062d\u0638\u0629 \u0639\u0646 \u0647\u0630\u0627 \u0627\u0644\u0631\u0642\u0645...", None))
        self.title_date.setText(QCoreApplication.translate("DetailsDialog", u"\u062a\u0627\u0631\u064a\u062e \u0627\u0644\u0625\u0636\u0627\u0641\u0629:", None))
        self.value_date.setText(QCoreApplication.translate("DetailsDialog", u"-", None))
        self.copy_btn.setText(QCoreApplication.translate("DetailsDialog", u"\u0646\u0633\u062e \u0627\u0644\u0631\u0642\u0645", None))
        self.save_note_btn.setText(QCoreApplication.translate("DetailsDialog", u"\u062d\u0641\u0638 \u0627\u0644\u0645\u0644\u0627\u062d\u0638\u0629", None))
        self.close_btn.setText(QCoreApplication.translate("DetailsDialog", u"\u0625\u063a\u0644\u0627\u0642", None))
    # retranslateUi

