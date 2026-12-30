#!/usr/bin/env python3
"""Join one task's rankings to recorded prices."""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load(name):
    with open(ROOT / "data" / (name + ".json"), encoding="utf-8") as f:
        return json.load(f)

def money(value):
    return "unknown" if value is None else "$" + format(value, "g")

def main():
    rankings = load("rankings")
    prices = {p["tool_slug"]: p for p in load("prices")}
    tasks = sorted({r["task_slug"] for r in rankings})
    if len(sys.argv) != 2 or sys.argv[1] not in tasks:
        print("Usage: python3 examples/join_rankings_prices.py TASK")
        print("Tasks:", ", ".join(tasks))
        return 0 if len(sys.argv) == 1 else 1

    task = sys.argv[1]
    output = []
    for row in sorted((r for r in rankings if r["task_slug"] == task), key=lambda r: r["rank"]):
        p = prices.get(row["tool_slug"], {})
        item = {
            "rank": row["rank"],
            "tool": row["tool_name"],
            "plan": p.get("plan") or "",
            "monthly_usd": p.get("monthly_usd"),
            "annual_monthly_usd": p.get("annual_monthly_usd"),
            "per": p.get("per") or "",
            "checked": p.get("checked") or "",
        }
        output.append(item)
        print("#%s %s: monthly %s; monthly equivalent billed yearly %s" % (
            item["rank"], item["tool"], money(item["monthly_usd"]), money(item["annual_monthly_usd"])))

    path = Path.cwd() / (task + "-prices.csv")
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(output[0]))
        writer.writeheader()
        writer.writerows(output)
    print("Saved", path)
    return 0

if __name__ == "__main__":
    sys.exit(main())
