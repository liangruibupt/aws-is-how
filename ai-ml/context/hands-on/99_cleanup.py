"""99_cleanup.py - delete everything this test created (ctxtest-*), restore Glue catalog discovery, then verify nothing is left.
Safe to re-run. Only touches resources whose names start with ctxtest- / ctxtest_ (or ids recorded in the state file).
"""
import json, time
from botocore.exceptions import ClientError
from common import *

st = load_state(); sess = session(); ACC = account(); c = ctx(); log = {}
iam, s3, glue, ath = sess.client("iam"), sess.client("s3"), sess.client("glue"), sess.client("athena")


def attempt(name, fn, *a, **kw):
    try: fn(*a, **kw); log[name] = "ok"
    except Exception as e: log[name] = redact(str(e))[:300]
    print(name, log[name])


# --- Context ---
ids = [x["id"] for x in c.list_agent_contexts()["items"] if x["name"].startswith(PREFIX)]
for aid in ids:
    for p in [st.get("curation_policy_id")]:
        if p: attempt("disassociate_policy", c.disassociate_curation_policy, agentContextId=aid, curationPolicyId=p)
    attempt(f"delete_agent_context_{aid}", c.delete_agent_context, agentContextId=aid)
t0 = time.time()
while time.time() - t0 < 600:
    left = [x for x in c.list_agent_contexts()["items"] if x["name"].startswith(PREFIX)]
    if not left: break
    time.sleep(10)
for x in c.list_connections()["items"]:
    if x["name"].startswith(PREFIX): attempt(f"delete_connection_{x['id']}", c.delete_connection, connectionId=x["id"])
for x in c.list_curation_policies()["items"]:
    if x["name"].startswith(PREFIX): attempt(f"delete_policy_{x['id']}", c.delete_curation_policy, curationPolicyId=x["id"])
for x in c.list_ontologies()["items"]:
    if (x.get("name") or "").startswith(PREFIX): attempt(f"delete_ontology_{x['id']}", c.delete_ontology, ontologyId=x["id"])

# --- Athena / S3 / Glue ---
attempt("athena_wg", ath.delete_work_group, WorkGroup=f"{PREFIX}-wg", RecursiveDeleteOption=True)
bucket = f"{PREFIX}-{ACC}-data"
try:
    pg = s3.get_paginator("list_object_versions")
    for page in pg.paginate(Bucket=bucket):
        objs = [{"Key": v["Key"], "VersionId": v["VersionId"]} for v in page.get("Versions", []) + page.get("DeleteMarkers", [])]
        if objs: s3.delete_objects(Bucket=bucket, Delete={"Objects": objs})
    attempt("s3_bucket", s3.delete_bucket, Bucket=bucket)
except ClientError as e: log["s3_bucket"] = redact(str(e))[:200]
for t in (f"{PREFIX}_loans", f"{PREFIX}_customers"): attempt(f"glue_table_{t}", glue.delete_table, DatabaseName=f"{PREFIX}_loans", Name=t)
attempt("glue_db", glue.delete_database, Name=f"{PREFIX}_loans")
if st.get("discovery_before") and st["discovery_before"] != "OPTED_IN":
    attempt("glue_discovery_restore", glue.put_catalog_discovery, Mode=st["discovery_before"])

# --- IAM ---
for r in [f"{PREFIX}-ingestion", f"{PREFIX}-reader", f"{PREFIX}-denied", f"{PREFIX}-nodata", f"{PREFIX}-dataread"]:
    try:
        for p in iam.list_role_policies(RoleName=r)["PolicyNames"]: iam.delete_role_policy(RoleName=r, PolicyName=p)
        for p in iam.list_attached_role_policies(RoleName=r)["AttachedPolicies"]: iam.detach_role_policy(RoleName=r, PolicyArn=p["PolicyArn"])
        iam.delete_role(RoleName=r); log[f"role_{r}"] = "ok"
    except iam.exceptions.NoSuchEntityException: log[f"role_{r}"] = "absent"
    except Exception as e: log[f"role_{r}"] = redact(str(e))[:200]

# --- verification ---
v = {}
v["agent_contexts"] = [x["name"] for x in c.list_agent_contexts()["items"] if x["name"].startswith(PREFIX)]
v["connections"] = [x["name"] for x in c.list_connections()["items"] if x["name"].startswith(PREFIX)]
v["curation_policies"] = [x["name"] for x in c.list_curation_policies()["items"] if x["name"].startswith(PREFIX) and x.get("status") != "DELETED"]
v["ontologies"] = [x.get("name") for x in c.list_ontologies()["items"]]
v["s3_buckets"] = [b["Name"] for b in s3.list_buckets()["Buckets"] if b["Name"].startswith(PREFIX)]
v["glue_databases"] = [d["Name"] for d in glue.get_databases()["DatabaseList"] if d["Name"].startswith(PREFIX)]
v["athena_workgroups"] = [w["Name"] for w in ath.list_work_groups()["WorkGroups"] if w["Name"].startswith(PREFIX)]
v["iam_roles"] = [r["RoleName"] for r in iam.list_roles()["Roles"] if r["RoleName"].startswith(PREFIX)]
v["glue_catalog_discovery"] = glue.get_catalog_discovery()["Mode"]
log["verification"] = v
print(json.dumps(v, indent=1)); save_result("cleanup.json", log)
