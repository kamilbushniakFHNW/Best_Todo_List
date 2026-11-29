
import json
from datetime import datetime, date
from view_task.view_task import print_all_tasks
from validation import is_cancel, is_valid_title, is_valid_task_number, ask_task_index


def edit_title(task):
    print(f"Current title: {task['title']}")

    while True:
        title = input("Enter new title: ").strip()

        if is_cancel(title):
            return False

        if is_valid_title(title):
            task["title"] = title
            return True

        print("Title cannot be empty.")


def edit_description(task):
    print(f"Current description: {task['description']}")

    description = input("Enter new description: ").strip()

    if is_cancel(description):
        return False

    task["description"] = description
    return True


def edit_priority(task):
    print(f"Current priority: {task['priority']}")

    priorities = {"1": "Low", "2": "Medium", "3": "High"}

    while True:
        choice = input("Choose priority - 1 Low, 2 Medium, 3 High: ").strip()

        if is_cancel(choice):
            return False

        if choice in priorities:
            task["priority"] = priorities[choice]
            return True

        print("Please enter 1, 2 or 3.")


def edit_due_date(task):
    print(f"Current due date: {task['due_date']}")

    while True:
        new_date = input("Enter new due date (DD.MM.YYYY): ").strip()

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
    while True:
        if not print_all_tasks(tasks):
            return

        index = ask_task_index(tasks, "edit")

        if index is None:
            return

        task = tasks[index]

        while True:
            print("\n===== EDIT TASK =====")
            print(f"Selected task: {task['title']}")
            print("1. Edit Title")
            print("2. Edit Description")
            print("3. Edit Priority")
            print("4. Edit Due Date")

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


def edit_subtask(tasks):
    while True:
        if not print_all_tasks(tasks):
            return

        task_index = ask_task_index(tasks, "select")

        if task_index is None:
            return

        task = tasks[task_index]
        subtasks = task["subtasks"]

        if not subtasks:
            print("This task has no subtasks.")
            continue

        while True:
            print("\n===== SUBTASKS =====")

            for index, subtask in enumerate(subtasks, start=1):
                print(f"{index}. {subtask['title']}")

            number = input("Subtask number to edit: ").strip()

            if is_cancel(number):
                break

            if not is_valid_task_number(number, len(subtasks)):
                print("Subtask not found.")
                continue

            subtask = subtasks[int(number) - 1]

            if edit_title(subtask):
                with open("tasks.json", "w", encoding="utf-8") as file:
                    json.dump(tasks, file, indent=4, ensure_ascii=False)

                print("Subtask updated successfully.")
                return


def edit_menu(tasks):
    while True:
        print("\n===== EDIT MENU =====")
        print("1. Edit Task")
        print("2. Edit Subtask")
        print("0. Back to Main Menu")

        choice = input("Enter an option: ").strip()

        if choice == "1":
            edit_task(tasks)

        elif choice == "2":
            edit_subtask(tasks)

        elif is_cancel(choice):
            return

        else:
            print("Invalid option. Please try again.")
