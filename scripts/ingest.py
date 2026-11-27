#!/usr/bin/env python3
"""Bring AMA JSON exports into private/raw/ (git-ignored) and keep manifest.json up to date.

Raw exports are stripped to the few fields the build needs (post title/body, comment
author/body/score/time/parent) before they are written, and they are never committed.

Two modes:

  1. Check which AMAs are new or changed, given the output of the
     scrapeops-marketing MCP tool `list_amas` saved to a file:

         python3 scripts/ingest.py --check listing.json

     Prints the file names to fetch with `get_ama` (one per line) and exits 0.

  2. Ingest `get_ama` results (saved tool-output files, or plain JSON files):

         python3 scripts/ingest.py --listing listing.json path/to/get_ama-output-1.txt ...

     Accepts any of the shapes the MCP client may save:
       {"name": ..., "url": ..., "content": [...]}            (tool result)
       [{"type": "text", "text": "{...}"}]                     (wrapped tool result)
       [ {Listing post}, {Listing comments} ]                  (raw Reddit export)
     Raw Reddit exports need --name to say which AMA file they are.

The manifest records sha256, size and the source's last_modified for each file, so
the weekly job only fetches what changed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "private" / "raw"   # git-ignored: raw exports never get committed

# Only these fields are kept. Everything else Reddit/our tooling exports
# (account tags, moderation fields, flair, etc.) is dropped at ingest.
POST_FIELDS = ("id", "title", "selftext", "author", "created_utc", "permalink", "url", "num_comments", "score")
COMMENT_FIELDS = ("id", "author", "body", "score", "created_utc", "parent_id", "depth")
MANIFEST = ROOT / "manifest.json"


def load_manifest():
    return json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {"files": {}}


def save_manifest(m):
    m["files"] = dict(sorted(m["files"].items()))
    MANIFEST.write_text(json.dumps(m, indent=2, ensure_ascii=False) + "\n")


def load_listing(path):
    d = json.loads(Path(path).read_text())
    if isinstance(d, list) and d and isinstance(d[0], dict) and d[0].get("type") == "text":
        d = json.loads(d[0]["text"])
    return {f["name"]: f for f in d["files"]}


def unwrap(path, name=None):
    d = json.loads(Path(path).read_text())
    if isinstance(d, list) and d and isinstance(d[0], dict) and d[0].get("type") == "text":
        d = json.loads(d[0]["text"])
    if isinstance(d, dict) and "content" in d:
        return d["name"], d["content"]
    if isinstance(d, dict) and "post" in d and "comments" in d:  # already minimised
        if not name:
            sys.exit(f"{path}: pass --name <file name>")
        return name, d
    if isinstance(d, list) and d and d[0].get("kind") == "Listing":
        if not name:
            sys.exit(f"{path}: raw Reddit export, pass --name <file name>")
        return name, d
    sys.exit(f"{path}: unrecognised format")


def minimise(content):
    """Strip a Reddit thread export down to the fields the build uses."""
    def comments(children):
        out = []
        for ch in children:
            if ch.get("kind") != "t1":
                continue
            d = ch["data"]
            c = {k: d.get(k) for k in COMMENT_FIELDS}
            rep = d.get("replies")
            c["replies"] = comments(rep["data"]["children"]) if isinstance(rep, dict) else []
            out.append(c)
        return out
    post = content[0]["data"]["children"][0]["data"]
    return {"post": {k: post.get(k) for k in POST_FIELDS}, "comments": comments(content[1]["data"]["children"])}


def canonical(content) -> str:
    return json.dumps(content, ensure_ascii=False, indent=1) + "\n"


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", metavar="LISTING", help="print AMA files that are new or changed")
    ap.add_argument("--listing", help="list_amas output, to record last_modified in the manifest")
    ap.add_argument("--name", help="file name, for a raw Reddit export")
    ap.add_argument("files", nargs="*")
    a = ap.parse_args()
    man = load_manifest()

    if a.check:
        listing = load_listing(a.check)
        # fetch anything new, changed, or missing from this machine's private/raw/
        todo = [n for n, f in sorted(listing.items())
                if n not in man["files"] or man["files"][n].get("source_last_modified") != f.get("last_modified")
                or not (RAW / n).exists()]
        print("\n".join(todo))
        return

    listing = load_listing(a.listing) if a.listing else {}
    registered = {x["file"] for x in yaml.safe_load((ROOT / "config" / "amas.yml").read_text())["amas"]}
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    RAW.mkdir(parents=True, exist_ok=True)
    for f in a.files:
        name, content = unwrap(f, a.name)
        if not (isinstance(content, dict) and "post" in content):
            content = minimise(content)
        text = canonical(content)
        digest = sha(text)
        prev = man["files"].get(name, {})
        status = "unchanged" if prev.get("sha256") == digest else ("updated" if prev else "new")
        (RAW / name).write_text(text)
        man["files"][name] = {
            "sha256": digest,
            "bytes": len(text.encode()),
            "source_last_modified": listing.get(name, {}).get("last_modified", prev.get("source_last_modified")),
            "ingested_at": now if status != "unchanged" else prev.get("ingested_at", now),
        }
        print(f"{status:9} {name}")
        if name not in registered:
            print(f"  !! {name} is not in config/amas.yml: add an entry (number, slug, title, experts, article)")
    save_manifest(man)


if __name__ == "__main__":
    main()
