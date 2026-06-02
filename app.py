import json

file = "Записник.json"

def load():
    try:
        with open(file, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save(evs):
    with open(file, "w", encoding="utf-8") as f:
        json.dump(evs, f, indent=4, ensure_ascii=False)

def ad_ev():
    ev = {
        "name": input("Enter name of action: "),
        "yer":  int(input("Enter year of action: ")),
        "mon":  int(input("Enter month of action: ")),
        "day":  int(input("Enter day of action: ")),
        "hur":  int(input("Enter hour of action: ")),
        "min":  int(input("Enter minutes of action: ")),
        "des":  input("Enter description of action: ")
    }
    evs = load()
    evs.append(ev)
    save(evs)
    print("The event was added!")

def view_evs():
    evs = load()
    if not evs:
        print("No events found")
        return
    for i, e in enumerate(evs, 1):
        print(f"{i}. {e['name']} — {e['day']}.{e['mon']}.{e['yer']} {e['hur']}:{e['min']:02d}")
        print(f"   {e['des']}")

def del_ev():
    view_evs()
    evs = load()
    if not evs:                          
        return
    try:
        n = int(input("Event number to delete: "))
        evs.pop(n - 1)
        save(evs)
        print("Event deleted!")
    except (IndexError, ValueError):
        print("Invalid number")

def find_by_date():
    date = input("Enter date (dd.mm.yyyy): ")
    try:
        day, mon, yer = map(int, date.split("."))
    except ValueError:
        print("Invalid date format")
        return
    evs = load()
    fond = [e for e in evs if e["day"]==day and e["mon"]==mon and e["yer"]==yer]
    if not fond:
        print("No events found for this date")
    for e in fond:
        print(f"— {e['name']} at {e['hur']}:{e['min']:02d} | {e['des']}")

while True:
    print("\n--- Personal Planner ---")
    print("1. Add event")
    print("2. View all events")
    print("3. Delete event")
    print("4. Find events by date")
    print("5. Exit")

    try:
        a = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a number from 1 to 5")
        continue

    if a == 1:
        ad_ev()
    elif a == 2:
        view_evs()
    elif a == 3:
        del_ev()
    elif a == 4:
        find_by_date()
    elif a == 5:
        print("Goodbye!")
        break
    else:
        print("Invalid choice")