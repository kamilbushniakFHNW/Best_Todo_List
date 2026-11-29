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



def printMenu():
    print("""
    +==========================================+
    |                                          |
    |        ✓  BEST TO-DO LIST  ✓             |
    |     Your very own task manager           |
    |                                          |
    +==========================================+

    ┌──────────── MENU ────────────┐
    │  [1]  Add task               │
    │  [2]  View tasks             │
    │  [3]  Mark task as done      │
    │  [4]  Delete task            │
    │  [5]  Show overdue tasks     │
    │  [6]  Add subtask            │
    │  [7]  Export PDF             │
    │  [8]  Edit tasks             │
    │  [0]  Exit                   │
    └──────────────────────────────┘
    """)

def placeholder(action_name):
    print(f"Feature ´action_name´ is not implemented yet")


def getUserChoice():
    return input("Enter an option: ").strip()

def executeTask(choice):
    match choice:
            case "1":
                add_task_module.add_task(tasks)
            case "2":
                view_task_module.view_tasks(tasks)
            case "3":
                mark_done_module.select_task_to_mark_done(tasks)
            case "4":
                delete_task_module.delete_menu(tasks)
            case "5":
                show_overdue_tasks(tasks)
            case "6":
                subtask_module.subtask_menu(tasks)
            case "7":
                export_pdf_module.export_pdf(tasks)
            case "8":
                edit_task(tasks)
            case "0":
                print("Goodbye!")
                return False
            case _:
                print("Invalid choice. Please enter a number from 0 to 8.")
    return True

def main():
    while True:
        printMenu()
        choice = getUserChoice()
        should_continue = executeTask(choice)
        if not should_continue:
            break

if __name__ == "__main__":
    main()