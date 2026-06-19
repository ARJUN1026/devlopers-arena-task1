"""
Personal Productivity Suite - Main Entry Point
Run: python main.py
"""
from modules.calculator import Calculator
from modules.notes_manager import NotesManager
from modules.timer_tool import TimerTool
from modules.file_organizer import FileOrganizer
from modules.unit_converter import UnitConverter
from modules.backup_restore import BackupRestore
from modules.utils import clear_screen, pause, get_menu_choice, print_header


class ProductivitySuite:
    def __init__(self):
        self.calculator = Calculator()
        self.notes = NotesManager()
        self.timer = TimerTool()
        self.file_organizer = FileOrganizer()
        self.converter = UnitConverter()
        self.backup = BackupRestore()

    def run(self):
        while True:
            clear_screen()
            print_header("PERSONAL PRODUCTIVITY SUITE")
            print("MAIN MENU:")
            print("1. Calculator Tool")
            print("2. Notes Manager")
            print("3. Timer & Stopwatch")
            print("4. File Organizer")
            print("5. Unit Converter")
            print("6. Backup & Restore")
            print("7. Exit")
            choice = get_menu_choice("Enter your choice (1-7): ", 1, 7)

            if choice == 1:
                self.calculator.menu()
            elif choice == 2:
                self.notes.menu()
            elif choice == 3:
                self.timer.menu()
            elif choice == 4:
                self.file_organizer.menu()
            elif choice == 5:
                self.converter.menu()
            elif choice == 6:
                self.backup.menu()
            elif choice == 7:
                print("\nThank you for using Personal Productivity Suite. Goodbye!")
                break


if __name__ == "__main__":
    ProductivitySuite().run()
