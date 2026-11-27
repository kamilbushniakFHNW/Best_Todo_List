# Best_ToDo_List (CLI Version)

A command-line to-do list manager written in Python. You can add tasks with a priority and due date, view them, mark them as done, edit and delete them, split them into subtasks, see overdue tasks and export everything as a PDF. All tasks are saved in `tasks.json`, so nothing is lost when you close the program.

Group project for the module *Programming Foundations* (FHNW, Autumn Semester 2026).

## Team

|   | Team Member         | User Stories                                                   |
| - | ------------------- | -------------------------------------------------------------- |
| 1 | Thasmini Thayaparan | U1 Main Menu, U8 Exit the Program, U12 Export PDF, U13 Subtasks |
| 2 | Andrii Kyrychenko   | U2 Add Task, U3 Priority, U11 Reload Tasks                     |
| 3 | Kamil Bušniak       | U4 View Tasks, U5 Mark Task as Done, U6 Validation             |
| 4 | Naveena Nagarajah   | U7 Delete Task & Subtask, U9 Edit Task, U10 Show Overdue Tasks |

## How to Run

Requires Python 3.10 or newer (the menu uses `match`/`case`).

Install the PDF package once:

```
python3 -m pip install fpdf2
```

Then start the program:

```
python3 main.py
```

## Project Structure

```
Best_Todo_List/
├── main.py            # starts the app, loads the tasks and shows the main menu
├── tasks.json         # saved tasks
├── validation.py      # shared input checks used by all features
├── add_task/          # U2, U3
├── view_task/         # U4
├── mark_done/         # U5
├── delete_task/       # U7
├── edit_task/         # U9
├── overdue_task/      # U10
├── export_pdf/        # U12
└── subtask/           # U13
```

Each feature lives in its own package (a folder with an `__init__.py`). `main.py` imports the features and calls them from the menu.

## Task Data Format

Every task is stored as a dictionary. All tasks together form a list, which is saved to `tasks.json`.

```json
{
    "title": "Finish project report",
    "description": "Chapters 1 to 3",
    "priority": "High",
    "due_date": "15.12.2026",
    "status": "Done",
    "done_date": "27.11.2026",
    "subtasks": [
        {"title": "Write introduction", "status": "Done"},
        {"title": "Add charts", "status": "Done"}
    ]
}
```

| Key           | Allowed values                                            |
| ------------- | --------------------------------------------------------- |
| `title`       | any text, not empty                                       |
| `description` | any text, can be empty                                    |
| `priority`    | `Low`, `Medium`, `High`                                   |
| `due_date`    | date in the format `DD.MM.YYYY`, today or later           |
| `status`      | `Open` or `Done`                                          |
| `done_date`   | date the task was marked as done, only on `Done` tasks    |
| `subtasks`    | list of `{"title", "status"}` dicts                       |

New tasks always start with the status `Open`.

## Design Decisions

- **Task numbers** are the position in the task list, starting at 1. A task keeps the same number in every view (View, Mark as done, Delete, Edit), even when the list is split into Open and Done.
- **Cancel rule:** typing `0` at any question goes back to the menu without changing anything. This is explained once in the main menu and not repeated in every question.
- **Subtasks and the parent task:** when a task with open subtasks is marked as done, the user is asked whether to mark the subtasks as done too. Deleting a task also deletes its subtasks.
- **Due dates** must be today or later.

## Coding Conventions

- We follow PEP 8. Functions and variables use `snake_case` (e.g. `print_menu`, `get_user_choice`), constants use `UPPER_CASE` (e.g. `TASKS_FILE`).
- Check your files with `pycodestyle <file>.py` before you push.
- Shared input checks (cancel, title, task number) live in `validation.py`. Import them instead of writing your own loops.
- Functions return values where possible and leave printing to the code that calls them.
- Pull before you start working, commit your own files only, and push when a feature works. Don't commit test data in `tasks.json`.

---

## User Stories

### U1: Main Menu

> **As a** student,
> **I want to** see a numbered main menu when the app starts,
> **So that** I can easily find and use every function of the app without remembering commands.

**Owner:** Thasmini

#### Acceptance Criteria

- **Start Screen:** When the program starts, the main menu displays the following options:
  - `1.` Add task
  - `2.` View tasks
  - `3.` Mark task as done
  - `4.` Delete task
  - `5.` Show overdue tasks
  - `6.` Subtasks
  - `7.` Export PDF
  - `8.` Edit task
  - `0.` Exit
- **Cancel Hint:** The menu explains that typing `0` at any question goes back to the menu.
- **Selection:** The user selects an option by entering a number (0–8) and pressing Enter.
- **Return to Menu:** Completing an operation automatically returns the user to the main menu.
- **Input Validation:** Any other input displays `"Invalid choice. Please enter a number from 0 to 8."` and re-displays the menu.

---

### U2: Add Task

> **As a** student,
> **I want to** add new tasks to my to-do list,
> **So that** I can organize and keep track of my assignments.

**Owner:** Andrii

#### Acceptance Criteria

- **Menu Option:** The user can select "Add task" from the main menu.
- **Task Title:** The user must enter a title. An empty title or a title with only spaces is rejected.
- **Description:** The user can enter an optional description.
- **Due Date:** The user enters a due date in the format `DD.MM.YYYY`. Dates in the past are rejected.
- **Cancel:** The user can cancel the creation at any step by typing `0`. No task is created.
- **Status:** A new task is saved with the status `Open`.

---

### U3: Priority

> **As a** student,
> **I want to** assign a priority to my tasks,
> **So that** I know which tasks are most important and should be completed first.

**Owner:** Andrii

#### Acceptance Criteria

- **Priority Option:** The user can choose between `Low`, `Medium` and `High`.
- **Selection:** The user selects a priority by entering a number (`1` Low, `2` Medium, `3` High).
- **Default Priority:** If the user just presses Enter, the task automatically receives `Medium` priority.
- **Display:** The priority is shown when viewing tasks.

---

### U4: View Tasks

> **As a** student,
> **I want to** view my tasks and their details,
> **So that** I can see what I have to do and check the information of each task.

**Owner:** Kamil

#### Acceptance Criteria

- **View All Tasks:** The user sees all tasks grouped by status (`Open`, `Done`), each with title, priority, due date and subtask progress.
- **View Single Task:** The user can select one task by its number to see its full details.
- **Task Details:** The detail view shows the title, description, priority, due date, status, done date (for done tasks) and all subtasks.
- **Empty List:** If there are no tasks, the CLI shows a clear message instead of an empty list.
- **Tasks Unchanged:** Viewing tasks does not modify them.

---

### U5: Mark Task as Done

> **As a** student,
> **I want to** mark a task as done,
> **So that** I can see what I have completed and focus on the remaining tasks.

**Owner:** Kamil

#### Acceptance Criteria

- **Mark as Done:** The user can mark any `Open` task as done by its number.
- **Updated Status:** After marking, the task's status changes to `Done` and today's date is saved as the done date.
- **Open Subtasks:** If the task still has open subtasks, the user is asked whether to mark them as done too. Answering `no` changes nothing.
- **Already Done:** If the task is already done, the CLI informs the user and makes no change.
- **List Update:** The CLI immediately displays the task in the `Done` group, with `marked as done: DD.MM.YYYY`.

---

### U6: Validation and Error Handling

> **As a** student,
> **I want to** get clear messages when I enter something invalid,
> **So that** I can correct my mistake without the program crashing or losing my data.

**Owner:** Kamil

#### Acceptance Criteria

- **Empty Title:** A task cannot be created with an empty title or a title with only spaces.
- **Invalid Due Date:** A due date in the wrong format, a non-existent date or a date in the past is rejected, and the expected format is shown.
- **Invalid Priority:** A priority outside the allowed values is rejected, and the allowed values are shown.
- **Unknown Task:** If the user selects a task number that does not exist, the CLI shows the valid range.
- **Invalid Menu Choice:** If the user enters an unknown menu option, the CLI shows the valid options.
- **Retry Input:** After an invalid input, the user is asked to enter the value again.
- **One Cancel Rule:** Typing `0` goes back to the menu in every question.
- **No Crash:** Invalid input never stops the program or causes an unhandled error.
- **Data Unchanged:** Existing tasks are not changed when an input is rejected or cancelled.

---

### U7: Delete Task & Subtask

> **As a** student,
> **I want to** delete tasks and subtasks that I no longer need,
> **So that** I can keep my task list organized and up to date.

**Owner:** Naveena

#### Acceptance Criteria

- **Select Task or Subtask:** The user can select a task, or a subtask of a task, to delete by its number.
- **Confirmation:** The system asks the user to confirm with `yes` or `no` before deleting.
- **Cancel Deletion:** Answering `no` or typing `0` cancels the deletion without changing the task list.
- **Delete:** After confirming, the selected task or subtask is removed.
- **Updated List:** After deletion, the CLI displays the updated list.

---

### U8: Exit the Program

> **As a** student,
> **I want to** exit the program from the main menu,
> **So that** I can close the application whenever I want.

**Owner:** Thasmini

#### Acceptance Criteria

- **Exit Option:** The user can select `0` in the main menu to exit the program.
- **Goodbye Message:** The CLI shows `"Goodbye!"` before closing.
- **Tasks Saved:** All tasks are saved before the program ends.

---

### U9: Edit Task

> **As a** student,
> **I want to** edit a task after I created it,
> **So that** I can fix mistakes or update it when my plans change.

**Owner:** Naveena

#### Acceptance Criteria

- **Select Task:** The user can select a task to edit by its number.
- **Edit Fields:** The user can change the title, description, priority or due date.
- **Same Rules as Add:** The new title cannot be empty, the priority must be `Low`, `Medium` or `High`, and the due date must be valid and not in the past.
- **Confirmation:** After each change, the CLI confirms the update.
- **Go Back:** The user can return to the main menu with `0` at any time.

---

### U10: Show Overdue Tasks

> **As a** student,
> **I want to** see which tasks are overdue,
> **So that** I can easily identify missed deadlines and prioritize unfinished work.

**Owner:** Naveena

#### Acceptance Criteria

- **Check Due Dates:** The program compares the due dates of all open tasks with the current date.
- **Show Overdue Tasks:** Every open task whose due date has passed is listed, with the due date highlighted in red.
- **Done Tasks Excluded:** Tasks with the status `Done` are never shown as overdue.
- **No Overdue Tasks:** If there are no overdue tasks, the CLI shows `"(no overdue tasks)"`.

---

### U11: Reload Tasks

> **As a** student,
> **I want to** have my tasks saved and reloaded automatically when I restart the app,
> **So that** I can continue where I stopped last time without entering my tasks again.

**Owner:** Andrii

#### Acceptance Criteria

- **Automatic Save:** Every change (add, mark as done, edit, delete, subtasks) is saved immediately to `tasks.json`.
- **Saved Data:** For each task, the file stores the fields described in [Task Data Format](#task-data-format), including all subtasks with their own status.
- **Reload at Start:** When the program starts, all tasks are loaded from `tasks.json` before the main menu appears.
- **Missing or Broken File:** If `tasks.json` does not exist or cannot be read, the program starts with an empty list instead of crashing.

---

### U12: Export PDF

> **As a** student,
> **I want to** export my to-do list as a PDF,
> **So that** I can print it, share it with my group or keep an overview of my tasks outside the app.

**Owner:** Thasmini

#### Acceptance Criteria

- **Menu Option:** Accessible via option `7` in the main menu.
- **Report Content:** The PDF contains a header, the export date (`DD.MM.YYYY`) and all tasks with title, due date, priority, status and subtasks.
- **File Naming:** The file is named `todo_DD-MM-YYYY.pdf` using the current date.
- **Confirmation:** On success, the CLI shows `"Report saved as <file name>"`.
- **Empty List:** If there are no tasks, the CLI shows `"You have no tasks to export."`
- **Error Handling:** If the file cannot be saved, the CLI shows `"Export failed: the file could not be saved."`

---

### U13: Subtasks

> **As a** student,
> **I want to** split a task into subtasks,
> **So that** I can work on a big task piece by piece and see my progress.

**Owner:** Thasmini

#### Acceptance Criteria

- **Subtask Menu:** Option `6` in the main menu opens the subtask menu.
- **Add Subtask:** The user selects a task by its number and enters a subtask title. An empty title shows `"Title cannot be empty."` and asks again.
- **Edit Subtask:** The user can change the title of an existing subtask.
- **Mark Subtask as Done:** Each subtask can be marked as `Done` on its own.
- **Progress:** Subtasks are shown indented below their task, together with a progress count (e.g. `"2/3 subtasks done"`).
- **Go Back:** The user can return to the main menu with `0` at any time.