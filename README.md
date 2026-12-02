<div align="right">

# 📞 مدقق أرقام الهاتف — Phone Validator

**تطبيق سطح مكتب احترافي بـ PySide6 + Qt Designer + SQLite**

![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-blue)
![PySide6](https://img.shields.io/badge/PySide6-6.6%2B-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

</div>

---

## 📖 نظرة عامة

**مدقق أرقام الهاتف** تطبيق تعليمي مفتوح المصدر يوضح كيفية بناء تطبيق سطح مكتب كامل باستخدام **PySide6** و **Qt Designer**، مع طبقات منفصلة (واجهة / منطق / تخزين)، اختبارات شاملة، وتكامل CI/CD.

يستخدم مكتبة [`phonenumbers`](https://github.com/daviddrysdale/python-phonenumbers) — نسخة Python من `libphonenumber` من Google — للتحقق من صحة أرقام الهواتف الدولية واستخراج معلوماتها (الدولة، المشغل، التنسيق الدولي).

> ⚠️ **تنبيه:** هذا المشروع تعليمي بحت. لا يولّد أرقام هواتف، ولا ينشئ حسابات، ولا يتفاعل مع أي خدمة خارجية. جميع البيانات محلية في SQLite.

---

## ✨ الميزات

| الميزة | الوصف |
|---|---|
| 🌍 **تحقق دولي** | يدعم أكثر من 200 دولة عبر `phonenumbers` |
| 🎨 **واجهة Qt Designer** | ملفات `.ui` منفصلة قابلة للتعديل بصريًا |
| 🔍 **بحث فوري** | Debounce بمقدار 150ms + فلترة حيّة |
| 🎯 **تصفية متقدمة** | حسب الحالة (الكل / صالح / غير صالح) |
| 📋 **نافذة تفاصيل** | معلومات كاملة + نسخ الرقم للحافظة |
| 📝 **ملاحظات** | إضافة/تعديل ملاحظة لكل سجل |
| 💾 **حفظ تلقائي** | SQLite في الخلفية دون تدخل المستخدم |
| 🗃️ **Migration تلقائي** | ترقية schema دون فقدان بيانات |
| 📤 **تصدير CSV** | يصدّر ما تراه فقط (بعد البحث والفلترة) |
| 🔄 **فحص تحديثات** | من GitHub Releases مع فحص صامت كل 24 ساعة |
| 🏷️ **الإصدار في الواجهة** | يظهر في شريط الحالة وعنوان النافذة |
| ⚙️ **تثبيت تلقائي** | `setup.py` يتحقق من كل شيء ويفتح التطبيق |
| 🧪 **35 اختبار pytest** | تغطية كاملة للمنطق والتخزين |
| 🚀 **CI/CD** | GitHub Actions على 3 أنظمة × 3 إصدارات Python |

---

## 🚀 التثبيت

### المتطلبات
- Python 3.10 أو أحدث
- pip

### الطريقة السريعة (موصى بها)

```bash
# Linux / macOS
./install.sh

# Windows
install.bat
```

الـ `setup.py` سيقوم تلقائيًا بـ:
1. إنشاء بيئة افتراضية `.venv`
2. تثبيت المتطلبات
3. توليد ملفات الواجهة من `.ui`
4. فحص سريع للوحدات
5. تشغيل الاختبارات
6. فحص التحديثات
7. فتح التطبيق

### خيارات `setup.py`

| الخيار | الوظيفة |
|---|---|
| *(بدون)* | تثبيت كامل + اختبارات + فتح التطبيق |
| `--reinstall` | مسح `.venv` وملفات UI ثم تثبيت نظيف |
| `--no-launch` | تحقق فقط دون فتح التطبيق |
| `--skip-venv` | عدم إنشاء بيئة افتراضية |
| `--skip-tests` | تخطي الاختبارات |
| `--skip-update-check` | تخطي فحص التحديثات |
| `--version` | طباعة الإصدار والخروج |

### الطريقة اليدوية

```bash
python -m venv .venv
source .venv/bin/activate        # Linux/macOS
# .venv\Scripts\activate         # Windows

pip install -r requirements-dev.txt

# توليد ملفات الواجهة (مطلوب بعد أي تعديل على .ui)
pyside6-uic ui/main_window.ui -o ui/ui_main.py
pyside6-uic ui/details_dialog.ui -o ui/details_dialog_ui.py

python main.py
```

---

## 🎮 الاستخدام

### 1. التحقق من رقم
- اختر الدولة من القائمة المنسدلة.
- أدخل الرقم (مثلًا `+216 20 123 456`).
- اضغط **تحقق** أو **Enter**.
- تظهر النتيجة: الحالة، الدولة، المشغل، والتنسيق الدولي.

### 2. البحث والتصفية
- اكتب في مربع **البحث** — يبحث في: الرقم، الدولة، المشغل، الملاحظة.
- اختر **التصفية**: الكل / صالح فقط / غير صالح فقط.
- يمكن دمج البحث مع التصفية.
- شريط الحالة يعرض «عرض N من M سجل».

### 3. التفاصيل والملاحظات
- **نقرة مزدوجة** على أي صف، أو زر **عرض التفاصيل**.
- أضف ملاحظة ثم اضغط **حفظ الملاحظة**.
- اضغط **نسخ الرقم** لنسخ التنسيق الدولي إلى الحافظة.

### 4. التصدير
- اضغط **تصدير CSV**.
- يُصدَّر **ما تراه فقط** (بعد البحث والفلترة).
- الملف يُفتح في Excel مع دعم عربي كامل (`utf-8-sig`).

### 5. التحديثات
- فحص صامت تلقائي بعد الإقلاع، ومرة كل 24 ساعة.
- عند توفر إصدار أحدث يتحول الزر إلى «🎉 تحديث vX.Y.Z».
- يمكن الفحص اليدوي في أي وقت عبر زر **فحص التحديثات**.

---

## 🏗️ المعمارية

```
┌─────────────────────────────────────────────┐
│                  main.py                    │
│   (QMainWindow + ربط الأحداث + CSV)          │
└─────┬─────────────────────┬─────────────────┘
      │                     │
┌─────▼──────┐     ┌────────▼────────┐
│    ui/      │     │  DetailsDialog  │
│  (.ui →     │     │   (.ui → .py)   │
│   .py)      │     └────────┬────────┘
└────────────┘              │
                     ┌──────▼───────┐
                     │              │
              ┌──────▼──────┐  ┌────▼─────┐
              │   core/      │  │ storage/ │
              │ validator.py │  │  db.py   │
              │  updater.py  │  │ (SQLite) │
              └──────────────┘  └──────────┘
                     │              │
                     └──────┬───────┘
                            │
                     ┌──────▼──────┐
                     │   tests/    │
                     │  pytest     │
                     └─────────────┘
```

### 📂 هيكل الملفات

```
phone-validator/
├── .github/workflows/
│   ├── tests.yml                  # CI على 3 أنظمة × 3 إصدارات Python
│   └── release.yml                # بناء تلقائي عند إنشاء tag
├── core/
│   ├── __init__.py
│   ├── validator.py               # منطق التحقق (بدون Qt)
│   ├── updater.py                 # GitHub Releases API (بدون Qt)
│   └── update_scheduler.py        # جدولة الفحص (بدون Qt)
├── storage/
│   ├── __init__.py
│   └── db.py                      # SQLite CRUD + migration
├── ui/
│   ├── main_window.ui             # Qt Designer — النافذة الرئيسية
│   ├── details_dialog.ui          # Qt Designer — نافذة التفاصيل
│   ├── ui_main.py                 # (مولّد — لا تعدّله يدويًا)
│   └── details_dialog_ui.py       # (مولّد)
├── tests/
│   ├── __init__.py
│   ├── conftest.py                # Fixtures
│   ├── test_db.py                 # 15 اختبار
│   ├── test_updater.py            # 7 اختبارات
│   ├── test_update_scheduler.py   # 6 اختبارات
│   └── test_version.py            # 7 اختبارات
├── main.py                        # يربط كل شيء
├── setup.py                       # تثبيت تلقائي + تحقق + تشغيل
├── build.py                       # PyInstaller — ملف تنفيذي
├── version.py                     # مصدر واحد للإصدار
├── requirements.txt
├── requirements-dev.txt
├── pytest.ini
├── pyproject.toml
├── install.sh
├── install.bat
├── README.md
├── ملخص.txt
└── برومبت.txt
```

---

## 🧪 الاختبارات

```bash
# تشغيل
pytest

# مع التغطية
pytest --cov=core --cov=storage --cov-report=html
```

**35 اختبارًا تغطي:**
- ✅ إنشاء سجلات وقيم الإرجاع الصحيحة
- ✅ قراءة بترتيب تنازلي و`get` للموجود/غير الموجود
- ✅ تحديث الملاحظات (بما فيها العربي والإيموجي)
- ✅ حذف سجل واحد دون المساس بالآخرين
- ✅ مسح كامل للجدول
- ✅ Migration من schema قديم دون فقدان بيانات
- ✅ سيناريو CRUD كامل
- ✅ فحص التحديثات بمحاكاة الشبكة (unittest.mock)
- ✅ جدولة الفحص الزمني
- ✅ تحليل الإصدارات ومقارنتها

كل الاختبارات:
- تعمل في أقل من ثانية تقريبًا
- لا تحتاج شبكة
- لا تفتح أي نافذة Qt

---

## 🔨 البناء لملف تنفيذي

```bash
pip install pyinstaller
python build.py
```

النتيجة في `dist/`:
- `PhoneValidator.exe` على Windows
- `PhoneValidator` على Linux
- `PhoneValidator.app` على macOS

---

## 🛠️ التقنيات المستخدمة

| التقنية | الاستخدام |
|---|---|
| **Python 3.10+** | لغة البرمجة |
| **PySide6 (Qt 6)** | إطار واجهة المستخدم |
| **Qt Designer** | تصميم الواجهات بصريًا |
| **pyuic6 / pyside6-uic** | تحويل `.ui` إلى Python |
| **QStandardItemModel** | نموذج البيانات |
| **QSortFilterProxyModel** | الفلترة والترتيب |
| **QThreadPool + QRunnable** | المهام الخلفية (الشبكة) |
| **QSettings** | حفظ آخر فحص/آخر إصدار |
| **SQLite 3** | قاعدة بيانات محلية |
| **phonenumbers** | التحقق الدولي |
| **pytest + pytest-cov** | الاختبارات والتغطية |
| **ruff** | Lint + Formatting |
| **GitHub Actions** | CI/CD |
| **PyInstaller** | التوزيع |

---

## 🎓 ماذا تتعلّم من هذا المشروع؟

- **فصل الطبقات**: UI ≠ Logic ≠ Storage (قابل للاختبار بمعزل)
- **Model/View**: أهم نمط معماري في Qt
- **Proxy Model**: فلترة مخصصة عبر `filterAcceptsRow`
- **UserRole**: تخزين metadata داخل عناصر النموذج
- **QDialog + Signals**: تواصل نظيف بين النوافذ
- **SQLite Migration**: تعديل schema دون فقد بيانات
- **Debounce**: تحسين الأداء باستخدام `QTimer`
- **pytest Fixtures**: اختبارات معزولة باستخدام `tmp_path`
- **CI/CD**: GitHub Actions matrix
- **التحديث الذاتي**: GitHub Releases API + QThreadPool

---

## 🗺️ خارطة الطريق

- [x] تحقق من الأرقام الدولية
- [x] حفظ السجل في SQLite
- [x] البحث والفلترة
- [x] نافذة التفاصيل
- [x] ملاحظات على السجلات
- [x] تصدير CSV
- [x] Debounce للبحث
- [x] اختبارات pytest
- [x] CI/CD
- [x] فحص التحديثات الذاتي
- [x] الإصدار في شريط الحالة
- [ ] Dark Mode
- [ ] تصدير PDF
- [ ] تعدد اللغات (i18n)

---

## 📄 الترخيص

هذا المشروع مرخّص تحت **MIT License** — راجع ملف [LICENSE](LICENSE).

---

## 🙏 شكر وتقدير

- [PySide6](https://doc.qt.io/qtforpython/) — ربط Python بـ Qt
- [phonenumbers](https://github.com/daviddrysdale/python-phonenumbers) — التحقق الدولي
- [Qt Designer](https://doc.qt.io/qt-6/qtdesigner-manual.html) — بناء الواجهات

---

<div align="center">

**⭐ إذا أفادك المشروع، لا تنسَ النجمة!**

</div>
