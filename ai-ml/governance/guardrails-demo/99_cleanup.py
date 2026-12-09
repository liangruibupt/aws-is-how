"""Delete every guardrail (all versions) whose name starts with gvtest-gr-, then verify nothing with that prefix is left
(guardrails, IAM roles/policies, CloudWatch log groups). Only touches resources with our exact prefix."""
import time
from common import *
bd = bedrock(); s = session(); out = {"deleted": [], "leftovers": {}}
for g in bd.list_guardrails()["guardrails"]:
    if g["name"].startswith(PREFIX):
        bd.delete_guardrail(guardrailIdentifier=g["id"]); out["deleted"].append(dict(id=g["id"], name=g["name"])); print("deleted guardrail", g["id"], g["name"])
time.sleep(5)
out["leftovers"]["guardrails"] = [g["name"] for g in bd.list_guardrails()["guardrails"] if g["name"].startswith(PREFIX)]
iam = s.client("iam")
out["leftovers"]["iam_roles"] = [r["RoleName"] for r in iam.list_roles()["Roles"] if r["RoleName"].startswith(PREFIX)]
out["leftovers"]["iam_policies"] = [p["PolicyName"] for p in iam.list_policies(Scope="Local")["Policies"] if p["PolicyName"].startswith(PREFIX)]
logs = s.client("logs")
out["leftovers"]["log_groups"] = [g["logGroupName"] for g in logs.describe_log_groups(logGroupNamePrefix=PREFIX)["logGroups"]] + \
    [g["logGroupName"] for g in logs.describe_log_groups(logGroupNamePrefix="/aws/bedrock/" + PREFIX)["logGroups"]]
# also guardrail versions of anything left (none expected)
out["clean"] = not any(out["leftovers"].values())
save("99_cleanup.json", out); print(json.dumps(out, indent=1))
