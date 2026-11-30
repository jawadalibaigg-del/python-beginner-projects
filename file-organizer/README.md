# File Organizer

A command-line tool that tidies up a messy folder by sorting its files into subfolders based on their type — Images, Documents, Videos, Audio, Archives, Code, and Others.

## Features

- Sorts files by extension into category subfolders
- Handles name clashes safely — `report.pdf` becomes `report_1.pdf` instead of overwriting
- `--dry-run` mode previews what would happen without moving anything
- `--demo` mode creates sample files in a temporary folder so you can try it risk-free
- Skips subfolders and never moves the organizer script itself
- Prints a summary of how many files went into each category

## How to Run

```bash
# Organize a folder
python file_organizer.py --folder ~/Downloads

# Preview first (nothing is moved)
python file_organizer.py --folder ~/Downloads --dry-run

# Try it on sample files
python file_organizer.py --demo
```

No extra packages are needed — it uses only the Python standard library.

## What Was Learned

- **Dictionaries** — mapping categories to sets of file extensions
- **Sets** — fast membership checks with `in`
- **The `pathlib` module** — working with file paths in a clean, modern way
- **The `os` / `shutil` modules** — moving files on disk
- **`argparse`** — building a friendly command-line interface
- **`collections.Counter`** — counting how many files went to each category
- **Functions** — splitting the program into small, reusable pieces
