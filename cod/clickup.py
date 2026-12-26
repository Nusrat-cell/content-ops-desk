"""Write the plan as a CSV that ClickUp's importer can read: one row per task, the problems in the description."""
import csv

from . import pim


def export(tasks, records, path):
    by_sku = {r["sku"]: r for r in records}
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Task Name", "Task Description", "Due Date", "Start Date", "Priority", "Tags", "Assignee"])
        for t in tasks:
            if t["status"] == "done":
                continue
            problems = pim.check(by_sku[t["sku"]], t["platform"])
            name = f"{t['sku']} {t['platform']} {t['type'].replace('_', ' ')}"
            desc = "Brief: " + t["brief"] + ("\nBefore sending: " + "; ".join(problems) if problems else "\nNo open content problems.")
            priority = "High" if problems and t["type"] == "new_listing" else "Normal"
            w.writerow([name, desc, t["due"].isoformat(), t["start_by"].isoformat(), priority, t["platform"], t["owner"]])
