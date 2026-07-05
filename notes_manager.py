notes = []

def add_note():
    note = input("Enter your note: ")
    notes.append(note)
    print("Note added successfully!")

def view_notes():
    if len(notes) == 0:
        print("No notes available.")
    else:
        print("\nYour Notes:")
        for note in notes:
            print("-", note)

def delete_note():
    note = input("Enter the note to delete: ")
    if note in notes:
        notes.remove(note)
        print("Note deleted successfully!")
    else:
        print("Note not found.")

while True:
    print("\n=== Notes Manager ===")
    print("1. Add Note")
    print("2. View Notes")
    print("3. Delete Note")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_note()
    elif choice == "2":
        view_notes()
    elif choice == "3":
        delete_note()
    elif choice == "4":
        print("Thank you for using Notes Manager!")
        break
    else:
        print("Invalid choice.")
