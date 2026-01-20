from storage import load_tasks, save_tasks
from planner import (
    Planner, task_from_dict, task_to_dict,
    parse_date, parse_time_optional, normalize_priority,
    parse_estimate_minutes, normalize_text_field,
)
from datetime import date
from csv_io import export_csv, import_csv


def main():
    raw = load_tasks()

    tasks = []
    for d in raw:
        if "id" in d:
            tasks.append(task_from_dict(d))
    planner = Planner(tasks)

    while True:
        print("\nStudy Planner:")
        print("1) List tasks")
        print("2) Add task")
        print("3) Mark done")
        print("4) Undo done")
        print("5) Delete task")
        print("6) Auto-schedule suggestion")
        print("7) Export to CSV")
        print("8) Import from CSV")
        print("9) Save")
        print("10) Quit")


        choice = input("Choice: ").strip()

        if choice == "1":
            items = planner.list_tasks()
            if not items:
                print("No tasks yet.")
            else:
                for t in items:
                    print(f"#{t.id} [{t.status}] {t.due_date} {t.due_time} ({t.priority}) {t.subject} — {t.title} [{t.estimate_min}m]")


        elif choice == "2":
            try:
                title = normalize_text_field(input("Title: "))
                subject = normalize_text_field(input("Subject (blank = General): "), default="General")
                due_date = parse_date(input("Due date (YYYY-MM-DD): ").strip()).isoformat()
                due_time = parse_time_optional(input("Due time (HH:MM, blank = 23:59): "))
                priority = normalize_priority(input("Priority (low/medium/high): "))
                estimate = parse_estimate_minutes(input("Estimated minutes: "))

                t = planner.add_task(
                    title=title,
                    subject=subject,
                    due_date=due_date,
                    due_time=due_time,
                    priority=priority,
                    estimate_min=estimate,
                )
                print(f"Added task #{t.id}.")
            except ValueError:
                print("Invalid input. Task not added.")

        elif choice == "3":
            try:
                task_id = int(input("Task ID to mark done: ").strip())
                planner.mark_done(task_id)
                print(f"Marked #{task_id} as done.")
            except (ValueError, TypeError):
                print("Invalid task ID.")

        elif choice == "4":
            try:
                task_id = int(input("Task ID to undo: ").strip())
                planner.undo_done(task_id)
                print(f"Marked #{task_id} as pending.")
            except (ValueError, TypeError):
                print("Invalid task ID.")

        elif choice == "5":
            try:
                task_id = int(input("Task ID to delete: ").strip())
                planner.delete(task_id)
                print(f"Deleted task #{task_id}.")
            except (ValueError, TypeError):
                print("Invalid task ID.")

        elif choice == "6":
            plan = planner.schedule(date.today(), horizon_days=14)
            if not plan:
                print("No pending tasks to schedule.")
            else:
                for day in sorted(plan.keys()):
                    items = plan[day]
                    total = sum(minutes for _, _, minutes in items)
                    print(f"\n{day.isoformat()} — Total {total} min")
                    for task_id, title, minutes in items:
                        print(f"  #{task_id} {title} — {minutes} min")

        elif choice == "7":
            export_csv(planner.tasks, filename="tasks.csv")
            print("Exported to tasks.csv.")

        elif choice == "8":
            try:
                rows = import_csv("tasks.csv")
                print("First imported row:", rows[0] if rows else "NO ROWS")
                count = 0
                for d in rows:
                    planner.add_task_from_dict(d)
                    count += 1
                print(f"Imported {count} task(s) from tasks.csv.")
            except FileNotFoundError:
                print("tasks.csv not found.")
            except ValueError:
                print("Invalid CSV format or values.")


        elif choice == "9":
            save_tasks([task_to_dict(t) for t in planner.tasks])
            print("Saved to planner.json.")

        elif choice == "10":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try 1–10.")


if __name__ == "__main__":
    main()
