
import json
from datetime import datetime, date

from view_task.view_task import print_all_tasks
from validation import is_cancel, is_valid_title, ask_task_index


def edit_title(task):
    """Prompt for and update a task title."""
    print(f"Current title: {task['title']}")

    while True:
        title = input("Enter a new title: ").strip()

        if is_cancel(title):
            return False

        if is_valid_title(title):
            task["title"] = title
            return True

        print("Title cannot be empty.")


def edit_description(task):
    """Prompt for and update a task description."""
    print(f"Current description: {task['description']}")

    description = input("Enter a new description: ").strip()

    if is_cancel(description):
        return False

    task["description"] = description
    return True


def edit_priority(task):
    """Prompt for and update a task priority."""
    print(f"Current priority: {task['priority']}")

    priorities = {"1": "Low", "2": "Medium", "3": "High"}

    while True:
        choice = input(
            "Enter a new priority - 1 Low, 2 Medium, 3 High: "
        ).strip()

        if is_cancel(choice):
            return False

        if choice in priorities:
            task["priority"] = priorities[choice]
            return True

        print("Please enter 1, 2 or 3.")


def edit_due_date(task):
    """Prompt for and update a task due date."""
    print(f"Current due date: {task['due_date']}")

    while True:
        new_date = input(
            "Enter a new due date (DD.MM.YYYY): "
        ).strip()

        if is_cancel(new_date):
            return False

        try:
            valid_date = datetime.strptime(new_date, "%d.%m.%Y").date()

        except ValueError:
            print("Invalid date. Use DD.MM.YYYY.")
            continue

        if valid_date < date.today():
            print("Due date cannot be in the past.")
            continue

        task["due_date"] = valid_date.strftime("%d.%m.%Y")
        return True


def edit_task(tasks):
    """Show tasks and let the user edit one of their fields."""
    while True:
        if not print_all_tasks(tasks):
            return

        index = ask_task_index(tasks, "to edit")

        if index is None:
            return

        task = tasks[index]

        while True:
            print(f"\nSelected task: {task['title']}")
            print("""
    ┌───────── EDIT TASK ──────────┐
    │  [1]  Edit title             │
    │  [2]  Edit description       │
    │  [3]  Edit priority          │
    │  [4]  Edit due date          │
    │  [0]  Back                   │
    └──────────────────────────────┘
    """)

            choice = input("Enter an option: ").strip()

            if choice == "1":
                changed = edit_title(task)

            elif choice == "2":
                changed = edit_description(task)

            elif choice == "3":
                changed = edit_priority(task)

            elif choice == "4":
                changed = edit_due_date(task)

            elif is_cancel(choice):
                break

            else:
                print("Invalid option. Please try again.")
                continue

            if changed:
                with open("tasks.json", "w", encoding="utf-8") as file:
                    json.dump(tasks, file, indent=4, ensure_ascii=False)

                print("Task updated successfully.")
