Study/Task Planner:

Author:
Name: Mateus Carneiro
Course: CS50’s Introduction to Programming with Python
Year: 2026


My final project is a study planner, a command-line application written in Python that helps students manage assignments and study tasks efficiently.

Users can add tasks with a due date, priority and write the estimated time taken to complete said task. They can then mark as completed, generate an auto-scheduling study suggestion, and import/export tasks using CSV files.

The project is designed to be simple, reliable, and practical, while demonstrating core Python concepts such as file I/O, classes, testing, and data validation.

Features:

-   Add, list, delete, and update study tasks
-   Mark tasks as done or pending
-   Automatically generate a study schedule based on deadlines and estimated time
-   Persistent storage using JSON
-   CSV import/export for backup or bulk editing
-   Fully tested with pytest

How to run:

Within the project directory, you can type in the terminal python project.py
You will see a menu with numbered options. Enter the number corresponding to the action you want to perform.

Menu Options:

| Option | Description                                               |
| ------ | --------------------------------------------------------- |
| 1      | List all tasks (sorted by status, due date, and priority) |
| 2      | Add a new task                                            |
| 3      | Mark a task as done                                       |
| 4      | Undo a completed task                                     |
| 5      | Delete a task                                             |
| 6      | Generate an auto-schedule suggestion                      |
| 7      | Export tasks to `tasks.csv`                               |
| 8      | Import tasks from `tasks.csv`                             |
| 9      | Save tasks to `planner.json`                              |
| 10     | Quit the program                                          |

Auto-Scheduling Logic:

The auto-schedule feature distributes study time evenly across the days leading up to a task’s deadline.

For each pending task:
-   The number of days remaining until the due date is calculated
-   The estimated minutes are divided evenly across those days
-   Overdue tasks are scheduled entirely for today
-   This produces a realistic and easy-to-follow study plan.

CSV Import / Export :

The CSV file must have the following format:

title,subject,due_date,due_time,priority,estimate_min,status

Example Row
Finish CS50 Project,CS50P,2026-01-20,23:59,high,120,pending

IDs are not stored in CSV files, they are reassigned automatically when tasks are imported, the CSV import adds tasks to memory (use Save to persist them).

Data Storage:

-planner.json is the primary storage file
-It is automatically created when saving tasks

-To restore tasks from CSV:
-   Delete planner.json
-   Import CSV
-   Save

Design Choices:

-   JSON is used for persistent storage due to its simplicity and readability
-   CSV is used for portability and bulk editing
-   Validation logic is separated from user input to ensure testability
-   Auto-scheduling prioritizes clarity over complexity
-   Menu-based interface keeps the program beginner-friendly

Demo Video:
URL here: https://youtu.be/xyB4Tx8XEho

