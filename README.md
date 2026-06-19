# Smart File Organizer

A Python automation script that organizes files from the Downloads folder into category folders using rules stored in `rules.json`.

## Features

- Loads file sorting rules from `rules.json`
- Supports dry-run mode before moving files
- Writes actions to `logs.txt`
- Creates category folders automatically
- Sends unknown file types to `Others`

## Project Structure

```text
file-organizer/
  organizer.py
  rules.json
  logs.txt
  README.md
```

## Usage

From this folder:

```powershell
python organizer.py
```

When prompted, choose dry-run mode first:

```text
Dry run mode? (y/n): y
```

Choose `n` only when you are ready to move files.

## Rules

Edit `rules.json` to add or change file categories:

```json
{
  "Images": [".jpg", ".jpeg", ".png", ".gif"],
  "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
  "Videos": [".mp4", ".mov", ".avi"],
  "Music": [".mp3", ".wav"]
}
```
