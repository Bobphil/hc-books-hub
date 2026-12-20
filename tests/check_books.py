"""Checks data/books.json without contacting any live site.

Run: python tests/check_books.py
"""
import json, re, sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
data = json.loads((root / "data" / "books.json").read_text(encoding="utf-8"))
errors = []
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
STATES = {"installed", "ready", "held", "planned"}
VIS = {"public", "private"}

ids = set()
for b in data["books"]:
    where = b.get("id", "?")
    for key in ("id", "title", "host", "base_url", "visibility", "status", "parts"):
        if key not in b:
            errors.append(f"{where}: missing '{key}'")
    if b["id"] in ids:
        errors.append(f"{where}: duplicate book id")
    ids.add(b["id"])
    if not (b["base_url"].startswith("https://") and b["base_url"].endswith("/")):
        errors.append(f"{where}: base_url must be https and end with '/'")
    if b["visibility"] not in VIS:
        errors.append(f"{where}: visibility must be one of {sorted(VIS)}")
    for u in [b.get("companion_app")] + b.get("alt_urls", []):
        if u and not u.startswith("https://"):
            errors.append(f"{where}: link must be https: {u}")
    slugs = set()
    for key in ("front_matter", "back_matter"):
        for c in b.get(key, []):
            if not SLUG.match(c["slug"]):
                errors.append(f"{where}: bad {key} slug '{c['slug']}'")
            if (key, c["slug"]) in slugs:
                errors.append(f"{where}: duplicate {key} slug '{c['slug']}'")
            slugs.add((key, c["slug"]))
            if c["state"] not in STATES:
                errors.append(f"{where}: {c['slug']} has unknown state '{c['state']}'")
    for p in b["parts"]:
        for s in [p["slug"]] + [c["slug"] for c in p["chapters"]]:
            if not SLUG.match(s):
                errors.append(f"{where}: bad slug '{s}'")
            if s in slugs:
                errors.append(f"{where}: duplicate slug '{s}'")
            slugs.add(s)
        for c in p["chapters"]:
            if c["state"] not in STATES:
                errors.append(f"{where}: {c['slug']} has unknown state '{c['state']}'")

html = (root / "index.html").read_text(encoding="utf-8")
if 'fetch("data/books.json"' not in html:
    errors.append("index.html no longer loads data/books.json")

if errors:
    print("FAIL"); print("\n".join(errors)); sys.exit(1)
print(f"PASS: {len(data['books'])} books, "
      f"{sum(len(p['chapters']) for b in data['books'] for p in b['parts'])} chapters checked")
