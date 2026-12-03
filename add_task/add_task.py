from datetime import datetime, timedelta
import json
from pathlib import Path

TASKS_FILE = Path(__file__).resolve().parents[1] / "tasks.json"


def cancelation(value):
    """Print a cancellation message and return True for the cancel key."""
    if value == "0":
        print("Task cancelled")
        return True


def add_task(tasks):
    """Collect task details and add a task to the task list."""
    while True:
        title = input("Enter your title: ")
        if cancelation(title):
            return
        elif title.strip() == "":
            print("Name is a required field:")
        else:
            break

    description = input("Enter your description: ")
    if cancelation(description):
        return

    priorities = {"1": "Low", "2": "Medium", "3": "High"}

    while True:
        choice_priority = input(
            "Enter a priority - 1 Low, 2 Medium, 3 High "
            "[default: Medium]: "
        )

        if cancelation(choice_priority):
            return
        if choice_priority == "":
            priority = "Medium"
            break
        elif choice_priority in priorities:
            priority = priorities[choice_priority]
            break
        else:
            print("Please enter 1, 2, 3 or press Enter for Medium.")

    print("""
    ┌──────────── DUE DATE ────────┐
    │  [1]  Today                  │
    │  [2]  Tomorrow               │
    │  [3]  In a week              │
    │  [0]  Cancel                 │
    └──────────────────────────────┘
    """)

    while True:
        due_date = input(
            "Enter a due date (DD.MM.YYYY) or an option: "
        ).strip()

        if due_date == "0":
            print("Task cancelled")
            return

        if due_date == "1":
            due_date = datetime.today().strftime("%d.%m.%Y")
        elif due_date == "2":
            due_date = (
                datetime.today() + timedelta(days=1)
            ).strftime("%d.%m.%Y")
        elif due_date == "3":
            due_date = (
                datetime.today() + timedelta(days=7)
            ).strftime("%d.%m.%Y")

        try:
            parsed_date = datetime.strptime(due_date, "%d.%m.%Y")

            if parsed_date.date() >= datetime.today().date():
                break
            else:
                print("Invalid date! Date cannot be in the past.")
                continue

        except ValueError:
            print("Invalid date format! Use DD.MM.YYYY.")

    task = {
        "title": title,
        "description": description,
        "priority": priority,
        "due_date": due_date,
        "status": "Open",
        "subtasks": [],
    }

    tasks.append(task)
    with TASKS_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)
    print(f"Task added: {title}")
