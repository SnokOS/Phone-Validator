"""build.py — بناء ملف تنفيذي مستقل بـ PyInstaller."""

import platform
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP_NAME = "PhoneValidator"


def find_tool(name: str) -> str | None:
    """يبحث عن أداة في PATH ثم في مجلدات Python المحيطة بالمفسّر."""
    suffix = ".exe" if platform.system() == "Windows" else ""
    found = shutil.which(name)
    if found:
        return found
    base = Path(sys.executable).parent
    for directory in (base, base / "Scripts", base / "bin"):
        candidate = directory / f"{name}{suffix}"
        if candidate.exists():
            return str(candidate)
    return None


def main():
    pyinstaller = find_tool("pyinstaller")
    if not pyinstaller:
        sys.exit("❌ pyinstaller غير مثبت. شغّل: pip install pyinstaller")

    uic = find_tool("pyside6-uic") or find_tool("pyuic6")
    if not uic:
        sys.exit("❌ لم يتم العثور على pyside6-uic / pyuic6")

    print("🔧 توليد ملفات الواجهة ...")
    for src, dst in [
        ("ui/main_window.ui", "ui/ui_main.py"),
        ("ui/details_dialog.ui", "ui/details_dialog_ui.py"),
    ]:
        subprocess.run([uic, src, "-o", dst], check=True, cwd=ROOT)

    sep = ";" if platform.system() == "Windows" else ":"
    args = [
        pyinstaller,
        "--noconfirm",
        "--clean",
        "--onefile",
        "--windowed",
        "--name",
        APP_NAME,
        "--add-data",
        f"version.py{sep}.",
        str(ROOT / "main.py"),
    ]
    print(f"🔨 بناء {APP_NAME} ...")
    subprocess.run(args, check=True, cwd=ROOT)

    ext = ".exe" if platform.system() == "Windows" else ""
    out = ROOT / "dist" / (APP_NAME + ext)
    print(f"\n✅ جاهز: {out}")
    print(f"   الحجم: {out.stat().st_size / 1024 / 1024:.1f} MB")


if __name__ == "__main__":
    main()
