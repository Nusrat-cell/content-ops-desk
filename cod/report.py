"""python -m cod.report data 2026-12-26"""
import sys
from datetime import date

from . import clickup, pim, plan


def build(folder, today, people=2):
    records = pim.load(f"{folder}/products.csv")
    by_sku = {r["sku"]: r for r in records}
    tasks = plan.load(f"{folder}/tasks.csv")
    out = [f"Content operations, {today.isoformat()}", "", "SHOULD HAVE STARTED"]
    for t in plan.late_starts(tasks, today):
        out.append(f"  {t['sku']} {t['platform']} {t['type']}: start by {t['start_by']}, due {t['due']}, owner {t['owner']}")
    out += ["", "CONTENT PROBLEMS BEFORE SENDING"]
    for t in tasks:
        if t["status"] == "done":
            continue
        for p in pim.check(by_sku[t["sku"]], t["platform"]):
            out.append(f"  {t['sku']} on {t['platform']}: {p}")
    out += ["", f"WEEKS ABOVE CAPACITY ({people} people)"]
    over = plan.overloaded(tasks, people)
    for w, n in over.items():
        out.append(f"  {w}: {n} tasks must start, capacity {people * 6}")
    if not over:
        out.append("  none")
    path = f"{folder}/clickup_import.csv"
    clickup.export(tasks, records, path)
    out += ["", f"Wrote {path}"]
    return "\n".join(out)


def main(argv=None):
    argv = argv or sys.argv[1:]
    if len(argv) != 2:
        print("usage: python -m cod.report <data folder> <YYYY-MM-DD>")
        return 2
    print(build(argv[0], date.fromisoformat(argv[1])))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
