import os
import pytest
from planner import Planner
from csv_io import export_csv, import_csv

def test_csv_export_import_roundtrip(tmp_path):
    p = Planner()
    p.add_task(title="A", subject="S", due_date="2026-01-20", due_time="23:59", priority="medium", estimate_min=60)
    p.add_task(title="B", subject="General", due_date="2026-01-21", due_time="23:59", priority="high", estimate_min=30)

    csv_file = tmp_path / "tasks.csv"
    export_csv(p.tasks, filename=str(csv_file))

    rows = import_csv(filename=str(csv_file))
    assert len(rows) == 2
    assert rows[0]["title"] == "A"
    assert rows[1]["priority"] == "high"


def test_csv_import_rejects_bad_status(tmp_path):
    csv_file = tmp_path / "tasks.csv"
    csv_file.write_text(
        "title,subject,due_date,due_time,priority,estimate_min,status\n"
        "A,S,2026-01-20,23:59,medium,60,maybe\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError):
        import_csv(filename=str(csv_file))
