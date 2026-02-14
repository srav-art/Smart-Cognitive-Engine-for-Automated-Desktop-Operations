import datetime

def take_note(text):
    filename = "notes.txt"
    time_stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(filename, "a") as f:
        f.write(f"[{time_stamp}] {text}\n")
    return "Note saved successfully"

def read_notes():
    try:
        with open("notes.txt", "r") as f:
            notes = f.read()
        return notes
    except FileNotFoundError:
        return "No notes found"
