import os
from datetime import datetime


class JournalManager:
    """Handles all journal file operations and exception handling."""

    def __init__(self, filename="journal.txt"):
        self.filename = filename

    # ---------- helpers ----------
    def _read_entries(self):
        """Read the file ('r' mode) and return a list of entries.
        Raises FileNotFoundError if the file does not exist."""
        with open(self.filename, "r") as file:
            content = file.read().strip()
        if not content:
            return []
        return content.split("\n\n")

    # ---------- 1. add ----------
    def add_entry(self):
        text = input("Enter your journal entry:\n").strip()
        if not text:
            print("Error: Entry cannot be empty.")
            return

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            # 'x' mode creates the file only if it doesn't exist
            try:
                open(self.filename, "x").close()
            except FileExistsError:
                pass  # file already exists, that's fine

            # 'a' mode appends without erasing old entries
            with open(self.filename, "a") as file:
                file.write(f"[{timestamp}]\n{text}\n\n")
            print("Entry added successfully!")
        except PermissionError:
            print("Error: Permission denied. Cannot write to the journal file.")
        except OSError as e:
            print(f"Error: Could not write to the file ({e}).")

    # ---------- 2. view ----------
    def view_entries(self):
        try:
            entries = self._read_entries()
        except FileNotFoundError:
            print("No journal entries found. Start by adding a new entry!")
            return
        except PermissionError:
            print("Error: Permission denied. Cannot read the journal file.")
            return

        if not entries:
            print("No journal entries found. Start by adding a new entry!")
            return

        print("Your Journal Entries:")
        print("-" * 33)
        for entry in reversed(entries):  # newest first
            print(entry + "\n")

    # ---------- 3. search ----------
    def search_entries(self):
        keyword = input("Enter a keyword or date to search: ").strip()
        if not keyword:
            print("Error: Please enter something to search for.")
            return

        try:
            entries = self._read_entries()
        except FileNotFoundError:
            print("Error: The journal file does not exist. Please add a new entry first.")
            return
        except PermissionError:
            print("Error: Permission denied. Cannot read the journal file.")
            return

        matches = [e for e in entries if keyword.lower() in e.lower()]
        if matches:
            print("Matching Entries:")
            print("-" * 33)
            for entry in reversed(matches):
                print(entry + "\n")
        else:
            print(f"No entries were found for the keyword: {keyword}.")

    # ---------- 4. delete ----------
    def delete_entries(self):
        if not os.path.exists(self.filename):
            print("No journal entries to delete.")
            return

        confirm = input("Are you sure you want to delete all entries? (yes/no): ").strip().lower()
        if confirm == "yes":
            try:
                os.remove(self.filename)
                print("All journal entries have been deleted.")
            except PermissionError:
                print("Error: Permission denied. Cannot delete the journal file.")
            except OSError as e:
                print(f"Error: Could not delete the file ({e}).")
        else:
            print("Deletion cancelled.")


def main():
    journal = JournalManager()

    while True:
        print("\nWelcome to Personal Journal Manager!")
        print("Please select an option:\n")
        print("1. Add a New Entry")
        print("2. View All Entries")
        print("3. Search for an Entry")
        print("4. Delete All Entries")
        print("5. Exit")

        choice = input("\nUser Input:\n").strip()
        print()

        if choice == "1":
            journal.add_entry()
        elif choice == "2":
            journal.view_entries()
        elif choice == "3":
            journal.search_entries()
        elif choice == "4":
            journal.delete_entries()
        elif choice == "5":
            print("Thank you for using Personal Journal Manager. Goodbye!")
            break
        else:
            print("Invalid option. Please select a valid option from the menu.")


if __name__ == "__main__":
    main()