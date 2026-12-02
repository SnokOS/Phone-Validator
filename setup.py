#!/usr/bin/env python3
"""setup.py — تثبيت تلقائي + تحقق + فحص تحديثات + تشغيل."""

from __future__ import annotations

import argparse
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

from core.updater import check_for_update
from version import GITHUB_REPO, __version__

PROJECT_ROOT = Path(__file__).resolve().parent
VENV_DIR = PROJECT_ROOT / ".venv"
REQUIRED_PYTHON = (3, 10)
GENERATED_UI = ("ui/ui_main.py", "ui/details_dialog_ui.py")


def section(title: str) -> None:
    print(f"\n── {title} " + "─" * max(0, 50 - len(title)), flush=True)


def step(msg):
    print(f"  → {msg}", flush=True)


def ok(msg):
    print(f"  ✓ {msg}", flush=True)


def warn(msg):
    print(f"  ⚠ {msg}", flush=True)


def fail(msg, code=1):
    print(f"\n❌ {msg}\n", file=sys.stderr)
    sys.exit(code)


def run(cmd, cwd=None, check=True, quiet=False):
    if not quiet:
        print(f"    $ {' '.join(map(str, cmd))}", flush=True)
    return subprocess.run(cmd, cwd=cwd, check=check)


def check_python() -> None:
    section("فحص Python")
    v = sys.version_info
    if v < REQUIRED_PYTHON:
        fail(f"Python {REQUIRED_PYTHON[0]}.{REQUIRED_PYTHON[1]}+ مطلوب. لديك {v.major}.{v.minor}")
    ok(f"Python {v.major}.{v.minor}.{v.micro}")


def base_python() -> str:
    return getattr(sys, "_base_executable", sys.executable)


def in_venv() -> bool:
    return sys.prefix != getattr(sys, "base_prefix", sys.prefix)


def handle_reinstall() -> None:
    if "--reinstall" not in sys.argv:
        return
    if in_venv():
        step("إعادة التشغيل من Python الأساسي ...")
        argv = [a for a in sys.argv[1:] if a != "--reinstall"]
        sys.exit(subprocess.run([base_python(), str(Path(__file__).resolve()), *argv]).returncode)


def reinstall_clean() -> None:
    section("إعادة تثبيت نظيفة")
    if VENV_DIR.exists():
        step(f"حذف {VENV_DIR.name}/ ...")
        shutil.rmtree(VENV_DIR, ignore_errors=True)
        ok(".venv محذوف")
    for rel in GENERATED_UI:
        p = PROJECT_ROOT / rel
        if p.exists():
            step(f"حذف {rel} ...")
            p.unlink()
            ok(f"{rel} محذوف")


def venv_python() -> Path:
    if platform.system() == "Windows":
        return VENV_DIR / "Scripts" / "python.exe"
    return VENV_DIR / "bin" / "python"


def ensure_venv(skip: bool) -> None:
    section("البيئة الافتراضية")
    if skip:
        warn("تم تخطي إنشاء البيئة الافتراضية (--skip-venv)")
        return
    if in_venv():
        ok(f"داخل بيئة افتراضية: {sys.prefix}")
        return
    py = venv_python()
    if not py.exists():
        step("إنشاء .venv ...")
        subprocess.run([sys.executable, "-m", "venv", str(VENV_DIR)], check=True)
        ok("تم إنشاء .venv")
    step("إعادة التشغيل داخل .venv ...")
    argv = [a for a in sys.argv[1:] if a != "--reinstall"]
    sys.exit(subprocess.run([str(py), str(Path(__file__).resolve()), *argv]).returncode)


def install_requirements() -> None:
    section("تثبيت المتطلبات")
    req = PROJECT_ROOT / "requirements.txt"
    req_dev = PROJECT_ROOT / "requirements-dev.txt"
    if not req.exists():
        fail("requirements.txt مفقود")
    step("تحديث pip ...")
    run([sys.executable, "-m", "pip", "install", "--upgrade", "pip", "-q"], quiet=True)
    target = req_dev if req_dev.exists() else req
    step(f"تثبيت من {target.name} ...")
    run([sys.executable, "-m", "pip", "install", "-r", str(target), "-q"], quiet=True)
    ok("تم تثبيت المتطلبات")


def check_linux_qt() -> None:
    if platform.system() != "Linux":
        return
    section("مكتبات Qt (Linux)")
    result = subprocess.run(
        [sys.executable, "-c", "from PySide6.QtWidgets import QApplication"],
        capture_output=True,
        text=True,
        env={**os.environ, "QT_QPA_PLATFORM": "offscreen"},
    )
    if result.returncode != 0:
        warn("PySide6 يحتاج مكتبات نظام. شغّل:")
        print("""
    sudo apt-get install -y \\
      libegl1 libxkbcommon-x11-0 libxcb-icccm4 libxcb-image0 \\
      libxcb-keysyms1 libxcb-randr0 libxcb-render-util0 \\
      libxcb-xinerama0 libxcb-xfixes0 libxcb-shape0 \\
      libgl1 libglib2.0-0
""")
        fail("تعذّر تحميل Qt")
    ok("مكتبات Qt متوفرة")


def find_uic():
    suffix = ".exe" if platform.system() == "Windows" else ""
    base = Path(sys.executable).parent
    search_dirs = [base, base / "Scripts", base / "bin"]
    for name in ("pyside6-uic", "pyuic6"):
        path = shutil.which(name)
        if path:
            return [path]
        for directory in search_dirs:
            candidate = directory / f"{name}{suffix}"
            if candidate.exists():
                return [str(candidate)]
    result = subprocess.run(
        [sys.executable, "-m", "PySide6.scripts.uic", "--version"], capture_output=True
    )
    if result.returncode == 0:
        return [sys.executable, "-m", "PySide6.scripts.uic"]
    fail("لم يتم العثور على pyuic6 / pyside6-uic")


def generate_ui() -> None:
    section("توليد ملفات الواجهة")
    uic = find_uic()
    pairs = [
        ("ui/main_window.ui", "ui/ui_main.py"),
        ("ui/details_dialog.ui", "ui/details_dialog_ui.py"),
    ]
    for src_rel, dst_rel in pairs:
        src, dst = PROJECT_ROOT / src_rel, PROJECT_ROOT / dst_rel
        if not src.exists():
            fail(f"ملف الواجهة مفقود: {src_rel}")
        if dst.exists() and dst.stat().st_mtime >= src.stat().st_mtime:
            ok(f"{dst_rel} محدّث مسبقًا")
            continue
        step(f"توليد {dst_rel} ...")
        run([*uic, str(src), "-o", str(dst)], quiet=True)
        ok(f"{dst_rel} جاهز")


SMOKE_CODE = r"""
import sys
from pathlib import Path
import tempfile
try:
    from PySide6.QtWidgets import QApplication
    from core.validator import validate_phone
    from storage.db import HistoryDB
    from ui.ui_main import Ui_MainWindow
    from ui.details_dialog_ui import Ui_DetailsDialog
except Exception as e:
    print(f"IMPORT_FAIL: {e}", file=sys.stderr)
    sys.exit(2)
if not validate_phone("+21620123456", "TN").is_valid:
    print("VALIDATOR_FAIL", file=sys.stderr)
    sys.exit(3)
with tempfile.TemporaryDirectory() as tmp:
    db = HistoryDB(path=Path(tmp) / "smoke.db")
    entry = db.add("test", True, "TN", None, None)
    if db.get(entry.id) is None:
        print("DB_FAIL", file=sys.stderr)
        sys.exit(4)
print("SMOKE_OK")
"""


def smoke_test() -> None:
    section("فحص سريع")
    result = subprocess.run(
        [sys.executable, "-c", SMOKE_CODE],
        cwd=PROJECT_ROOT,
        env={**os.environ, "QT_QPA_PLATFORM": "offscreen"},
        capture_output=True,
        text=True,
    )
    if result.returncode != 0 or "SMOKE_OK" not in result.stdout:
        print(result.stdout)
        print(result.stderr, file=sys.stderr)
        fail("الفحص السريع فشل")
    ok("كل الوحدات تعمل")


def run_tests() -> None:
    section("تشغيل الاختبارات")
    if not (PROJECT_ROOT / "tests").exists():
        warn("مجلد tests/ غير موجود — تخطي")
        return
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "--no-header", "--tb=short"],
        cwd=PROJECT_ROOT,
    )
    if result.returncode != 0:
        warn("بعض الاختبارات فشلت")
    else:
        ok("كل الاختبارات نجحت")


def check_for_updates() -> None:
    section("فحص التحديثات")
    result = check_for_update(GITHUB_REPO, __version__)
    if result.status == "newer":
        print(f"\n  🎉 إصدار جديد متوفر: {result.latest_version}  (لديك {__version__})")
        print(f"     {result.html_url}\n")
    elif result.status == "current":
        ok(result.message)
    else:
        warn(result.message)


def launch() -> None:
    section("فتح التطبيق")
    main_py = PROJECT_ROOT / "main.py"
    if not main_py.exists():
        fail("main.py غير موجود")
    os.chdir(PROJECT_ROOT)
    sys.exit(subprocess.run([sys.executable, str(main_py)]).returncode)


def parse_args():
    p = argparse.ArgumentParser(description="إعداد مدقق أرقام الهاتف")
    p.add_argument("--skip-venv", action="store_true")
    p.add_argument("--skip-tests", action="store_true")
    p.add_argument("--skip-update-check", action="store_true")
    p.add_argument("--reinstall", action="store_true")
    p.add_argument("--no-launch", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p.parse_args()


def main() -> None:
    args = parse_args()
    print("\n" + "=" * 55)
    print(f"  📞  إعداد مدقق أرقام الهاتف  v{__version__}")
    print("=" * 55)
    handle_reinstall()
    if args.reinstall:
        reinstall_clean()
    check_python()
    ensure_venv(args.skip_venv)
    install_requirements()
    check_linux_qt()
    generate_ui()
    smoke_test()
    if not args.skip_tests:
        run_tests()
    if not args.skip_update_check:
        check_for_updates()
    print("\n" + "=" * 55)
    print("  ✅ كل شيء جاهز")
    print("=" * 55)
    if args.no_launch:
        print("\n💡 للفتح: python main.py\n")
        return
    launch()


if __name__ == "__main__":
    main()
