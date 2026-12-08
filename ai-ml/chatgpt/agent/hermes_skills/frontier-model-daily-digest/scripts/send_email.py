#!/usr/bin/env python3
"""Send a persisted model digest to both user-authorized recipients via SES.
Receipts permit retrying only missing recipients. API acceptance is not inbox proof.
"""
import argparse
import datetime as dt
import hashlib
import html
import json
import os
import re
from pathlib import Path
import subprocess
import sys
import fcntl

# Comma-separated SES-verified recipients; every one must get a MessageId before state commits.
RECIPIENTS = [x.strip() for x in os.environ.get('FRONTIER_DIGEST_RECIPIENTS', '').split(',') if x.strip()]
SENDER = os.environ.get('FRONTIER_DIGEST_SENDER', '')  # e.g. 'Model Research Digest <digest@your-verified-domain>'
REGION = os.environ.get('DIGEST_AWS_REGION', 'us-east-1')
STATE = Path(os.environ.get('HERMES_HOME', Path.home() / '.hermes')) / 'state' / 'frontier-model-daily-digest' / 'email'

def atomic(path, obj):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding='utf-8')
    os.replace(tmp, path)

def render_html(body):
    parts = []
    for line in body.splitlines():
        if line.startswith('Link：'):
            url = line[len('Link：'):].strip()
            if re.match(r'^https://[^\s]+$', url):
                safe = html.escape(url, quote=True)
                parts.append('<p>Link：<a href="' + safe + '">官方原文</a></p>')
                continue
        safe = html.escape(line)
        if line.startswith('# '):
            parts.append('<h1>' + html.escape(line[2:]) + '</h1>')
        elif line.startswith('## '):
            parts.append('<h2>' + html.escape(line[3:]) + '</h2>')
        elif line.startswith('Title：'):
            parts.append('<h3>' + safe + '</h3>')
        elif line:
            parts.append('<p>' + safe + '</p>')
    return '<html><body><div style="font-family:Arial,sans-serif;line-height:1.7;max-width:860px">' + ''.join(parts) + '</div></body></html>'

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--report', required=True)
    p.add_argument('--subject', required=True)
    p.add_argument('--dry-run', action='store_true')
    args = p.parse_args()
    if not RECIPIENTS or not SENDER:
        raise ValueError('set FRONTIER_DIGEST_SENDER and FRONTIER_DIGEST_RECIPIENTS')
    body = Path(args.report).read_text(encoding='utf-8').strip()
    if not body or len(body) < 40:
        raise ValueError('Refusing empty/short report')
    if '\n' in args.subject or '\r' in args.subject or not args.subject.strip():
        raise ValueError('Invalid subject')
    digest = hashlib.sha256((args.subject + '\n' + body).encode()).hexdigest()
    payload = {'FromEmailAddress': SENDER, 'Content': {'Simple': {
        'Subject': {'Data': args.subject, 'Charset': 'UTF-8'},
        'Body': {'Text': {'Data': body, 'Charset': 'UTF-8'},
                 'Html': {'Data': render_html(body), 'Charset': 'UTF-8'}}}}}
    if args.dry_run:
        print(json.dumps({'validated': True, 'recipients': RECIPIENTS, 'report': args.report,
                          'characters': len(body), 'report_hash': digest}, ensure_ascii=False))
        return 0
    STATE.mkdir(parents=True, exist_ok=True)
    receipt_path = STATE / (digest + '.json')
    with (STATE / '.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        receipt = json.loads(receipt_path.read_text()) if receipt_path.exists() else {
            'report': str(Path(args.report).resolve()), 'subject': args.subject,
            'report_hash': digest, 'accepted': {}, 'errors': {}}
        for recipient in RECIPIENTS:
            prior = receipt['accepted'].get(recipient)
            if prior and prior.get('MessageId'):
                continue
            payload['Destination'] = {'ToAddresses': [recipient]}
            request_path = STATE / (digest + '-request.json')
            atomic(request_path, payload)
            response = subprocess.run(['aws', 'sesv2', 'send-email', '--region', REGION,
                '--cli-input-json', 'file://' + str(request_path), '--output', 'json'],
                text=True, capture_output=True, timeout=90)
            now = dt.datetime.now(dt.timezone.utc).isoformat()
            try:
                if response.returncode:
                    raise RuntimeError((response.stderr or response.stdout).strip())
                data = json.loads(response.stdout)
                if not data.get('MessageId'):
                    raise RuntimeError('SES response missing MessageId: ' + response.stdout)
                receipt['accepted'][recipient] = {'MessageId': data['MessageId'], 'accepted_at': now}
                receipt['errors'].pop(recipient, None)
            except Exception as exc:
                receipt['errors'][recipient] = {'error': str(exc), 'at': now}
            atomic(receipt_path, receipt)
        complete = all(receipt['accepted'].get(r, {}).get('MessageId') for r in RECIPIENTS)
        print(json.dumps({'success': complete, 'receipt_path': str(receipt_path), **receipt}, ensure_ascii=False, indent=2))
        return 0 if complete else 1

if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception as exc:
        print(json.dumps({'success': False, 'error': str(exc)}, ensure_ascii=False))
        sys.exit(1)
