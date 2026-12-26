"""Check one product record against one platform. The point is to find errors before the listing is sent, not after it is rejected."""
import csv

from . import rules


def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["bullets"] = [b for b in r["bullets"].split("|") if b.strip()]
        r["images"] = int(r["images"])
        r["languages_done"] = {x for x in r["languages_done"].split(";") if x}
    return rows


def check(record, platform):
    spec = rules.PLATFORMS[platform]
    problems = []
    if not record["title"].strip():
        problems.append("title missing")
    elif len(record["title"]) > spec["title_max"]:
        problems.append(f"title is {len(record['title'])} characters, limit {spec['title_max']}")
    if len(record["bullets"]) < spec["bullets"]:
        problems.append(f"{len(record['bullets'])} of {spec['bullets']} bullet points")
    if record["images"] < spec["images_min"]:
        problems.append(f"{record['images']} of {spec['images_min']} images")
    missing = [l for l in spec["languages"] if l not in record["languages_done"]]
    if missing:
        problems.append("not translated: " + ", ".join(missing))
    if not record["material"].strip():
        problems.append("material missing (needed for the care label and the product page)")
    return problems
