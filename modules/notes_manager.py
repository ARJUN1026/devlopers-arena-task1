"""Notes manager: CRUD, search, JSON persistence, TXT/CSV export."""
from modules.utils import DATA_DIR, clear_screen, pause, print_header, get_menu_choice, read_json, write_json, write_csv, now_string, safe_filename


class NotesManager:
    def __init__(self):
        self.notes_file = DATA_DIR / "notes.json"
        self.notes = read_json(self.notes_file, [])

    def save_notes(self):
        write_json(self.notes_file, self.notes)

    def next_id(self):
        return max([note.get("id", 0) for note in self.notes], default=0) + 1

    def add_note(self, title, content):
        note = {
            "id": self.next_id(),
            "title": title,
            "content": content,
            "created": now_string(),
            "modified": now_string()
        }
        self.notes.append(note)
        self.save_notes()
        return note

    def menu(self):
        while True:
            clear_screen(); print_header("NOTES MANAGER")
            print("1. View All Notes")
            print("2. Add New Note")
            print("3. Search Notes")
            print("4. Edit Note")
            print("5. Delete Note")
            print("6. Export Notes")
            print("7. Back to Main Menu")
            choice = get_menu_choice("Enter choice (1-7): ", 1, 7)
            if choice == 1: self.view_notes()
            elif choice == 2: self.add_note_cli()
            elif choice == 3: self.search_notes()
            elif choice == 4: self.edit_note()
            elif choice == 5: self.delete_note()
            elif choice == 6: self.export_notes()
            else: break

    def view_notes(self):
        clear_screen(); print_header("ALL NOTES")
        if not self.notes:
            print("No notes found.")
        for note in self.notes:
            print(f"ID: {note['id']} | {note['title']}")
            print(f"Created: {note['created']} | Modified: {note['modified']}")
            print(note['content'])
            print("-" * 42)
        pause()

    def add_note_cli(self):
        clear_screen(); print_header("ADD NEW NOTE")
        title = input("Enter note title: ").strip()
        if not title:
            print("Title cannot be empty."); pause(); return
        print("Enter note content. Type 'END' on a new line to finish:")
        lines = []
        while True:
            line = input()
            if line.strip().upper() == "END": break
            lines.append(line)
        content = "\n".join(lines).strip()
        note = self.add_note(title, content)
        print("\n✅ Note added successfully!")
        print(f"Note ID: {note['id']}")
        print(f"Created: {note['created']}")
        pause()

    def find_by_id(self, note_id):
        return next((n for n in self.notes if n["id"] == note_id), None)

    def search_notes(self):
        clear_screen(); print_header("SEARCH NOTES")
        query = input("Enter search keyword: ").strip().lower()
        results = [n for n in self.notes if query in n['title'].lower() or query in n['content'].lower()]
        print(f"\nFound {len(results)} result(s):")
        for note in results:
            print(f"ID: {note['id']} | {note['title']}")
        pause()

    def edit_note(self):
        clear_screen(); print_header("EDIT NOTE")
        try:
            note_id = int(input("Enter note ID to edit: ").strip())
        except ValueError:
            print("Invalid ID."); pause(); return
        note = self.find_by_id(note_id)
        if not note:
            print("Note not found."); pause(); return
        title = input(f"New title (leave blank to keep '{note['title']}'): ").strip()
        print("New content. Type 'END' on a new line. Leave empty then END to keep old content:")
        lines = []
        while True:
            line = input()
            if line.strip().upper() == "END": break
            lines.append(line)
        if title: note['title'] = title
        new_content = "\n".join(lines).strip()
        if new_content: note['content'] = new_content
        note['modified'] = now_string()
        self.save_notes()
        print("Note updated successfully.")
        pause()

    def delete_note(self):
        clear_screen(); print_header("DELETE NOTE")
        try:
            note_id = int(input("Enter note ID to delete: ").strip())
        except ValueError:
            print("Invalid ID."); pause(); return
        before = len(self.notes)
        self.notes = [n for n in self.notes if n['id'] != note_id]
        if len(self.notes) == before:
            print("Note not found.")
        else:
            self.save_notes(); print("Note deleted successfully.")
        pause()

    def export_notes(self):
        clear_screen(); print_header("EXPORT NOTES")
        print("1. Export as TXT")
        print("2. Export as CSV")
        choice = get_menu_choice("Choose export format (1-2): ", 1, 2)
        if choice == 1:
            path = DATA_DIR / "notes_export.txt"
            with path.open("w", encoding="utf-8") as f:
                for n in self.notes:
                    f.write(f"ID: {n['id']}\nTitle: {n['title']}\nCreated: {n['created']}\nModified: {n['modified']}\n{n['content']}\n{'-'*40}\n")
        else:
            path = DATA_DIR / "notes_export.csv"
            write_csv(path, self.notes, ["id", "title", "content", "created", "modified"])
        print(f"Notes exported to: {path}")
        pause()
