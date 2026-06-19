"""File organizer module: organize files by extension into folders."""
import shutil
from pathlib import Path
from modules.utils import clear_screen, pause, print_header, get_menu_choice


class FileOrganizer:
    CATEGORIES = {
        "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"},
        "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt"},
        "Spreadsheets": {".xls", ".xlsx", ".csv"},
        "Presentations": {".ppt", ".pptx"},
        "Audio": {".mp3", ".wav", ".aac", ".flac"},
        "Videos": {".mp4", ".mkv", ".avi", ".mov"},
        "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
        "Code": {".py", ".js", ".html", ".css", ".java", ".cpp", ".c"},
    }

    def menu(self):
        while True:
            clear_screen(); print_header("FILE ORGANIZER")
            print("1. Preview organization")
            print("2. Organize folder")
            print("3. Back to Main Menu")
            choice = get_menu_choice("Enter choice (1-3): ", 1, 3)
            if choice == 1: self.organize(preview=True)
            elif choice == 2: self.organize(preview=False)
            else: break

    def category_for(self, suffix):
        suffix = suffix.lower()
        for category, exts in self.CATEGORIES.items():
            if suffix in exts:
                return category
        return "Others"

    def organize(self, preview=True):
        clear_screen(); print_header("PREVIEW ORGANIZATION" if preview else "ORGANIZE FOLDER")
        folder = Path(input("Enter folder path: ").strip()).expanduser()
        if not folder.exists() or not folder.is_dir():
            print("Invalid folder path."); pause(); return
        files = [p for p in folder.iterdir() if p.is_file()]
        if not files:
            print("No files found in this folder."); pause(); return
        actions = []
        for file in files:
            category = self.category_for(file.suffix)
            target_dir = folder / category
            target = target_dir / file.name
            counter = 1
            while target.exists():
                target = target_dir / f"{file.stem}_{counter}{file.suffix}"
                counter += 1
            actions.append((file, target))
        for src, dst in actions:
            print(f"{src.name}  ->  {dst.parent.name}/{dst.name}")
        if preview:
            pause(); return
        confirm = input("\nMove these files? Type YES to confirm: ").strip().upper()
        if confirm != "YES":
            print("Operation cancelled."); pause(); return
        moved = 0
        for src, dst in actions:
            dst.parent.mkdir(exist_ok=True)
            shutil.move(str(src), str(dst))
            moved += 1
        print(f"Moved {moved} file(s) successfully.")
        pause()
