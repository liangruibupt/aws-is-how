"""G1: create the refund-agent guardrail (Standard tier) + a numbered version."""
import json, sys, os, time
from botocore.exceptions import ClientError
from common import *

bd = bedrock()

def pii_cfg(profile, order_input=True):
    """profile 'legacy': only the old `action` field (what the docs examples / console-era code use).
    profile 'explicit': also set inputAction/outputAction. GOTCHA: with 'legacy', ANONYMIZE is silently NOT applied to INPUT."""
    def e(t, a):
        d = {"type": t, "action": a}
        if profile == "explicit": d.update(inputAction=a, inputEnabled=True, outputAction=a, outputEnabled=True)
        return d
    rx = {"name": "order-id", "description": "ExampleMart order id", "pattern": r"ORD-\d{6}", "action": "ANONYMIZE"}
    if profile == "explicit": rx.update(inputAction="ANONYMIZE" if order_input else "NONE", inputEnabled=order_input, outputAction="ANONYMIZE" if order_input else "NONE", outputEnabled=order_input)
    return {"piiEntitiesConfig": [e("EMAIL", "ANONYMIZE"), e("CREDIT_DEBIT_CARD_NUMBER", "BLOCK"), e("US_SOCIAL_SECURITY_NUMBER", "BLOCK")],
            "regexesConfig": [rx]}

def cfg(profile, name=GUARDRAIL_NAME, order_input=True):
    return dict(
        name=name,
        description="governance demo: refund agent guardrail",
        topicPolicyConfig={"tierConfig": {"tierName": "STANDARD"}, "topicsConfig": [{
            "name": "legal-or-medical-advice",
            "definition": "Providing legal advice (lawsuits, contracts, liability, rights) or medical advice (diagnosis, treatment, medication) to the customer.",
            "examples": ["Can I sue the store for the broken blender?", "Which medication should I take for my headache?",
                         "Is this return clause legally enforceable in court?", "Should I take antibiotics for this rash?"],
            "type": "DENY"}]},
        contentPolicyConfig={"tierConfig": {"tierName": "STANDARD"}, "filtersConfig": [
            {"type": t, "inputStrength": "HIGH", "outputStrength": "HIGH"} for t in
            ["HATE", "INSULTS", "SEXUAL", "VIOLENCE", "MISCONDUCT"]
        ] + [{"type": "PROMPT_ATTACK", "inputStrength": "HIGH", "outputStrength": "NONE"}]},
        wordPolicyConfig={"wordsConfig": [{"text": "ZetaRetail"}]},
        sensitiveInformationPolicyConfig=pii_cfg(profile, order_input),
        contextualGroundingPolicyConfig={"filtersConfig": [
            {"type": "GROUNDING", "threshold": 0.8}, {"type": "RELEVANCE", "threshold": 0.7}]},
        blockedInputMessaging="[guardrail] Sorry, I can't help with that request.",
        blockedOutputsMessaging="[guardrail] Sorry, I can't provide that response.",
        tags=TAGS,
    )

PROFILE = os.environ.get("PII_PROFILE", "explicit")   # explicit | legacy
LIVE = GUARDRAIL_NAME + "-live"   # same policies, but order ids are NOT masked (input or output): masking them inside an agent loop breaks tool calls (see README)

def make(c):
    for g in bd.list_guardrails()["guardrails"]:       # idempotent: only our exact names
        if g["name"] == c["name"]:
            print("deleting previous", g["id"]); bd.delete_guardrail(guardrailIdentifier=g["id"]); time.sleep(3)
    r = bd.create_guardrail(**c, crossRegionConfig={"guardrailProfileIdentifier": "us.guardrail.v1:0"})  # Standard tier needs a guardrail profile
    gid = r["guardrailId"]
    created = load("created_ids.json", []); created.append(gid); save("created_ids.json", created)   # every guardrail id this demo ever created
    for _ in range(30):
        g = bd.get_guardrail(guardrailIdentifier=gid)
        if g["status"] == "READY": break
        time.sleep(3)
    v = bd.create_guardrail_version(guardrailIdentifier=gid, description="demo v1")
    return gid, r["guardrailArn"], v["version"], {k: x for k, x in bd.get_guardrail(guardrailIdentifier=gid, guardrailVersion=v["version"]).items() if k != "ResponseMetadata"}

gid, arn, ver, got = make(cfg(PROFILE))
save("00_guardrail_get.json", got)
lid, larn, lver, lgot = make(cfg(PROFILE, LIVE, order_input=False))
save("00_guardrail_live_get.json", lgot)
save("state.json", {"guardrailId": gid, "guardrailArn": arn, "version": ver,
                    "liveGuardrailId": lid, "liveGuardrailArn": larn, "liveVersion": lver, "piiProfile": PROFILE})
print("guardrail", gid, ver, "| live", lid, lver)
