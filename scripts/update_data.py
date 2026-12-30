
#!/usr/bin/env python3
"""Download Ranked By Task's public data and export CSV and JSON.

Python 3.9 or newer. No third-party packages required.
All sources are downloaded and checked before any existing files are replaced.
"""
import csv
import hashlib
import io
import json
import os
import sys
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
BASE = "https://rankedbytask.com"
SOURCES = {
    "rankings": BASE + "/rankings.json",
    "prices": BASE + "/api/v1/prices",
    "price-events": BASE + "/price-changes.json",
    "facts": BASE + "/facts.json",
    "catalog": BASE + "/open-data.json",
}

def fetch(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": "RankedByTask-data-export/1.0",
        "Accept": "application/json",
    })
    with urllib.request.urlopen(req, timeout=45) as response:
        return json.loads(response.read().decode("utf-8"))

def require(condition, message):
    if not condition:
        raise ValueError(message)

def rows_for(raw):
    rankings = []
    for task in raw["rankings"]["tasks"]:
        for tool in task["tools"]:
            rankings.append({
                "task_slug": task["slug"],
                "task_name": task["name"],
                "rank": tool["rank"],
                "tool_name": tool["name"],
                "tool_slug": tool["toolUrl"].rstrip("/").rsplit("/", 1)[-1],
                "tool_url": tool["toolUrl"],
                "task_url": tool["taskUrl"],
            })
    prices = [{
        "tool_name": p["name"],
        "tool_slug": p["slug"],
        "plan": p.get("plan"),
        "monthly_usd": p.get("monthlyUsd"),
        "annual_monthly_usd": p.get("annualMonthlyUsd"),
        "per": p.get("per"),
        "checked": p.get("checked"),
        "pricing_url": p.get("pricingUrl"),
        "note": p.get("note"),
        "page_url": p.get("pageUrl"),
        "ranking_url": p.get("rankingUrl"),
    } for p in raw["prices"]["tools"]]
    events = raw["price-events"]["events"]
    facts = raw["facts"]["facts"]
    catalog = [{
        "id": e.get("id"),
        "title": e.get("title"),
        "category": e.get("category"),
        "url": e.get("url"),
        "description": e.get("description"),
        "page": e.get("page"),
    } for e in raw["catalog"]["endpoints"]]
    return {
        "rankings": rankings,
        "prices": prices,
        "price-events": events,
        "facts": facts,
        "catalog": catalog,
    }

def csv_value(v):
    if v is None:
        return ""
    if isinstance(v, (dict, list)):
        return json.dumps(v, ensure_ascii=False)
    if isinstance(v, str) and v[:1] in ("=", "+", "-", "@"):
        # Prevent spreadsheet formula execution when opening downloaded CSV.
        return "'" + v
    return v

def encode_json(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

def main():
    try:
        raw = {name: fetch(url) for name, url in SOURCES.items()}
        tables = rows_for(raw)
        require(tables["rankings"], "The rankings source returned no rows.")
        require(tables["prices"], "The prices source returned no rows.")
        for name, rows in tables.items():
            require(isinstance(rows, list) and rows, f"{name} returned no rows.")
    except Exception as exc:
        print(f"Update failed; existing data was not changed: {exc}", file=sys.stderr)
        return 1

    try:
        now = datetime.now(ZoneInfo("America/Swift_Current"))
    except Exception:
        now = datetime.now().astimezone()

    files = {}
    metadata = {
        "retrieved_at": now.isoformat(timespec="seconds"),
        "retrieved_date": now.date().isoformat(),
        "timezone": "America/Swift_Current",
        "attribution": "Ranked By Task, https://rankedbytask.com",
        "license": "CC BY 4.0",
        "sources": {},
        "datasets": {},
    }
    for name, obj in raw.items():
        content = encode_json(obj)
        files[DATA / "raw" / f"{name}.json"] = content
        metadata["sources"][name] = {
            "url": SOURCES[name],
            "source_updated": obj.get("updated") if isinstance(obj, dict) else None,
            "saved_json_sha256": hashlib.sha256(content).hexdigest(),
        }
    for name, rows in tables.items():
        fields = []
        for row in rows:
            for key in row:
                if key not in fields:
                    fields.append(key)
        buf = io.StringIO(newline="")
        writer = csv.DictWriter(buf, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: csv_value(row.get(k)) for k in fields})
        files[DATA / f"{name}.json"] = encode_json(rows)
        files[DATA / f"{name}.csv"] = buf.getvalue().encode("utf-8")
        metadata["datasets"][name] = {"rows": len(rows), "fields": fields}

    files[DATA / "metadata.json"] = encode_json(metadata)
    counts = {k: len(v) for k, v in tables.items()}
    dates = sorted(p["checked"] for p in tables["prices"] if p["checked"])
    files[DATA / "UPDATE.md"] = (
        "# Data update note\n\n"
        f"- **Retrieved:** {metadata['retrieved_at']} (Saskatchewan time, America/Swift_Current)\n"
        f"- **Rankings source date:** {raw['rankings'].get('updated') or 'Not provided'}\n"
        f"- **Price check dates:** {dates[0]} to {dates[-1]}\n" if dates else
        f"# Data update note\n\n- **Retrieved:** {metadata['retrieved_at']}\n"
    ).encode() 
    extra = (
        f"- **Price-events source date:** {raw['price-events'].get('updated') or 'Not provided'}\n"
        f"- **Facts source date:** {raw['facts'].get('updated') or 'Not provided'}\n"
        f"- **Open-data catalog source date:** {raw['catalog'].get('updated') or 'Not provided'}\n\n"
        "This repository is a snapshot. Retrieving the data again does not mean that every price was checked again on that day.\n\n"
        "| Dataset | Rows |\n| --- | ---: |\n"
        + "".join(f"| [{k}]({k}.csv) | {v} |\n" for k, v in counts.items())
        + "\nThe Ranked By Task team\n"
    )
    files[DATA / "UPDATE.md"] += extra.encode("utf-8")

    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
    # Prepare all temporary files first, then replace the destination files.
    temp = []
    for path, content in files.items():
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_bytes(content)
        temp.append((tmp, path))
    for tmp, path in temp:
        os.replace(tmp, path)
    print("Updated:", ", ".join(f"{k}={v}" for k, v in counts.items()))
    return 0

if __name__ == "__main__":
    sys.exit(main())
