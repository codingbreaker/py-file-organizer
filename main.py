"""
py-file-organizer
Automatically organizes files in a folder by their extension.
Usage: python main.py <folder_path>
"""

import os
import shutil
import sys
from pathlib import Path

CATEGORIES = {
    "Images":     [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico"],
    "Videos":     [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm"],
    "Audio":      [".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"],
    "Documents":  [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx", ".odt"],
    "Archives":   [".zip", ".rar", ".tar", ".gz", ".7z", ".bz2"],
    "Code":       [".py", ".js", ".html", ".css", ".ts", ".java", ".c", ".cpp", ".go", ".rb", ".php"],
    "Data":       [".json", ".csv", ".xml", ".yaml", ".yml", ".sql", ".db"],
    "Executables":[".exe", ".msi", ".dmg", ".deb", ".rpm", ".sh", ".bat"],
}

def get_category(extension: str) -> str:
    ext = extension.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Others"

def organize(folder: str, dry_run: bool = False) -> dict:
    folder_path = Path(folder)
    if not folder_path.exists():
        print(f"[error] folder not found: {folder}")
        sys.exit(1)

    moved = {}
    skipped = []

    for file in folder_path.iterdir():
        if file.is_dir():
            continue

        category = get_category(file.suffix)
        dest_dir = folder_path / category

        if not dry_run:
            dest_dir.mkdir(exist_ok=True)
            dest = dest_dir / file.name
            if dest.exists():
                dest = dest_dir / f"{file.stem}_1{file.suffix}"
            shutil.move(str(file), str(dest))

        moved.setdefault(category, []).append(file.name)

    return moved

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <folder_path> [--dry-run]")
        sys.exit(1)

    folder = sys.argv[1]
    dry_run = "--dry-run" in sys.argv

    if dry_run:
        print(f"[dry run] scanning: {folder}\n")
    else:
        print(f"[organizing] {folder}\n")

    result = organize(folder, dry_run)

    if not result:
        print("nothing to organize.")
        return

    total = 0
    for category, files in sorted(result.items()):
        print(f"  {category}/  ({len(files)} files)")
        for f in files:
            print(f"    - {f}")
        total += len(files)

    print(f"\n{'[dry run] would move' if dry_run else 'moved'} {total} files.")

if __name__ == "__main__":
    main()
