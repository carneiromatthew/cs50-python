import csv
from planner import (
    parse_date,
    parse_time_optional,
    normalize_priority,
    parse_estimate_minutes,
    normalize_text_field,
)

FIELDNAMES = ["title", "subject", "due_date", "due_time", "priority", "estimate_min", "status"]


def export_csv(tasks, filename: str = "tasks.csv") -> None:
    """
    Export a list of Task objects to CSV.
    """
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for t in tasks:
            writer.writerow({
                "title": t.title,
                "subject": t.subject,
                "due_date": t.due_date,
                "due_time": t.due_time,
                "priority": t.priority,
                "estimate_min": t.estimate_min,
                "status": t.status,
            })


def import_csv(filename: str = "tasks.csv") -> list[dict]:

    imported: list[dict] = []
    with open(filename, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError


        for col in FIELDNAMES:
            if col not in reader.fieldnames:
                raise ValueError

        for row in reader:
            title = normalize_text_field(row["title"])
            subject = normalize_text_field(row["subject"], default="General")

            due_date = parse_date(row["due_date"].strip()).isoformat()
          
            due_time = parse_time_optional(row["due_time"])

            priority = normalize_priority(row["priority"])
            estimate_min = parse_estimate_minutes(str(row["estimate_min"]))

            status = row["status"].strip().lower()
            if status not in ("pending", "done"):
                raise ValueError

            imported.append({
                "title": title,
                "subject": subject,
                "due_date": due_date,
                "due_time": due_time,
                "priority": priority,
                "estimate_min": estimate_min,
                "status": status,
            })

    return imported
