"""בונה את index.html מתוך src/template.html, data/snapshot.json, data/steps.json ו-data/focus.json.

הרצה: python3 scripts/build.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
template = (ROOT / "src" / "template.html").read_text(encoding="utf-8")
data = json.loads((ROOT / "data" / "snapshot.json").read_text(encoding="utf-8"))
steps = json.loads((ROOT / "data" / "steps.json").read_text(encoding="utf-8"))
focus = json.loads((ROOT / "data" / "focus.json").read_text(encoding="utf-8"))
focus.pop("note", None)
HEAD = ('<!doctype html>\n<html lang="he" dir="rtl">\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n')
html = HEAD + template.replace("__DATA__", json.dumps(data, ensure_ascii=False)).replace("__STEPS__", json.dumps(steps, ensure_ascii=False)).replace("__FOCUS__", json.dumps(focus, ensure_ascii=False))
(ROOT / "index.html").write_text(html, encoding="utf-8")
print(f"index.html: {len(data['items'])} פריטים, {len(data['rels'])} קשרים, {len(data['sources'])} מקורות")
