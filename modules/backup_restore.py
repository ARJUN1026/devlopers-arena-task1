"""Backup and restore data files."""
import zipfile
from pathlib import Path
from modules.utils import DATA_DIR, BACKUP_DIR, clear_screen, pause, print_header, get_menu_choice, now_string


class BackupRestore:
    def menu(self):
        while True:
            clear_screen(); print_header("BACKUP & RESTORE")
            print("1. Create backup")
            print("2. List backups")
            print("3. Restore backup")
            print("4. Back to Main Menu")
            choice = get_menu_choice("Enter choice (1-4): ", 1, 4)
            if choice == 1: self.create_backup()
            elif choice == 2: self.list_backups(wait=True)
            elif choice == 3: self.restore_backup()
            else: break

    def create_backup(self):
        timestamp = now_string().replace("-", "").replace(":", "").replace(" ", "_")
        backup_path = BACKUP_DIR / f"backup_{timestamp}.zip"
        with zipfile.ZipFile(backup_path, "w", zipfile.ZIP_DEFLATED) as zf:
            for file in DATA_DIR.glob("*"):
                if file.is_file():
                    zf.write(file, arcname=file.name)
        print(f"Backup created: {backup_path}")
        pause()

    def list_backups(self, wait=False):
        backups = sorted(BACKUP_DIR.glob("backup_*.zip"), reverse=True)
        if not backups:
            print("No backups found.")
        for i, backup in enumerate(backups, 1):
            print(f"{i}. {backup.name}")
        if wait:
            pause()
        return backups

    def restore_backup(self):
        clear_screen(); print_header("RESTORE BACKUP")
        backups = self.list_backups(wait=False)
        if not backups:
            pause(); return
        choice = get_menu_choice("Choose backup number: ", 1, len(backups))
        backup = backups[choice - 1]
        confirm = input("This will overwrite current data files. Type RESTORE to continue: ").strip().upper()
        if confirm != "RESTORE":
            print("Restore cancelled."); pause(); return
        with zipfile.ZipFile(backup, "r") as zf:
            zf.extractall(DATA_DIR)
        print("Backup restored successfully. Restart app if needed.")
        pause()
