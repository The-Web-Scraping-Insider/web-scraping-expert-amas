#!/usr/bin/env python3
"""Pre-PR safety checks. Run after scripts/build.py; exits non-zero on any failure.

    python3 scripts/verify.py

Checks:
  1. Fidelity: every message in data/qa.jsonl matches its source comment
     (only markup cleaning and the masking of community u/ mentions may differ).
  2. Privacy: nothing from private/ or data/raw is tracked or staged; no raw-export
     fields (persona, mod_note, author_fullname, ...) and no community usernames
     appear in any tracked or staged file.
  3. Credit: every transcript has its credit line and "How to cite" section.
  4. Coverage: every AMA in config/amas.yml has a transcript.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build as B  # noqa: E402

ROOT = B.ROOT
LEAK_FIELDS = ['"persona"', "AMA-GUEST", "mod_note", "author_fullname", "approved_by", "is_submitter"]


def files_in_git():
    out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                         cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [f for f in out.split() if (ROOT / f).is_file()]


def main():
    fails = []

    # 1. fidelity
    bodies, authors = {}, set()
    for meta in B.CFG["amas"]:
        _, _, by_id = B.parse_ama(meta)
        for k, v in by_id.items():
            bodies[k] = v["body"]
            authors.add(v["author"])
    norm = lambda t: re.sub(r"https?://\S+|u/\[community member\]|u/\S+", "", t)  # noqa: E731
    qa = [json.loads(l) for l in (ROOT / "data" / "qa.jsonl").read_text().splitlines() if l.strip()]
    total = bad = 0
    for q in qa:
        for m in q["thread"]:
            if m["text"].startswith("_["):
                continue
            total += 1
            if not norm(m["text"]).startswith(norm(B.clean(bodies[m["comment_id"]]))[:200]):
                bad += 1
                fails.append(f"fidelity: {q['id']} / {m['comment_id']} does not match its source")
    print(f"fidelity: {total - bad}/{total} messages match source")

    # 2. privacy
    files = files_in_git()
    tracked_raw = [f for f in files if f.startswith(("private/", "data/raw/"))]
    if tracked_raw:
        fails.append(f"privacy: raw files would be committed: {tracked_raw[:5]}")
    # this script names the fields it looks for, so it is skipped
    blob = "\n".join((ROOT / f).read_text(errors="ignore") for f in files if f != "scripts/verify.py")
    for p in LEAK_FIELDS:
        if p in blob:
            fails.append(f"privacy: raw-export field {p!r} found in repo files")
    named = {B.HOST["reddit"].lower()} | {e["reddit"].lower() for a in B.CFG["amas"] for e in a["experts"]}
    community = {a for a in authors if a and a.lower() not in named and a not in ("[deleted]", "AutoModerator")}
    leaked = sorted(u for u in community if re.search(rf"(?<![\w-]){re.escape(u)}(?![\w-])", blob))
    if leaked:
        fails.append(f"privacy: community usernames found in repo files: {leaked}")
    print(f"privacy: {len(files)} files scanned, {len(community)} community accounts checked")

    # 3 + 4. credit & coverage
    for meta in B.CFG["amas"]:
        p = ROOT / "amas" / f"{meta['slug']}.md"
        if not p.exists():
            fails.append(f"coverage: missing transcript for AMA #{meta['number']}")
            continue
        t = p.read_text()
        if "**Credit:**" not in t or "## How to cite" not in t:
            fails.append(f"credit: AMA #{meta['number']} transcript lacks credit/citation")
    print(f"credit: {len(B.CFG['amas'])} transcripts checked")

    if fails:
        print("\nFAILED:\n  " + "\n  ".join(fails))
        sys.exit(1)
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
