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

def delete_deadline(deadlines):
    if len(deadlines) == 0:
        print("No deadlines yet")
        return
    sorted_deadlines = sorted(deadlines, key = get_due)

    i = 1
    for deadline in sorted_deadlines:
        print(f"{i}. {show_deadline(deadline)}")
        i += 1
    
    to_delete = input("Choose the option to delete: ")
    try:
        if int(to_delete) in range(1, len(deadlines) + 1):
            delete = int(to_delete)
            item = sorted_deadlines[delete - 1]
            deadlines.remove(item)
            save_deadlines(deadlines)
            print("Deadlines updated.")
        else:
            print("Invalid choice.")
    except ValueError:
        print("Invalid choice.")

def is_valid_date(text):
    if len(text) != 10 or text[4] != "-" or text[7] != "-":
        return False
    try:
        date.fromisoformat(text)
        return True
    except ValueError:
        return False

def add_deadline(deadlines):
    name = input("Name: ")
    course = input("Course: ")
    due = input("Due(YYYY-MM-DD): ")
    if not is_valid_date(due):
        print("Invalid date. Use YYYY-MM-DD.")
        return

    deadline = {"name" : name, "course" : course, "due" : due}
    deadlines.append(deadline)
    save_deadlines(deadlines)
    print("Added!")

deadlines = load_deadlines()
while True:
    print("\n1. Add 2. View 3. Delete 4. Exit ")
    choice = input("Choose: ")

    if choice == "1":
        add_deadline(deadlines)
    elif choice == "2":
        view_deadlines(deadlines)
    elif choice == "3":
        delete_deadline(deadlines)
    elif choice == "4":
        break
    else:
        print("Invalid choice.")