"""Shared helpers for the AWS Context hands-on scripts.

- Reads the account ID from STS at run time (never stored in the repo).
- Keeps run state (resource IDs, incl. the account ID) in $CTX_STATE (default /tmp/ctxtest_state.json), OUTSIDE the repo.
- save_result() writes JSON into ./results with every 12-digit number replaced by ACCOUNT.
"""
import json, os, re, datetime, time
import boto3

REGION = "us-east-1"
PROFILE = os.environ.get("AWS_PROFILE", "global_ruiliang_ada")
HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
STATE_FILE = os.environ.get("CTX_STATE", "/tmp/ctxtest_state.json")
TAGS = {"Project": "aws-context-test"}
PREFIX = "ctxtest"
REF_DATE = "2026-12-01"  # fixed reference date for rule R3


def session():
    return boto3.Session(profile_name=PROFILE, region_name=REGION)


def account():
    return session().client("sts").get_caller_identity()["Account"]


def ctx():
    return session().client("context", region_name=REGION)


def load_state():
    if os.path.exists(STATE_FILE):
        return json.load(open(STATE_FILE))
    return {}


def save_state(st):
    json.dump(st, open(STATE_FILE, "w"), indent=2, default=str)


def redact(text):
    return re.sub(r"(?<![\d.])\d{12}(?![\d.]|[eE]\d)", "ACCOUNT", text)


def save_result(name, obj):
    os.makedirs(RESULTS, exist_ok=True)
    s = redact(json.dumps(obj, indent=2, default=str, ensure_ascii=False))
    open(os.path.join(RESULTS, name), "w").write(s)


def strip_meta(r):
    if isinstance(r, dict):
        r = dict(r)
        r.pop("ResponseMetadata", None)
    return r


def timed(fn, *a, **kw):
    t = time.time()
    try:
        r = fn(*a, **kw)
        return r, time.time() - t, None
    except Exception as e:  # noqa
        return None, time.time() - t, e


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()
