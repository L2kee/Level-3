# File Organizer

A small Python automation script that sorts files in a folder into category folders such as `Documents`, `Images`, `Videos`, `Audio`, `Archives`, `Spreadsheets`, `Code`, and `Other`.

## Usage

From this folder:

```powershell
cd automation-projects\file-organizer
```

Preview what would change:

```powershell
python organizer.py "C:\path\to\folder"
```

Actually move the files:

```powershell
python organizer.py "C:\path\to\folder" --apply
```

## Notes

- Folders are ignored.
- Existing files are not overwritten. If a destination file already exists, the script appends a number to the filename.
- The script previews changes by default so you can check the result before moving files.
