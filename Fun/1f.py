from DB.d import load_notes, save_notes

def add_note(text):
    notes = load_notes()
    notes.append(text + "\n")
    save_notes(notes)

def show_notes():
    notes = load_notes()
    for i, note in enumerate(notes):
        print(f"{i}: {note.strip()}")

def delete_note(index):
    notes = load_notes()
    if 0 <= index < len(notes):
        notes.pop(index)
        save_notes(notes)