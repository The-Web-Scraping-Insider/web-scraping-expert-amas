#!/usr/bin/env python3
"""Write the weekly "website update brief": which scrapeops.io pages could use
new expert quotes, based on threads added since a git ref.

    python3 scripts/website_brief.py                 # new since origin/main
    python3 scripts/website_brief.py --since HEAD~1
    python3 scripts/website_brief.py --all           # treat every thread as new

Output goes to build/website-brief.md (git-ignored: this is an internal
marketing note, not repo content). Nothing is published automatically; a person
decides which quotes go onto which pages.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from collections import defaultdict
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
REPO_URL = "https://github.com/The-Web-Scraping-Insider/web-scraping-expert-amas/blob/main"


def load_qa(text):
    return [json.loads(l) for l in text.splitlines() if l.strip()]


def previous_ids(ref):
    try:
        out = subprocess.run(["git", "show", f"{ref}:data/qa.jsonl"], cwd=ROOT, capture_output=True, text=True, check=True)
        return {q["id"] for q in load_qa(out.stdout)}
    except subprocess.CalledProcessError:
        return set()


def quote(text, n=320):
    t = re.sub(r"\s+", " ", re.sub(r"<(https?://[^>]+)>", r"\1", text)).strip()
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "…"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", default="origin/main")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--per-topic", type=int, default=5)
    a = ap.parse_args()

    qa = load_qa((ROOT / "data" / "qa.jsonl").read_text())
    old = set() if a.all else previous_ids(a.since)
    new = [q for q in qa if q["id"] not in old]
    tax = yaml.safe_load((ROOT / "config" / "taxonomy.yml").read_text())
    topics = {t["slug"]: t for t in tax["topics"]}

    by_topic = defaultdict(list)
    for q in new:
        for t in q["topics"]:
            by_topic[t].append(q)

    out = [f"# Website update brief: {date.today().isoformat()}", "",
           f"{len(new)} new answered questions" + ("" if a.all else f" since `{a.since}`") + ".", "",
           "For each topic: the scrapeops.io pages that could carry an 'expert view' section, then the strongest new "
           "expert answers to quote. Quote briefly, attribute by name, and link to the AMA Insights article.", ""]
    if not new:
        out.append("Nothing new this week.")
    for slug in [t["slug"] for t in tax["topics"]]:
        items = by_topic.get(slug)
        if not items:
            continue
        t = topics[slug]
        # strongest = longest substantive expert answer, then Reddit score
        intro = re.compile(r"introduce yourself|tell us (?:a bit )?about yourself|kick things off|to start us off", re.I)
        items.sort(key=lambda q: (bool(intro.search(q["title"] + q["question"][:300])), -min(len(q["answer"]), 2000), -q["score"]))
        out += [f"## {t['name']} ({len(items)} new)", ""]
        pages = list(t.get("website_pages") or [])
        arts = sorted({q["article"] for q in items[: a.per_topic] if q.get("article")})
        if pages:
            out.append("**Existing pages to enrich:** " + ", ".join(pages))
        else:
            out.append("**Existing pages to enrich:** _none mapped yet; add them to `website_pages` in config/taxonomy.yml_")
        if arts:
            out.append("**AMA articles to link:** " + ", ".join(arts))
        out.append("")
        for q in items[: a.per_topic]:
            out.append(f"- **{q['title']}** ({', '.join(q['experts'])}, AMA #{q['ama']})")
            out.append(f"  > {quote(q['answer'])}")
            out.append(f"  [transcript]({REPO_URL}/{q['transcript']})")
        out.append("")
    dest = ROOT / "build" / "website-brief.md"
    dest.parent.mkdir(exist_ok=True)
    dest.write_text("\n".join(out))
    print(f"Wrote {dest.relative_to(ROOT)} ({len(new)} new threads)")


if __name__ == "__main__":
    main()
