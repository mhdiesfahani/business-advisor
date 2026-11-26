#!/usr/bin/env python3
"""Check the citations in an advisor answer or a skill folder.

Usage: python3 method/check_citations.py <file-or-folder> [...]
Reports source ids in [grade | ids | ...] tags that are missing from research/sources.jsonl, and finding ids
(e.g. pricing-F04, bmo-F21, persuasion-science-M01) that don't exist in research/notes/*.md.
"""
import json, re, sys
from pathlib import Path

HOME = Path(__file__).resolve().parent.parent / "business-advisor"
sources = {json.loads(l)["id"] for l in (HOME / "research/sources.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()}
findings = set()
for f in (HOME / "research/notes").glob("*.md"):
    findings |= set(re.findall(r"^###\s+([a-z-]+-[FM]\d+)", f.read_text(encoding="utf-8"), flags=re.M))
domains = {fid.rsplit("-", 1)[0] for fid in findings}

TAG = re.compile(r"\[\s*([ABCDXJ](?:/[ABCDXJ])?)[^|\]]*\|\s*([^|\]]+)")
FID = re.compile(r"\b((?:" + "|".join(sorted(domains, key=len, reverse=True)) + r")-[FM]\d+)\b")

files = []
for a in sys.argv[1:]:
    p = Path(a)
    files += sorted(p.rglob("*.md")) if p.is_dir() else [p]

bad = 0
for f in files:
    text = f.read_text(encoding="utf-8")
    for m in TAG.finditer(text):
        for sid in re.split(r"[,;]\s*", m.group(2)):
            sid = sid.strip()
            if re.fullmatch(r"[a-z][a-zA-Z0-9_-]*\d{4}[a-zA-Z0-9_-]*", sid) and sid not in sources:
                print(f"{f}: source id not in sources.jsonl: {sid}"); bad += 1
    for fid in sorted(set(FID.findall(text))):
        if fid not in findings:
            print(f"{f}: finding id not in notes: {fid}"); bad += 1
print(f"checked {len(files)} file(s): {bad} problem(s)")
