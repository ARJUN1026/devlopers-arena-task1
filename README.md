# Personal Productivity Suite

A complete command-line Python project containing useful productivity tools:

- Calculator with history
- Notes Manager with JSON persistence and TXT/CSV export
- Timer and Stopwatch
- File Organizer
- Unit Converter
- Backup and Restore

## Setup Instructions

1. Install Python 3.10 or above.
2. Open this folder in VS Code or your terminal.
3. Run the app:

```bash
python main.py
```

No external packages are required.

## Project Structure

```text
personal_productivity_suite/
├── main.py
├── modules/
│   ├── calculator.py
│   ├── notes_manager.py
│   ├── timer_tool.py
│   ├── file_organizer.py
│   ├── unit_converter.py
│   ├── backup_restore.py
│   └── utils.py
├── data/
│   └── backups/
├── docs/
├── tests/
└── examples/
```

## Usage

Run `python main.py`, then choose an option from the menu.

### Notes Manager
- Add, view, search, edit, delete notes.
- Data is stored in `data/notes.json`.
- Export options: `data/notes_export.txt`, `data/notes_export.csv`.

### Calculator
- Supports basic and scientific operations.
- History is stored in `data/calculator_history.json`.

### File Organizer
- Preview file organization before moving files.
- Organizes files into folders like Images, Documents, Code, Archives, etc.

## Testing

Run:

```bash
python -m unittest discover tests
```

## Troubleshooting

- If `python` does not work, try `py main.py` on Windows or `python3 main.py` on macOS/Linux.
- If file organizer does not move files, check folder permissions.
- If JSON files are damaged, restore from backup or delete the damaged file.

## Suggested Git Commands

```bash
git init
git add .
git commit -m "Initial productivity suite project"
```
# devlopers-arena-task1
