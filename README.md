# py-file-organizer

Automatically organize files in any folder by type. One command, everything sorted.

## Usage

```bash
python main.py /path/to/messy/folder
python main.py /path/to/folder --dry-run   # preview without moving
```

## What it does

Scans the folder and moves files into categorized subfolders:

```
Downloads/
├── Images/
├── Videos/
├── Documents/
├── Code/
├── Archives/
├── Data/
└── Others/
```

## Categories

| Folder | Extensions |
|--------|-----------|
| Images | jpg, png, gif, svg, webp... |
| Videos | mp4, mkv, avi, mov... |
| Documents | pdf, docx, xlsx, txt... |
| Code | py, js, html, css, ts... |
| Archives | zip, rar, tar, gz... |
| Data | json, csv, xml, yaml... |

## Requirements

Python 3.8+ — no external dependencies.
