"""When must work start, and is the team overloaded in any week?"""
import csv
from collections import Counter
from datetime import date, timedelta

from . import rules


def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["due"] = date.fromisoformat(r["due"])
        r["start_by"] = r["due"] - timedelta(days=rules.LEAD_DAYS[r["type"]])
    return rows


def week(d):
    iso = d.isocalendar()
    return f"{iso[0]}-W{iso[1]:02d}"


def late_starts(tasks, today):
    """Work that should already have begun and has not."""
    return [t for t in tasks if t["status"] == "todo" and t["start_by"] < today]


def load_by_week(tasks):
    """Tasks counted in the week they must start, because that is when capacity is needed."""
    c = Counter(week(t["start_by"]) for t in tasks if t["status"] != "done")
    return dict(sorted(c.items()))


def overloaded(tasks, people):
    cap = people * rules.TASKS_PER_PERSON_PER_WEEK
    return {w: n for w, n in load_by_week(tasks).items() if n > cap * rules.CAPACITY_WARNING}
