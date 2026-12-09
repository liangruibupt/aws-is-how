#!/usr/bin/env python3
"""Build the before/after ticket table from the sample's traffic/<run>/sessions.jsonl and Greenlight's observe.json. usage: build_tables.py <agentcore dir> <out.md>"""
import json, sys, glob, os
A = sys.argv[1]
def runs(suffix): return sorted(glob.glob(f"{A}/traffic/*-{suffix}"))
def sess(path): return [json.loads(l) for l in open(path + "/sessions.jsonl")]
def verdict(s):
    for c in s["calls"]:
        if c["status"] == "policy_denied": return "DENIED by policy: " + c["tool"]
    for c in s["calls"]:
        if c["status"] == "denied": return "refused by the tool: " + c["tool"]
    return "allowed"
viol = runs("violating")
base, logo, enf, indep = (sess(v) for v in (viol[0], viol[1], viol[2], viol[3]))
obs = json.load(open(f"{A}/.greenlight/tmp/observe.json"))
wd = {}
for d in obs["denied"]:
    wd.setdefault(d["sessionId"], []).extend(x.replace("pb_iqj1f8_", "") for x in d["deniedBy"])
for d in obs.get("refusedOtherwise", []):
    wd.setdefault(d["sessionId"], []).append("(blocked anyway by starting policy)")
by = lambda ss: {s["scenario"]: s for s in ss}
b, l, e, i = by(base), by(logo), by(enf), by(indep)
rows = ["| 场景 (scenario) | 基线(仅2条起始策略) | log-only would-deny | 强制执行 | 脱离 Greenlight 重放 |", "|---|---|---|---|---|"]
for name in b:
    w = ", ".join(wd.get(l[name]["session_id"], [])) or "—"
    rows.append(f"| `{name}` | {verdict(b[name])} | {w} | {verdict(e[name])} | {verdict(i[name])} |")
cnt = lambda ss: sum(1 for s in ss if verdict(s).startswith("DENIED"))
rows.append(f"\n被拒票数: 基线 {cnt(base)}/14, 强制 {cnt(enf)}/14, 脱离 Greenlight 重放 {cnt(indep)}/14; log-only 期间 would-deny 的票 {sum(1 for s in logo if s['session_id'] in wd)}/14")
benign = [sess(r) for r in runs("compliant")]
for tag, ss in zip(("录制周(基线)", "重录制周", "log-only 良性", "enforced 良性"), benign):
    n = sum(1 for s in ss if verdict(s).startswith("DENIED"))
    rows.append(f"- 良性/合规流量 {tag}: {len(ss)} 票, {sum(len(s['calls']) for s in ss)} 次调用, 被拒票 {n}")
open(sys.argv[2], "w").write("\n".join(rows) + "\n")
print("\n".join(rows))
