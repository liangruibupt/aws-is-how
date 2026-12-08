#!/usr/bin/env python3
"""Fetch unseen AWS What's New RSS items and commit state after delivery."""
import argparse
import datetime as dt
import hashlib
import html
import json
import os
import re
import time
import urllib.request
import uuid
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser
from pathlib import Path

FEED_URL = "https://aws.amazon.com/about-aws/whats-new/recent/feed/"
HERMES_HOME = Path(os.environ.get("HERMES_HOME", Path.home() / ".hermes"))
STATE_DIR = HERMES_HOME / "state" / "aws-whats-new-daily-digest"
STATE_FILE = STATE_DIR / "state.json"
PENDING_DIR = STATE_DIR / "pending"

class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
    def handle_data(self, data):
        self.parts.append(data)

def plain_text(value):
    parser = TextExtractor()
    parser.feed(value or "")
    return re.sub(r"\s+", " ", html.unescape(" ".join(parser.parts))).strip()

def atomic_json(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, path)

def load_state():
    if not STATE_FILE.exists():
        return {"seen_guids": [], "last_committed_at": None}
    return json.loads(STATE_FILE.read_text(encoding="utf-8"))

def fetch_feed():
    req = urllib.request.Request(FEED_URL, headers={"User-Agent": "Hermes-AWS-Whats-New-Digest/1.0"})
    with urllib.request.urlopen(req, timeout=30) as response:
        root = ET.fromstring(response.read())
    items = []
    for node in root.findall(".//item"):
        link = (node.findtext("link") or "").strip()
        guid = (node.findtext("guid") or link).strip()
        if not guid:
            guid = hashlib.sha256(((node.findtext("title") or "") + (node.findtext("pubDate") or "")).encode()).hexdigest()
        items.append({
            "guid": guid,
            "title": plain_text(node.findtext("title")),
            "description": plain_text(node.findtext("description")),
            "link": link,
            "pub_date": (node.findtext("pubDate") or "").strip(),
            "categories": [plain_text(x.text) for x in node.findall("category") if x.text],
        })
    return items

def fetch_command(args):
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    PENDING_DIR.mkdir(parents=True, exist_ok=True)
    now = time.time()
    for p in PENDING_DIR.glob("*.json"):
        try:
            if now - p.stat().st_mtime > 7 * 86400:
                p.unlink()
        except OSError:
            pass
    items = fetch_feed()
    state = load_state()
    seen = list(dict.fromkeys(state.get("seen_guids", [])))
    seen_set = set(seen)
    bootstrap = not STATE_FILE.exists()
    range_mode = bool(args.from_date or args.to_date)
    from_date = dt.date.fromisoformat(args.from_date) if args.from_date else dt.date.min
    to_date = dt.date.fromisoformat(args.to_date) if args.to_date else dt.date.max
    if from_date > to_date:
        raise SystemExit("from-date must not be after to-date")
    candidates = []
    for item in items:
        if range_mode:
            try:
                published = parsedate_to_datetime(item["pub_date"]).date()
            except (TypeError, ValueError):
                continue
            if not (from_date <= published <= to_date):
                continue
        candidates.append(item)
    unseen = [x for x in candidates if x["guid"] not in seen_set]
    limit = args.max_items if range_mode or not bootstrap else args.bootstrap_count
    selected = unseen[:limit]
    if bootstrap:
        commit_seen = list(dict.fromkeys(seen + [x["guid"] for x in items]))
    else:
        commit_seen = list(dict.fromkeys(seen + [x["guid"] for x in selected]))
    token = uuid.uuid4().hex
    atomic_json(PENDING_DIR / f"{token}.json", {
        "token": token,
        "created_at": int(now),
        "commit_seen_guids": commit_seen[-2000:],
        "selected_guids": [x["guid"] for x in selected],
        # Persist the exact source records used for this transaction so
        # deterministic renderers never have to refetch a changing feed.
        "items": selected,
    })
    print(json.dumps({
        "source": FEED_URL,
        "bootstrap": bootstrap,
        "requested_range": {
            "from_date": args.from_date,
            "to_date": args.to_date,
            "timezone": "GMT (RSS pubDate)",
        } if range_mode else None,
        "item_count": len(selected),
        "items": selected,
        "commit_token": token,
    }, ensure_ascii=False))

def commit_command(args):
    if not re.fullmatch(r"[0-9a-f]{32}", args.token):
        raise SystemExit("invalid token")
    pending = PENDING_DIR / f"{args.token}.json"
    if not pending.exists():
        raise SystemExit("pending token not found")
    data = json.loads(pending.read_text(encoding="utf-8"))
    atomic_json(STATE_FILE, {
        "seen_guids": data["commit_seen_guids"],
        "last_committed_at": int(time.time()),
        "last_selected_guids": data["selected_guids"],
    })
    pending.unlink()
    print(json.dumps({"committed": True, "token": args.token, "seen_count": len(data["commit_seen_guids"])}))

def status_command(_args):
    state = load_state()
    print(json.dumps({"state_file": str(STATE_FILE), "exists": STATE_FILE.exists(), **state}, ensure_ascii=False))

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    fetch = sub.add_parser("fetch")
    fetch.add_argument("--max-items", type=int, default=50)
    fetch.add_argument("--bootstrap-count", type=int, default=3)
    fetch.add_argument("--from-date", help="Inclusive RSS pubDate date in YYYY-MM-DD (GMT)")
    fetch.add_argument("--to-date", help="Inclusive RSS pubDate date in YYYY-MM-DD (GMT)")
    fetch.set_defaults(func=fetch_command)
    commit = sub.add_parser("commit")
    commit.add_argument("--token", required=True)
    commit.set_defaults(func=commit_command)
    status = sub.add_parser("status")
    status.set_defaults(func=status_command)
    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
