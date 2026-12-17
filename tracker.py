from datetime import date
import json

def days_left(deadline):
    due = date.fromisoformat(deadline["due"])
    return (due - date.today()).days

def show_deadline(d):
    return f"{d["name"]} for {d["course"]} is due on {d["due"]} ({days_left(d)} days left)"

def get_due(d):
    return d["due"]

def load_deadlines():
    try:
        with open("deadlines.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_deadlines(deadlines):
    with open("deadlines.json", "w") as f:
        json.dump(deadlines, f, indent = 2)

def view_deadlines(deadlines):
    if len(deadlines) == 0:
        print("No deadlines yet.")
        return
    sorted_deadlines = sorted(deadlines, key = get_due)

    for deadline in sorted_deadlines:
        print(show_deadline(deadline))

def add_deadline(deadlines):
    name = input("Name: ")
    course = input("Course: ")
    due = input("Due(YYYY-MM-DD): ")

    deadline = {"name" : name, "course" : course, "due" : due}
    deadlines.append(deadline)
    save_deadlines(deadlines)
    print("Added!")

deadlines = load_deadlines()
while True:
    print("\n1. Add 2. View 3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        add_deadline(deadlines)
    elif choice == "2":
        view_deadlines(deadlines)
    elif choice == "3":
        break
    else:
        print("Invalid choice.")