import os
from datetime import datetime
import json
from pathlib import Path

import add_task.add_task as add_task_module
import view_task.view_task as view_task_module
import delete_task.delete_task as delete_task_module
import subtask.subtask as subtask_module
import export_pdf.export_pdf as export_pdf_module
import mark_done.mark_done as mark_done_module
from edit_task.edit_task import edit_task
from overdue_task.overdue_task import show_overdue_tasks


def load_tasks():
    """Load tasks from disk, creating or backing up the file if needed."""
    try:
        with open("tasks.json", "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        with open("tasks.json", "w", encoding="utf-8") as file:
            json.dump([], file)

        return []

    except (json.JSONDecodeError, UnicodeDecodeError):
        date = datetime.now().strftime("%Y-%m-%d_%H-%M-%S-%f")
        backup = f"tasks_backup_{date}.json"

        os.rename("tasks.json", backup)

        print(f"tasks.json is broken, backup saved: {backup}")

        with open("tasks.json", "w", encoding="utf-8") as file:
            json.dump([], file)

        return []


tasks = load_tasks()


def print_menu():
    """Display the application banner and the main menu."""
    print(r"""
     ____  _____ ____ _____   _____ ___       ____   ___
    | __ )| ____/ ___|_   _| |_   _/ _ \     |  _ \ / _ \
    |  _ \|  _| \___ \ | |     | || | | |____| | | | | | |
    | |_) | |___ ___) || |     | || |_| |____| |_| | |_| |
    |____/|_____|____/ |_|     |_| \___/     |____/ \___/

    ★ ────────────────────────────────────────────────── ★
               Plan it. Do it. Check it off.  ✓
    ★ ────────────────────────────────────────────────── ★
    """)

    print("""
    ┌──────────── MENU ────────────┐
    │  [1]  Add task               │
    │  [2]  View tasks             │
    │  [3]  Edit task              │
    │  [4]  Mark task as done      │
    │  [5]  Delete task            │
    │  [6]  Subtasks               │
    │  [7]  Show overdue tasks     │
    │  [8]  Export PDF             │
    │  [0]  Exit                   │
    └──────────────────────────────┘
      Tip: [0] works everywhere - go back or cancel at any step.
    """)


def get_user_choice():
    """Read and return the user's selected menu option."""
    return input("Enter an option: ").strip()


def execute_choice(choice):
    """Run the action associated with a menu choice."""
    match choice:
        case "1":
            add_task_module.add_task(tasks)
        case "2":
            view_task_module.view_tasks(tasks)
        case "3":
            edit_task(tasks)
        case "4":
            mark_done_module.select_task_to_mark_done(tasks)
        case "5":
            delete_task_module.select_task_to_delete(tasks)
        case "6":
            subtask_module.subtask_menu(tasks)
        case "7":
            show_overdue_tasks(tasks)
        case "8":
            export_pdf_module.export_pdf(tasks)
        case "0":
            print("Goodbye!")
            return False
        case _:
            print("Invalid choice. Please enter a number from 0 to 8.")
    return True


def main():
    """Run the main menu until the user chooses to exit."""
    while True:
        print_menu()
        choice = get_user_choice()
        should_continue = execute_choice(choice)
        if not should_continue:
            break
        if choice in ("1", "2", "3", "4", "5", "7", "8"):
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
