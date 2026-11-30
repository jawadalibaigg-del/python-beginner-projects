"""
File Organizer
==============
A small command-line tool that tidies up a messy folder by sorting its
files into subfolders based on their type (Images, Documents, Videos,
Audio, Archives, Code, Others).

How it works:
    1. It looks at every file in the folder you give it.
    2. It checks the file's extension (the part after the last dot,
       like .jpg or .pdf).
    3. It moves the file into a subfolder named after its category.
    4. If a file with the same name already exists in that subfolder,
       it renames the new one (for example report_1.pdf) instead of
       overwriting anything.

Usage:
    python file_organizer.py --folder ~/Downloads
    python file_organizer.py --folder ~/Downloads --dry-run   # preview only
    python file_organizer.py --demo   # try it on sample files in a temp folder
"""

import argparse
import os
import shutil
import sys
import tempfile
from collections import Counter
from pathlib import Path

# A dictionary that maps each category to the file extensions that belong
# to it. Extensions are stored in lower case so ".JPG" and ".jpg" match.
EXTENSION_MAP = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".xls", ".xlsx",
                  ".ppt", ".pptx", ".csv", ".odt"},
    "Videos": {".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm"},
    "Audio": {".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"},
    "Archives": {".zip", ".rar", ".tar", ".gz", ".7z"},
    "Code": {".py", ".js", ".html", ".css", ".java", ".c", ".cpp", ".json"},
}


def get_category(file_path):
    """Return the category name for a file, based on its extension.

    If the extension is not in any category, the file goes to "Others".
    """
    extension = file_path.suffix.lower()
    for category, extensions in EXTENSION_MAP.items():
        if extension in extensions:
            return category
    return "Others"


def unique_destination(destination_folder, file_name):
    """Return a path inside destination_folder that does not overwrite
    an existing file. If "report.pdf" already exists, try "report_1.pdf",
    then "report_2.pdf", and so on."""
    candidate = destination_folder / file_name
    if not candidate.exists():
        return candidate
    stem = Path(file_name).stem
    suffix = Path(file_name).suffix
    counter = 1
    while True:
        candidate = destination_folder / f"{stem}_{counter}{suffix}"
        if not candidate.exists():
            return candidate
        counter += 1


def organize_folder(folder, dry_run=False):
    """Move every file in the top level of folder into a category
    subfolder. Returns a Counter of how many files went to each category.

    Files that are already inside a category subfolder are left alone,
    and the organizer script itself is never moved.
    """
    folder = Path(folder)
    if not folder.is_dir():
        print(f"Error: '{folder}' is not a folder.")
        return Counter()

    counts = Counter()
    script_name = Path(__file__).name

    for item in folder.iterdir():
        # Only move files, not folders, and never move this script itself.
        if not item.is_file() or item.name == script_name:
            continue

        category = get_category(item)
        destination_folder = folder / category
        destination = unique_destination(destination_folder, item.name)

        if dry_run:
            print(f"Would move: {item.name}  ->  {category}/{destination.name}")
        else:
            destination_folder.mkdir(exist_ok=True)
            shutil.move(str(item), str(destination))
            print(f"Moved: {item.name}  ->  {category}/{destination.name}")
        counts[category] += 1

    return counts


def print_summary(counts, dry_run=False):
    """Print a small report of what was (or would be) organized."""
    total = sum(counts.values())
    print()
    print("=" * 40)
    print("DRY RUN - nothing was moved" if dry_run else "Done!")
    print(f"Total files processed: {total}")
    for category, number in sorted(counts.items()):
        print(f"  {category}: {number} file(s)")
    print("=" * 40)


def create_demo_files(folder):
    """Create a few small sample files so you can see the organizer
    work without risking your real files."""
    samples = {
        "photo1.jpg": "fake image data",
        "screenshot.png": "fake image data",
        "report.pdf": "fake document",
        "notes.txt": "remember to buy milk",
        "song.mp3": "fake audio data",
        "movie.mp4": "fake video data",
        "backup.zip": "fake archive data",
        "script.py": "print('hello')",
        "mystery.xyz": "unknown file type",
    }
    for name, content in samples.items():
        (folder / name).write_text(content)
    print(f"Created {len(samples)} sample files in {folder}")


def main():
    parser = argparse.ArgumentParser(
        description="Sort the files in a folder into subfolders by type.")
    parser.add_argument("--folder", help="Folder to organize")
    parser.add_argument("--dry-run", action="store_true",
                        help="Show what would happen without moving anything")
    parser.add_argument("--demo", action="store_true",
                        help="Try it on sample files in a temporary folder")
    args = parser.parse_args()

    if args.demo:
        demo_folder = Path(tempfile.mkdtemp(prefix="file_organizer_demo_"))
        create_demo_files(demo_folder)
        counts = organize_folder(demo_folder)
        print_summary(counts)
        print(f"\nDemo folder (take a look inside): {demo_folder}")
        return

    folder = args.folder
    if not folder:
        folder = input("Enter the folder path to organize: ").strip()

    counts = organize_folder(folder, dry_run=args.dry_run)
    if counts:
        print_summary(counts, dry_run=args.dry_run)
    else:
        print("Nothing to organize - the folder is empty or has no files.")


if __name__ == "__main__":
    main()
