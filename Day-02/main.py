import os
import sys

# Ensure clean UTF-8 encoding support across all terminals (especially Windows cmd/cp1252)
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

# Define the file path for notes.txt in the same directory as this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NOTES_FILE = os.path.join(BASE_DIR, "notes.txt")


# ------------------------------------------------------------
# 1. Function: Add Note (File Handling in 'a' Append mode)
# ------------------------------------------------------------
def add_note():
    """
    Prompts the user to enter a note and appends it to notes.txt.
    Uses Exception Handling for file operations.
    """
    try:
        note = input("\nEnter Note: ").strip()
        if not note:
            print("[!] Note cannot be empty.")
            return

        # Open in append ('a') mode to add new notes to the end of the file
        with open(NOTES_FILE, "a", encoding="utf-8") as file:
            file.write(note + "\n")

        print("Note saved successfully!")
    except IOError as e:
        print(f"[Error] Failed to write to file: {e}")
    except Exception as e:
        print(f"[Error] Unexpected error: {e}")


# ------------------------------------------------------------
# 2. Function: View Notes (File Handling in 'r' Read mode)
# ------------------------------------------------------------
def view_notes():
    """
    Reads and displays all notes from notes.txt.
    Uses Exception Handling for missing files.
    """
    try:
        # Open in read ('r') mode
        with open(NOTES_FILE, "r", encoding="utf-8") as file:
            notes = [line.strip() for line in file.readlines() if line.strip()]

        if not notes:
            print("\n[!] No notes found. The file is empty.")
            return

        print("\n" + "=" * 35)
        print("         ALL SAVED NOTES")
        print("=" * 35)
        for index, note in enumerate(notes, start=1):
            print(f"{index}. {note}")
        print("=" * 35)

    except FileNotFoundError:
        # Handles case where the file hasn't been created yet
        print("\n[!] No notes found. Start by adding a note first.")
    except IOError as e:
        print(f"[Error] Failed to read file: {e}")
    except Exception as e:
        print(f"[Error] Unexpected error: {e}")


# ------------------------------------------------------------
# 3. Bonus Feature: Delete All Notes (File Handling in 'w' Write mode)
# ------------------------------------------------------------
def delete_all_notes():
    """
    Clears all notes by opening notes.txt in 'w' mode.
    Includes confirmation prompt and exception handling.
    """
    try:
        if not os.path.exists(NOTES_FILE):
            print("\n[!] No notes file exists to delete.")
            return

        confirm = input("\nAre you sure you want to delete all notes? (y/n): ").strip().lower()
        if confirm == "y":
            # Opening in 'w' mode clears/truncates the file contents
            with open(NOTES_FILE, "w", encoding="utf-8") as file:
                pass
            print("All notes have been deleted successfully!")
        else:
            print("Deletion cancelled.")
    except IOError as e:
        print(f"[Error] Failed to clear file: {e}")
    except Exception as e:
        print(f"[Error] Unexpected error: {e}")


# ------------------------------------------------------------
# 4. Function: Display Menu
# ------------------------------------------------------------
def display_menu():
    """
    Displays the console menu options.
    """
    print("\n" + "=" * 35)
    print("        AI NOTES MANAGER")
    print("=" * 35)
    print("1. Add Note")
    print("2. View Notes")
    print("3. Exit")
    print("4. Delete All Notes (Bonus)")
    print("=" * 35)


# ------------------------------------------------------------
# 5. Main Execution Loop
# ------------------------------------------------------------
def main():
    """
    Entry point for the AI Notes Manager application.
    Runs a continuous loop until the user chooses to exit.
    """
    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            add_note()
        elif choice == "2":
            view_notes()
        elif choice == "3":
            print("\nExiting AI Notes Manager. Goodbye!")
            break
        elif choice == "4":
            delete_all_notes()
        else:
            print("[!] Invalid choice. Please enter a valid number (1, 2, 3, or 4).")


if __name__ == "__main__":
    main()
