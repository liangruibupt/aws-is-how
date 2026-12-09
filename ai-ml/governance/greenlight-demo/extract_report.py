#!/usr/bin/env python3
"""Extract requirement statuses, policies and check results from a Greenlight report/index.html -> markdown. usage: extract_report.py index.html out.md"""
import re, json, sys, collections
h = open(sys.argv[1]).read()
d = json.loads(re.search(r'<script id="report-data" type="application/json">(.*?)</script>', h, re.S).group(1))
s = d['sets'][0]
out = []
out.append(f"# Greenlight report v{s['version']} ({s['label']})\n")
out.append(f"policyCounts: {s['policyCounts']}\n\nsummary: {s['summary']}\n\nstatus: {[ (x['label'], x.get('note','')) for x in s['status']]}\n")
out.append("## Policies\n")
for p in s['policies']:
    out.append(f"- {p.get('id')} | {p.get('title')} | {p.get('state')} | origin={p.get('origin')}")
out.append("\n## Requirements (In proposal)\n")
for r in s['requirements']:
    if r['status'] == 'proposal':
        out.append(f"- **In proposal** | {r['title']} | {r.get('passageFrom')}")
out.append("\n## Requirements not enforced (gaps) with reason and suggested tool change\n")
for o in s['others']:
    st = o['story']
    fix = o.get('fix') or {}
    out.append(f"- **{st['label']}** | {o['title']} | reason: {st['quote']} | fix: {fix.get('change')}")
out.append("\n## Properties\n")
for p in s['properties']:
    out.append(f"- {p['id']}: {p['text']}\n  - source {p['source']}\n  - notes {p.get('notes')}\n  - assumptions {p.get('assumptions')}\n  - exclusions {p.get('exclusions')}")
out.append("\n## Replay\n")
out.append(json.dumps(d['results']['replay'], indent=1)[:3000])
out.append("\nredundantPolicies: " + json.dumps(d['results']['redundantPolicies'])[:600])
open(sys.argv[2], 'w').write("\n".join(out))
print(collections.Counter(r['status'] for r in s['requirements']), collections.Counter(o['story']['label'] for o in s['others']))
