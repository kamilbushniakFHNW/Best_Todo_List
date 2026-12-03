
import json

from subtask.subtask import ask_yes_no
from view_task.view_task import print_all_tasks
from validation import is_cancel, is_valid_task_number, ask_task_index


def delete_task(tasks, index):
    """Confirm and delete the task at the given index."""
    print(f"Selected task: {tasks[index]['title']}")

    if not ask_yes_no("Are you sure you want to delete this task?"):
        print("Deletion cancelled.")
        return False

    removed_task = tasks.pop(index)

    with open("tasks.json", "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)

    print(f"Task deleted: {removed_task['title']}")
    return True


def select_task_to_delete(tasks):
    """Show tasks and let the user choose one to delete."""
    while True:
        if not print_all_tasks(tasks):
            return

        index = ask_task_index(tasks, "to delete")

        if index is None:
            return

        if delete_task(tasks, index):
            print_all_tasks(tasks)
            return


def delete_subtask(task, index, tasks):
    """Confirm and delete the subtask at the given index."""
    print(f"Selected subtask: {task['subtasks'][index]['title']}")

    if not ask_yes_no("Are you sure you want to delete this subtask?"):
        print("Deletion cancelled.")
        return False

    removed_subtask = task["subtasks"].pop(index)

    with open("tasks.json", "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)

    print(f"Subtask deleted: {removed_subtask['title']}")
    return True


def select_subtask_to_delete(tasks):
    """Show tasks and let the user choose a subtask to delete."""
    while True:
        if not print_all_tasks(tasks):
            return

        task_index = ask_task_index(tasks, "to select")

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

            number = input("Enter the subtask number to delete: ").strip()

            if is_cancel(number):
                break

            if not is_valid_task_number(number, len(subtasks)):
                print("Subtask not found.")
                continue

            subtask_index = int(number) - 1

            if delete_subtask(task, subtask_index, tasks):
                print("Subtask list updated.")
                return
