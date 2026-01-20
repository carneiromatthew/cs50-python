import pytest
from datetime import date
from planner import parse_date, parse_time_optional, normalize_priority, parse_estimate_minutes

from planner import Planner

def test_planner_assigns_ids():
    p = Planner()
    t1 = p.add_task(title="A", subject="S", due_date="2026-01-20", due_time="23:59", priority="medium", estimate_min=60)
    t2 = p.add_task(title="B", subject="S", due_date="2026-01-21", due_time="23:59", priority="medium", estimate_min=60)
    assert t1.id == 1
    assert t2.id == 2

def test_planner_sorting_pending_first_then_due_then_priority():
    p = Planner()
    p.add_task(title="Later", subject="S", due_date="2026-01-21", due_time="23:59", priority="low", estimate_min=30)
    p.add_task(title="Soon high", subject="S", due_date="2026-01-20", due_time="23:59", priority="high", estimate_min=30)
    p.add_task(title="Soon low", subject="S", due_date="2026-01-20", due_time="23:59", priority="low", estimate_min=30)

    items = p.list_tasks()
    assert [t.title for t in items][:2] == ["Soon high", "Soon low"]



def test_parse_date_valid():
    assert parse_date("2026-01-17") == date(2026, 1, 17)


def test_parse_date_invalid():
    with pytest.raises(ValueError):
        parse_date("2026-1-17")
    with pytest.raises(ValueError):
        parse_date("hello")
    with pytest.raises(ValueError):
        parse_date("2026-13-01")


def test_parse_time_optional():
    assert parse_time_optional("") == "23:59"
    assert parse_time_optional("09:00") == "09:00"
    assert parse_time_optional("23:59") == "23:59"

    with pytest.raises(ValueError):
        parse_time_optional("24:00")
    with pytest.raises(ValueError):
        parse_time_optional("9:000")


def test_normalize_priority():
    assert normalize_priority("HIGH") == "high"
    assert normalize_priority("medium") == "medium"
    with pytest.raises(ValueError):
        normalize_priority("urgent")


def test_parse_estimate_minutes():
    assert parse_estimate_minutes("60") == 60
    with pytest.raises(ValueError):
        parse_estimate_minutes("0")
    with pytest.raises(ValueError):
        parse_estimate_minutes("-5")
    with pytest.raises(ValueError):
        parse_estimate_minutes("abc")

def __init__(self, tasks=None):
    self.tasks = tasks or []

import pytest
from planner import Planner

def test_mark_done_and_undo():
    p = Planner()
    t = p.add_task(title="A", subject="S", due_date="2026-01-20", due_time="23:59",
                   priority="medium", estimate_min=60)
    assert t.status == "pending"

    p.mark_done(t.id)
    assert p.get(t.id).status == "done"

    p.undo_done(t.id)
    assert p.get(t.id).status == "pending"


def test_delete_task():
    p = Planner()
    t1 = p.add_task(title="A", subject="S", due_date="2026-01-20", due_time="23:59",
                    priority="medium", estimate_min=60)
    t2 = p.add_task(title="B", subject="S", due_date="2026-01-21", due_time="23:59",
                    priority="medium", estimate_min=60)

    p.delete(t1.id)
    assert len(p.tasks) == 1
    assert p.tasks[0].id == t2.id

    with pytest.raises(ValueError):
        p.get(t1.id)
from datetime import date
from planner import Planner

def test_schedule_spreads_minutes_until_due():
    p = Planner()
    p.add_task(title="Task", subject="S", due_date="2026-01-03", due_time="23:59",
               priority="medium", estimate_min=60)

    plan = p.schedule(today=date(2026, 1, 1), horizon_days=14)

    
    assert plan[date(2026, 1, 1)] == [(1, "Task", 20)]
    assert plan[date(2026, 1, 2)] == [(1, "Task", 20)]
    assert plan[date(2026, 1, 3)] == [(1, "Task", 20)]


def test_schedule_overdue_goes_to_today():
    p = Planner()
    p.add_task(title="Late", subject="S", due_date="2026-01-01", due_time="23:59",
               priority="medium", estimate_min=30)

    plan = p.schedule(today=date(2026, 1, 5), horizon_days=14)
    assert plan[date(2026, 1, 5)] == [(1, "Late", 30)]
