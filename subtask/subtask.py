import json

from edit_task.edit_task import edit_title
from validation import ask_task_index, is_cancel
from view_task.view_task import (
    STATUS_OPEN,
    STATUS_DONE,
    count_done_subtasks,
    format_task_line,
    is_valid_task_number,
)


def print_tasks_with_subtasks(tasks):
    """Print tasks grouped by status, including their subtasks."""
    if len(tasks) == 0:
        print("\nYou have no tasks yet.")
        return False

    for status in (STATUS_OPEN, STATUS_DONE):
        print(f"\n=== {status} ===")
        found = False

        for i in range(len(tasks)):
            task = tasks[i]
            if task["status"] == status:
                print(format_task_line(i + 1, task))
                for j in range(len(task["subtasks"])):
                    subtask = task["subtasks"][j]
                    print(
                        f"    {j + 1}. {subtask['title']} "
                        f"({subtask['status']})"
                    )
                found = True

        if not found:
            print("(no tasks)")

    return True


def ask_yes_no(question):
    """Ask the user a yes-or-no question and return the answer."""
    print(f"\n{question}")
    print("""
    ┌─────────── CONFIRM ──────────┐
    │  [1]  Yes                    │
    │  [2]  No                     │
    │  [0]  Back                   │
    └──────────────────────────────┘
    """)

    while True:
        answer = input("Enter an option: ").strip()
        if answer == "1":
            return True
        if answer == "2" or is_cancel(answer):
            return False
        print("Please enter 0, 1 or 2.")


def ask_subtask_title():
    """Prompt for a subtask title, or return None on cancellation."""
    while True:
        title = input("Enter the subtask title: ").strip()
        if is_cancel(title):
            return None
        if title != "":
            return title
        print("Title cannot be empty.")


def create_subtask(task, title):
    """Create and append a subtask with an open status."""
    subtask = {"title": title, "status": STATUS_OPEN}
    task["subtasks"].append(subtask)
    return subtask


def mark_subtask_done(task, index):
    """Mark the selected subtask as done and report whether it changed."""
    subtask = task["subtasks"][index]
    if subtask["status"] == STATUS_DONE:
        return False
    subtask["status"] = STATUS_DONE
    return True


def print_subtasks(task):
    """Print a task's subtasks and the number completed."""
    subtasks = task["subtasks"]
    done_count = count_done_subtasks(subtasks)
    print(f"\n{task['title']} - {done_count}/{len(subtasks)} subtasks done")
    for i in range(len(subtasks)):
        subtask = subtasks[i]
        print(
            f"    {i + 1}. {subtask['title']} "
            f"({subtask['status']})"
        )


def add_subtask(tasks):
    """Add one or more subtasks to a task selected by the user."""
    if not print_tasks_with_subtasks(tasks):
        return

    index = ask_task_index(tasks, "for the new subtask")
    if index is None:
        return
    task = tasks[index]

    while True:
        title = ask_subtask_title()
        if title is None:
            return
        create_subtask(task, title)
        with open("tasks.json", "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4, ensure_ascii=False)
        print(f"Subtask added: {title}")
        print_subtasks(task)

        if not ask_yes_no("Add another subtask?"):
            return


def select_subtask_to_complete(tasks):
    """Let the user mark subtasks of a selected task as done."""
    if not print_tasks_with_subtasks(tasks):
        return

    index = ask_task_index(tasks, "to select")
    if index is None:
        return
    task = tasks[index]

    if len(task["subtasks"]) == 0:
        print("This task has no subtasks yet.")
        return

    print_subtasks(task)

    while True:
        while True:
            number = input(
                "Enter the subtask number to mark as done: "
            ).strip()
            if is_cancel(number):
                return
            if is_valid_task_number(number, len(task["subtasks"])):
                break
            print("Subtask not found.")

        if mark_subtask_done(task, int(number) - 1):
            with open("tasks.json", "w", encoding="utf-8") as file:
                json.dump(tasks, file, indent=4, ensure_ascii=False)
            print("Subtask marked as done.")
        else:
            print("Subtask is already done.")
        print_subtasks(task)

        if count_done_subtasks(task["subtasks"]) == len(task["subtasks"]):
            print("All subtasks of this task are done.")
            return

        if not ask_yes_no("Mark another subtask as done?"):
            return


def edit_subtask(tasks):
    """Let the user edit a subtask title."""
    while True:
        if not print_tasks_with_subtasks(tasks):
            return

        index = ask_task_index(tasks, "to select")

        if index is None:
            return

        task = tasks[index]

        if len(task["subtasks"]) == 0:
            print("This task has no subtasks yet.")
            continue

        while True:
            print_subtasks(task)

            number = input("Enter the subtask number to edit: ").strip()

            if is_cancel(number):
                break

            if not is_valid_task_number(number, len(task["subtasks"])):
                print("Subtask not found.")
                continue

            subtask = task["subtasks"][int(number) - 1]

            if edit_title(subtask):
                with open("tasks.json", "w", encoding="utf-8") as file:
                    json.dump(tasks, file, indent=4, ensure_ascii=False)

                print("Subtask updated successfully.")
                print_subtasks(task)
                return


def subtask_menu(tasks):
    """Display the subtask menu and dispatch the selected action."""
    while True:
        print("""
    ┌──────── SUBTASK MENU ────────┐
    │  [1]  Add subtask            │
    │  [2]  Mark subtask as done   │
    │  [3]  Edit subtask           │
    │  [4]  Delete subtask         │
    │  [0]  Back to main menu      │
    └──────────────────────────────┘
    """)

        choice = input("Enter an option: ").strip()

        if choice == "1":
            add_subtask(tasks)
        elif choice == "2":
            select_subtask_to_complete(tasks)
        elif choice == "3":
            edit_subtask(tasks)
        elif choice == "4":
            from delete_task.delete_task import select_subtask_to_delete
            select_subtask_to_delete(tasks)
        elif is_cancel(choice):
            return
        else:
            print("Invalid choice. Please enter 0, 1, 2, 3 or 4.")
            continue

        input("\nPress Enter to continue...")

        
