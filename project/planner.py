from __future__ import annotations
from datetime import date, time, timedelta
from dataclasses import dataclass
from datetime import datetime
import math


PRIORITY_RANK = {"high": 0, "medium": 1, "low": 2}


@dataclass
class Task:
    id: int
    title: str
    subject: str
    due_date: str      # "YYYY-MM-DD"
    due_time: str      # "HH:MM" (always 5 chars in Option A)
    priority: str      # "low" | "medium" | "high"
    estimate_min: int
    status: str = "pending"  # "pending" | "done"


    def due_datetime(self) -> datetime:
        return datetime.fromisoformat(f"{self.due_date}T{self.due_time}")

    def sort_key(self):
        return (
            0 if self.status == "pending" else 1,
            self.due_datetime(),
            PRIORITY_RANK[self.priority],
        )


def task_from_dict(d: dict) -> Task:
    return Task(
        id=int(d["id"]),
        title=d["title"],
        subject=d["subject"],
        due_date=d["due_date"],
        due_time=d["due_time"],
        priority=d["priority"],
        estimate_min=int(d["estimate_min"]),
        status=d.get("status", "pending"),
    )


def task_to_dict(t: Task) -> dict:
    return {
        "id": t.id,
        "title": t.title,
        "subject": t.subject,
        "due_date": t.due_date,
        "due_time": t.due_time,
        "priority": t.priority,
        "estimate_min": t.estimate_min,
        "status": t.status,
    }

class Planner:
    def add_task_from_dict(self, d: dict):
        """
        Add a task dict (no id) as a new Task with a new id.
        """
        t = self.add_task(
            title=d["title"],
            subject=d["subject"],
            due_date=d["due_date"],
            due_time=d["due_time"],
            priority=d["priority"],
            estimate_min=int(d["estimate_min"]),
        )
        t.status = d.get("status", "pending")
        return t

    def schedule(self, today: date, horizon_days: int = 14):
        """
        Return a dict mapping date -> list of (task_id, title, minutes).
        Includes only pending tasks.
        """
        plan: dict[date, list[tuple[int, str, int]]] = {}

        end_day = today + timedelta(days=horizon_days - 1)

        pending = [t for t in self.tasks if t.status == "pending"]

        for t in pending:
            due = date.fromisoformat(t.due_date)

            # Overdue: schedule everything today
            if due < today:
                plan.setdefault(today, []).append((t.id, t.title, t.estimate_min))
                continue

            days_left = (due - today).days + 1  # include today
            daily = math.ceil(t.estimate_min / days_left)

            d = today
            while d <= due and d <= end_day:
                plan.setdefault(d, []).append((t.id, t.title, daily))
                d += timedelta(days=1)

        # Optional: sort each day's items by minutes (desc) then title
        for d in plan:
            plan[d].sort(key=lambda x: (-x[2], x[1].lower()))

        return plan


    def undo_done(self, task_id: int) -> None:
        t = self.get(task_id)
        t.status = "pending"


    def delete(self, task_id: int) -> None:
        # Raise ValueError if not found (via get)
        t = self.get(task_id)
        self.tasks.remove(t)

    def __init__(self, tasks: list[Task] | None = None):
        self.tasks: list[Task] = tasks or []

    def next_id(self) -> int:
        if not self.tasks:
            return 1
        return max(t.id for t in self.tasks) + 1

    def add_task(self, *, title: str, subject: str, due_date: str, due_time: str,
                 priority: str, estimate_min: int) -> Task:
        t = Task(
            id=self.next_id(),
            title=title,
            subject=subject,
            due_date=due_date,
            due_time=due_time,
            priority=priority,
            estimate_min=estimate_min,
            status="pending",
        )
        self.tasks.append(t)
        return t

    def list_tasks(self) -> list[Task]:
        return sorted(self.tasks, key=lambda t: t.sort_key())

    def get(self, task_id: int) -> Task:
        for t in self.tasks:
            if t.id == task_id:
                return t
        raise ValueError

    def mark_done(self, task_id: int) -> None:
        t = self.get(task_id)
        t.status = "done"



def parse_date(s: str) -> date:
    """
    Require exact YYYY-MM-DD (including leading zeros).
    Raise ValueError if invalid or not a real date.
    """
    try:
        y, m, d = s.split("-")
        if len(y) != 4 or len(m) != 2 or len(d) != 2:
            raise ValueError
        return date(int(y), int(m), int(d))
    except Exception as e:
        raise ValueError from e


def parse_time_optional(s: str) -> str:
    """
    Accept "" (blank) meaning default 23:59, or accept HH:MM in 24-hour time.
    Return normalized 'HH:MM' string.
    """
    s = s.strip()
    if s == "":
        return "23:59"

    # enforce exact HH:MM
    if len(s) != 5 or s[2] != ":":
        raise ValueError

    hh, mm = s.split(":")
    if not (hh.isdigit() and mm.isdigit()):
        raise ValueError

    h = int(hh)
    m = int(mm)
    if not (0 <= h <= 23 and 0 <= m <= 59):
        raise ValueError

    return f"{h:02}:{m:02}"


def normalize_priority(s: str) -> str:
    """
    Accept low/medium/high (case-insensitive). Return normalized lowercase.
    """
    p = s.strip().lower()
    if p in ("low", "medium", "high"):
        return p
    raise ValueError


def parse_estimate_minutes(s: str) -> int:
    """
    Parse a positive integer number of minutes.
    """
    s = s.strip()
    if not s.isdigit():
        raise ValueError
    n = int(s)
    if n <= 0:
        raise ValueError
    return n


def normalize_text_field(s: str, *, default: str | None = None) -> str:
    """
    Strip whitespace. If empty:
      - return default if provided
      - else raise ValueError
    """
    val = s.strip()
    if val:
        return val
    if default is not None:
        return default
    raise ValueError
