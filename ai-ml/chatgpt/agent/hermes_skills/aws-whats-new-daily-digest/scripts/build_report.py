#!/usr/bin/env python3
"""Validate batched summaries and render SES JSON plus Feishu XML."""

from __future__ import annotations

import argparse
import html
import json
from pathlib import Path

LABELS = {
    "problem": "解决的问题：",
    "function": "具体功能：",
    "benefit": "客户收益：",
}


def load_summaries(paths: list[Path]) -> list[dict]:
    result: list[dict] = []
    for path in paths:
        payload = json.loads(path.read_text(encoding="utf-8"))
        rows = payload.get("summaries") if isinstance(payload, dict) else payload
        if not isinstance(rows, list):
            raise ValueError(f"{path}: expected a list or summaries array")
        result.extend(rows)
    return result


def validate(items: list[dict], summaries: list[dict]) -> dict[str, dict]:
    expected = [item["guid"] for item in items]
    actual = [row.get("guid") for row in summaries]
    if len(actual) != len(set(actual)):
        raise ValueError("duplicate summary GUID")
    if set(actual) != set(expected):
        missing = sorted(set(expected) - set(actual))
        extra = sorted(set(actual) - set(expected))
        raise ValueError(f"summary GUID mismatch: missing={missing}, extra={extra}")
    by_guid = {row["guid"]: row for row in summaries}
    for guid, row in by_guid.items():
        for field, label in LABELS.items():
            text = row.get(field)
            if not isinstance(text, str) or not text.startswith(label) or not text.endswith("。"):
                raise ValueError(f"{guid}: invalid {field}; must start with {label!r} and end with '。'")
            if text.count("。") != 1:
                raise ValueError(f"{guid}: {field} must contain exactly one Chinese sentence")
    return by_guid


def render(snapshot: dict, summaries: list[dict], report_date: str, sender: str, recipient: str) -> tuple[dict, str]:
    items = snapshot["items"]
    by_guid = validate(items, summaries)
    count = len(items)
    subject = f"AWS 新发布每日摘要｜{report_date}｜{count} 条"

    html_parts = [f"<h1>{html.escape(subject)}</h1>"]
    text_parts = [subject, ""]
    xml_parts = [f"<h2>{html.escape(report_date)}｜{count} 条新发布</h2>"]
    for index, item in enumerate(items, 1):
        row = by_guid[item["guid"]]
        title = html.escape(item["title"])
        link = html.escape(item["link"], quote=True)
        pub_date = html.escape(item["pub_date"])
        sentences = [row["problem"], row["function"], row["benefit"]]

        html_parts.append(f'<h2>{index}. <a href="{link}">{title}</a></h2>')
        html_parts.append(f"<p>发布时间：{pub_date}</p>")
        html_parts.extend(f"<p>{html.escape(sentence)}</p>" for sentence in sentences)

        text_parts.extend([f"{index}. {item['title']}", f"发布时间：{item['pub_date']}", item["link"], *sentences, ""])

        xml_parts.append(f"<h3>{index}. {title}</h3>")
        xml_parts.append(f'<p>发布时间：{pub_date}｜<a href="{link}">查看原文</a></p>')
        xml_parts.extend(f"<p>{html.escape(sentence)}</p>" for sentence in sentences)
        if index != count:
            xml_parts.append("<hr/>")

    ses = {
        "FromEmailAddress": sender,
        "Destination": {"ToAddresses": [recipient]},
        "Content": {
            "Simple": {
                "Subject": {"Data": subject, "Charset": "UTF-8"},
                "Body": {
                    "Html": {"Data": "\n".join(html_parts), "Charset": "UTF-8"},
                    "Text": {"Data": "\n".join(text_parts), "Charset": "UTF-8"},
                },
            }
        },
    }
    return ses, "\n".join(xml_parts) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--snapshot", type=Path, required=True)
    parser.add_argument("--summaries", type=Path, nargs="+", required=True)
    parser.add_argument("--date", required=True)
    parser.add_argument("--sender", required=True)
    parser.add_argument("--recipient", required=True)
    parser.add_argument("--ses-out", type=Path, required=True)
    parser.add_argument("--xml-out", type=Path, required=True)
    args = parser.parse_args()

    snapshot = json.loads(args.snapshot.read_text(encoding="utf-8"))
    summaries = load_summaries(args.summaries)
    ses, xml = render(snapshot, summaries, args.date, args.sender, args.recipient)
    args.ses_out.write_text(json.dumps(ses, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    args.xml_out.write_text(xml, encoding="utf-8")
    print(json.dumps({"item_count": len(snapshot["items"]), "summary_count": len(summaries), "ses_out": str(args.ses_out), "xml_out": str(args.xml_out)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
