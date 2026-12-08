#!/usr/bin/env python3
"""Archive emailed frontier-model digests into one Feishu doc per month.

Deterministic and idempotent: syncs every emailed daily report (both SES
receipts present) that is not yet archived, so a failed day is backfilled on the
next run. Each day is appended with a unique marker and verified by re-fetching
the document before the sync state is advanced.
"""
import argparse
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import datetime as dt
from pathlib import Path

ROOT = Path(os.environ.get('HERMES_HOME', Path.home() / '.hermes')) / 'state' / 'frontier-model-daily-digest'
REPORTS = ROOT / 'reports'
STATE = ROOT / 'feishu-sync.json'
VENDORS = ['OpenAI', 'Anthropic', 'Google', 'DeepSeek', 'Kimi/Moonshot', 'Z.ai', 'Alibaba Qwen', 'ByteDance Seed']
FOLDER_NAME = os.environ.get('FRONTIER_DIGEST_FEISHU_FOLDER', '模型厂商 Research & Practice 日报')
ENV = dict(os.environ, LARKSUITE_CLI_NO_UPDATE_NOTIFIER='1', LARKSUITE_CLI_NO_SKILLS_NOTIFIER='1')


def atomic(path, obj):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding='utf-8')
    os.replace(tmp, path)


def lark(args, workdir):
    r = subprocess.run(['lark-cli', *args], cwd=workdir, env=ENV, text=True, capture_output=True, timeout=180)
    out = r.stdout.strip()
    try:
        data = json.loads(out[out.index('{'):]) if '{' in out else {}
    except Exception:
        data = {}
    if r.returncode or not data.get('ok', False):
        raise RuntimeError('lark-cli %s failed (%s): %s %s' % (' '.join(args[:2]), r.returncode, out[:600], r.stderr.strip()[:600]))
    return data


def esc(s):
    return html.escape(str(s), quote=True)


def emailed(report):
    body = report.read_text(encoding='utf-8').strip()
    subject = body.splitlines()[0][2:]
    digest = hashlib.sha256((subject + '\n' + body).encode()).hexdigest()
    rc = ROOT / 'email' / (digest + '.json')
    if not rc.exists():
        return None
    acc = json.loads(rc.read_text()).get('accepted', {})
    return digest if acc and all(v.get('MessageId') for v in acc.values()) else None


def flatten_coverage(cov):
    out = []
    for c in cov if isinstance(cov, list) else [cov]:
        if isinstance(c, list):
            out += [x for x in c if isinstance(x, dict) and x.get('vendor')]
        elif isinstance(c, dict):
            out += [x for x in c.get('vendors', []) if isinstance(x, dict)] if 'vendors' in c else ([c] if c.get('vendor') else [])
    seen = {}
    for x in out:
        seen[x['vendor']] = x.get('status')
    return seen


def render_day(date, run, data, window):
    rows = data['items']
    marker = '日报ID：%s' % date
    parts = ['<h1>%s｜%d 条</h1>' % (esc(date), len(rows))]
    parts.append('<p><b>扫描窗口：</b>%s</p>' % esc(window or '未记录'))
    if not rows:
        parts.append('<p>今日无符合条件的一方 Research/Practice 新文章。</p>')
    for vendor in VENDORS:
        sel = sorted([x for x in rows if x['vendor'] == vendor], key=lambda x: (x['date'], x['title']))
        if not sel:
            continue
        parts.append('<h2>%s</h2>' % esc(vendor))
        for i in sel:
            parts.append('<p><b>[%s] %s</b></p>' % (esc(i['category']), esc(i.get('title_zh') or i['title'])))
            parts.append('<p><span text-color="gray">原始标题：%s｜发布日期：%s</span></p>' % (esc(i['title']), esc(i['date'])))
            parts.append('<p>%s</p>' % esc(i.get('summary', '')))
            parts.append('<p><a href="%s">%s</a></p>' % (esc(i['url']), esc(i['url'])))
    cov = flatten_coverage(data.get('coverage', []))
    bad = [v for v in VENDORS if cov.get(v) != 'complete']
    line = '8 家均已完整检查' if not bad else '未完整覆盖：' + '、'.join(bad)
    parts.append('<p><span text-color="gray">覆盖：%s｜%s｜运行目录 %s</span></p>' % (esc(line), esc(marker), esc(run)))
    parts.append('<hr/>')
    return marker, '\n'.join(parts), [x['url'] for x in rows]


def fetch_md(doc, workdir):
    d = lark(['docs', '+fetch', '--as', 'user', '--doc', doc, '--doc-format', 'markdown'], workdir)
    data = d.get('data', {})
    text = (data.get('document') or {}).get('content') or data.get('content') or json.dumps(data, ensure_ascii=False)
    return html.unescape(text.replace('\\', ''))


def ensure_month(state, month, workdir, dry):
    m = state['months'].get(month)
    if m:
        return m
    if dry:
        return {'doc_id': 'DRY', 'url': 'DRY'}
    if not state.get('folder_token'):
        f = lark(['drive', '+create-folder', '--as', 'user', '--name', FOLDER_NAME], workdir)
        tok = f.get('data', {}).get('token') or f.get('data', {}).get('folder_token') or (f.get('data', {}).get('folder') or {}).get('token')
        if not tok:
            raise RuntimeError('folder token missing: ' + json.dumps(f, ensure_ascii=False)[:400])
        state['folder_token'] = tok
        state['folder_url'] = f.get('data', {}).get('url')
        atomic(STATE, state)
    y, mo = month.split('-')
    xml = ('<title>模型厂商 Research &amp; Practice 每日中文摘要｜%s 年 %d 月</title>\n'
           '<p>覆盖 OpenAI、Anthropic、Google、DeepSeek、Kimi/Moonshot、Z.ai、Alibaba Qwen、ByteDance Seed 八家的一方原文。'
           '每日北京时间 09:00 扫描后自动追加，按日期顺序排列；每条注明 Research/Practice 分类、原始标题、原文发布日期与官方链接，'
           '厂商或客户自报的结果在摘要中标明。与邮件日报内容一致。</p>\n<hr/>' % (y, int(mo)))
    (workdir / 'month.xml').write_text(xml, encoding='utf-8')
    d = lark(['docs', '+create', '--as', 'user', '--parent-token', state['folder_token'], '--content', '@month.xml'], workdir)
    doc = d['data']['document']
    m = {'doc_id': doc['document_id'], 'url': doc.get('url'), 'created_at': dt.datetime.now(dt.timezone.utc).isoformat()}
    state['months'][month] = m
    atomic(STATE, state)
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--since', default='2026-11-17', help='earliest report date to archive')
    args = ap.parse_args()
    state = json.loads(STATE.read_text()) if STATE.exists() else {'months': {}, 'synced': {}}
    todo = []
    for d in sorted(REPORTS.glob('*-cron')):
        date = d.name[:10]
        rep, val = d / 'report.md', d / 'report.validated.json'
        if date < args.since or date in state['synced'] or not rep.exists() or not val.exists():
            continue
        digest = emailed(rep)
        if not digest:
            continue
        todo.append((date, d, digest))
    results = []
    with tempfile.TemporaryDirectory(dir=str(ROOT)) as tmp:
        workdir = Path(tmp)
        for date, d, digest in todo:
            data = json.loads((d / 'report.validated.json').read_text())
            wf = d / 'window.txt'
            window = wf.read_text().strip() if wf.exists() else ''
            marker, xml, urls = render_day(date, d.name, data, window)
            month = date[:7]
            m = ensure_month(state, month, workdir, args.dry_run)
            if args.dry_run:
                results.append({'date': date, 'month': month, 'items': len(urls), 'xml_chars': len(xml)})
                continue
            existing = fetch_md(m['doc_id'], workdir)
            if marker not in existing:
                (workdir / 'day.xml').write_text(xml, encoding='utf-8')
                lark(['docs', '+update', '--as', 'user', '--doc', m['doc_id'], '--command', 'append', '--content', '@day.xml'], workdir)
                existing = fetch_md(m['doc_id'], workdir)
            missing = [u for u in urls if u not in existing]
            if marker not in existing or missing:
                raise RuntimeError('verification failed for %s: marker=%s missing=%s' % (date, marker in existing, missing[:3]))
            state['synced'][date] = {'doc_id': m['doc_id'], 'run': d.name, 'report_hash': digest, 'items': len(urls),
                                     'synced_at': dt.datetime.now(dt.timezone.utc).isoformat()}
            atomic(STATE, state)
            results.append({'date': date, 'items': len(urls), 'doc': m['url'], 'verified': True})
    print(json.dumps({'success': True, 'dry_run': args.dry_run, 'synced': results,
                      'months': {k: v.get('url') for k, v in state['months'].items()}}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception as e:
        print(json.dumps({'success': False, 'error': str(e)}, ensure_ascii=False))
        sys.exit(1)
