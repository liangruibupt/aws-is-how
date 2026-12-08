#!/usr/bin/env python3
"""Create and select a rolling Feishu document for the AWS digest."""

from __future__ import annotations

import argparse
import fcntl
import json
import os
import subprocess
import tempfile
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

DEFAULT_STATE = Path.home() / ".hermes/state/aws-whats-new-daily-digest/lark-document.json"
TITLE_PREFIX = "AWS What's New 每日中文摘要"
ROTATION_DAYS = 15
TIMEZONE = ZoneInfo("Asia/Shanghai")


def local_today() -> date:
    return datetime.now(TIMEZONE).date()


def load_state(path: Path) -> dict | None:
    if not path.exists():
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    required = {"document_id", "url", "created_on", "title"}
    if not required.issubset(data):
        raise RuntimeError(f"invalid rotation state: missing {sorted(required - set(data))}")
    return data


def save_state(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=path.name + ".", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp_name, path)
    finally:
        if os.path.exists(temp_name):
            os.unlink(temp_name)


def create_document(today: date, cli: str) -> dict:
    suffix = today.isoformat()
    title = f"{TITLE_PREFIX}｜{suffix}"
    content = (
        f"<title>{title}</title>"
        "<p>本文件记录 AWS What's New 每日中文摘要；自创建日起连续使用 15 天。</p>"
    )
    command = [
        cli,
        "docs",
        "+create",
        "--as",
        "user",
        "--parent-position",
        "my_library",
        "--content",
        content,
        "--format",
        "json",
    ]
    result = subprocess.run(command, text=True, capture_output=True, timeout=120)
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise RuntimeError(f"Feishu document creation failed: {detail}")
    try:
        payload = json.loads(result.stdout)
        document = payload["data"]["document"]
        document_id = document["document_id"]
        url = document["url"]
    except (json.JSONDecodeError, KeyError, TypeError) as exc:
        raise RuntimeError(f"unexpected lark-cli output: {result.stdout[:1000]}") from exc
    return {
        "version": 1,
        "document_id": document_id,
        "url": url,
        "title": title,
        "created_on": suffix,
        "rotation_days": ROTATION_DAYS,
    }


def ensure_document(state_path: Path, today: date, cli: str) -> dict:
    lock_path = state_path.with_suffix(state_path.suffix + ".lock")
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("a+", encoding="utf-8") as lock:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        state = load_state(state_path)
        if state is not None:
            created_on = date.fromisoformat(state["created_on"])
            age_days = (today - created_on).days
            if 0 <= age_days < ROTATION_DAYS:
                return {**state, "created": False, "age_days": age_days}
        state = create_document(today, cli)
        save_state(state_path, state)
        return {**state, "created": True, "age_days": 0}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["ensure", "status"])
    parser.add_argument("--state", type=Path, default=DEFAULT_STATE)
    parser.add_argument("--today", type=date.fromisoformat)
    parser.add_argument("--lark-cli", default="lark-cli")
    args = parser.parse_args()

    if args.command == "status":
        state = load_state(args.state)
        print(json.dumps({"exists": state is not None, "state": state}, ensure_ascii=False))
        return 0

    state = ensure_document(args.state, args.today or local_today(), args.lark_cli)
    print(json.dumps(state, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
