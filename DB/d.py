def load_notes():
    try:
        with open("notes.txt", "r") as f:
            return f.readlines()
    except FileNotFoundError:
        return []

def save_notes(notes):
    with open("notes.txt", "w") as f:
        f.writelines(notes)