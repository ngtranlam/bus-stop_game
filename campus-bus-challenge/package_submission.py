"""Đóng gói file nộp bài: 학번_FinalProject.zip = file .py + file .exe (+ thư mục assets nếu có).

Chạy từ thư mục campus-bus-challenge, sau khi đã build .exe bằng build_exe.bat:
    python package_submission.py
"""

import sys
import zipfile
from pathlib import Path

STUDENT_ID = "202318055"
BASE_NAME = f"{STUDENT_ID}_FinalProject"
PROJECT_DIR = Path(__file__).resolve().parent
SOURCE_FILE = PROJECT_DIR / f"{BASE_NAME}.py"
EXE_FILE = PROJECT_DIR / "dist" / f"{BASE_NAME}.exe"
ASSETS_DIR = PROJECT_DIR / "assets"  # chỉ dùng nếu sau này thêm ảnh/âm thanh
OUTPUT_ZIP = PROJECT_DIR / "submission" / f"{BASE_NAME}.zip"


def collect_files() -> list[tuple[Path, str]]:
    """Trả về danh sách (đường dẫn thật, tên trong file zip); báo lỗi nếu thiếu file bắt buộc."""
    missing = [path for path in (SOURCE_FILE, EXE_FILE) if not path.is_file()]
    if missing:
        names = ", ".join(str(path.relative_to(PROJECT_DIR)) for path in missing)
        raise FileNotFoundError(f"Thiếu file: {names}. Hãy build .exe trước (build_exe.bat).")
    files = [(SOURCE_FILE, SOURCE_FILE.name), (EXE_FILE, EXE_FILE.name)]
    if ASSETS_DIR.is_dir():
        files += [(path, str(path.relative_to(PROJECT_DIR)))
                  for path in sorted(ASSETS_DIR.rglob("*")) if path.is_file()]
    return files


def build_zip(files: list[tuple[Path, str]]) -> Path:
    OUTPUT_ZIP.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(OUTPUT_ZIP, "w", zipfile.ZIP_DEFLATED) as archive:
        for path, arcname in files:
            archive.write(path, arcname)
    return OUTPUT_ZIP


def main() -> int:
    # Console Windows (cp1252/cp949) không in được tiếng Việt, nên ép UTF-8.
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    try:
        files = collect_files()
    except FileNotFoundError as error:
        print(f"Lỗi: {error}", file=sys.stderr)
        return 1
    output = build_zip(files)
    print(f"Đã tạo {output.relative_to(PROJECT_DIR)}:")
    for _, arcname in files:
        print(f"  - {arcname}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
