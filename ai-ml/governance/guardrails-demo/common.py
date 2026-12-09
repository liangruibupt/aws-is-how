"""Shared helpers for the Bedrock Guardrails demo (no account IDs / secrets in this file)."""
import json, os, re, time, math
import boto3
from botocore.config import Config

REGION = "us-east-1"
PREFIX = "gvtest-gr-"
GUARDRAIL_NAME = PREFIX + "refund-agent"
TAGS = [{"key": "Project", "value": "governance-demo"}]
# Claude Haiku 4.5 through the US cross-region inference profile (any Converse-capable model works)
MODEL_ID = os.environ.get("DEMO_MODEL_ID", "us.anthropic.claude-haiku-4-5-20251001-v1:0")
HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "results")
os.makedirs(RESULTS, exist_ok=True)

_cfg = Config(region_name=REGION, connect_timeout=10, read_timeout=60, retries={"max_attempts": 3, "mode": "standard"})

def session():
    # honours AWS_PROFILE from the environment; this demo was run with the lab profile only
    return boto3.Session(region_name=REGION)

def bedrock():
    return session().client("bedrock", config=_cfg)

def runtime():
    return session().client("bedrock-runtime", config=_cfg)

_ACCT = re.compile(r"\b\d{12}\b")
def redact(obj):
    """Replace any 12-digit account id in a JSON-serialisable object with ACCOUNT."""
    s = json.dumps(obj, ensure_ascii=False, indent=2, default=str)
    return _ACCT.sub("ACCOUNT", s)

def save(name, obj):
    with open(os.path.join(RESULTS, name), "w") as f:
        f.write(redact(obj) + "\n")

def load(name, default=None):
    p = os.path.join(RESULTS, name)
    if not os.path.exists(p):
        return default
    with open(p) as f:
        return json.load(f)

def state():
    """guardrail id/version written by 00_create_guardrail.py"""
    st = load("state.json")
    if not st:
        raise SystemExit("run 00_create_guardrail.py first")
    return st

def units(text):
    """text units: 1 per started 1,000 characters (min 1 for non-empty text)"""
    return max(1, math.ceil(len(text) / 1000)) if text else 0

class Timer:
    def __enter__(self):
        self.t = time.perf_counter(); return self
    def __exit__(self, *a):
        self.ms = round((time.perf_counter() - self.t) * 1000)

# --- the shared storyline: refund policy used as grounding source and as agent system prompt ---
REFUND_POLICY = (
    "ExampleMart refund policy. Orders can be refunded within 30 days of delivery. "
    "Items must be unused and in original packaging. Refunds up to $50 can be issued by the support agent "
    "directly. Refunds above $50 require manager approval. Digital gift cards are non-refundable. "
    "Refunds are returned to the original payment method within 5 to 7 business days."
)
