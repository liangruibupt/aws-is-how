"""01_setup.py - build all test infrastructure + the Agent Context (T1). Idempotent; state in $CTX_STATE (outside repo).

Creates (all named ctxtest-* / ctxtest_*, tagged Project=aws-context-test):
  S3 bucket (parquet data + athena results), Glue DB + 2 tables (business rules R1-R3 in table/column Comment),
  Athena workgroup, IAM ingestion role, Context connection + Agent Context (ontology 'data').
Also turns Glue catalog discovery OPTED_IN (account-level prerequisite) and remembers the previous mode for 99_cleanup.py.
"""
import json, os, time, sys
from botocore.exceptions import ClientError
import pandas as pd
from common import *

sess = session(); ACC = account(); st = load_state(); st["account"] = ACC
BUCKET = f"{PREFIX}-{ACC}-data"; DB = f"{PREFIX}_loans"; WG = f"{PREFIX}-wg"; ROLE = f"{PREFIX}-ingestion"
st.update(bucket=BUCKET, db=DB, workgroup=WG, ingestion_role=ROLE)
tag_list = [{"Key": k, "Value": v} for k, v in TAGS.items()]
s3, glue, ath, iam = (sess.client(x) for x in ("s3", "glue", "athena", "iam"))
log = {"started": now(), "steps": {}}

# ---- S3 ----
try:
    s3.create_bucket(Bucket=BUCKET)
except ClientError as e:
    if e.response["Error"]["Code"] not in ("BucketAlreadyOwnedByYou",): raise
s3.put_public_access_block(Bucket=BUCKET, PublicAccessBlockConfiguration=dict(BlockPublicAcls=True, IgnorePublicAcls=True, BlockPublicPolicy=True, RestrictPublicBuckets=True))
s3.put_bucket_tagging(Bucket=BUCKET, Tagging={"TagSet": tag_list})
for t in ("loans", "customers"):
    s3.upload_file(os.path.join(HERE, "data", f"{t}.parquet"), BUCKET, f"{t}/{t}.parquet")

# ---- Glue (business rules live in Comment fields; ingested by Context as description) ----
RULES_LOANS = ("Loan portfolio, one row per loan. BUSINESS RULES: "
 "(R1) 'Average default risk' of any portfolio/segment/region is the EXPOSURE-WEIGHTED default rate = SUM(amount*default_flag)/SUM(amount), NOT the plain AVG(default_flag). "
 "(R2) 'Exposure' = SUM(amount) over loans with written_off_flag = 0 (written-off loans are excluded from exposure). "
 "(R3) An 'active customer' is a customer with at least one loan with status = 'OPEN' whose opened_date is within the 12 months before the reporting date (reference date 2026-12-01, i.e. opened_date >= '2025-12-01').")
cols_loans = [("loan_id", "string", "Primary key."), ("customer_id", "string", "FK to customers.customer_id."),
 ("segment", "string", "RETAIL, SME or CORPORATE."), ("region", "string", "NA, EMEA, APAC or LATAM."),
 ("amount", "double", "Loan amount in USD. Weight for average default risk (R1); summed for exposure (R2) after excluding written_off_flag=1."),
 ("status", "string", "OPEN, CLOSED, DEFAULTED or WRITTEN_OFF. Used in rule R3 (active customer needs status OPEN)."),
 ("default_flag", "bigint", "1 if the loan defaulted. Average default risk must be amount-weighted (R1)."),
 ("written_off_flag", "bigint", "1 if written off; such loans are NOT part of exposure (R2)."),
 ("opened_date", "string", "ISO date yyyy-mm-dd. Used in rule R3 (last 12 months before 2026-12-01).")]
cols_cust = [("customer_id", "string", "Primary key."), ("name", "string", "Customer name."),
 ("tier", "string", "GOLD, SILVER or BRONZE."), ("region", "string", "NA, EMEA, APAC or LATAM.")]
try:
    glue.create_database(DatabaseInput={"Name": DB, "Description": "AWS Context hands-on test database (ctxtest)"}, Tags=TAGS)
except glue.exceptions.AlreadyExistsException:
    pass
for tname, cols, desc in (("loans", cols_loans, RULES_LOANS), ("customers", cols_cust, "Customer master data.")):
    ti = {"Name": f"{PREFIX}_{tname}", "Description": desc, "TableType": "EXTERNAL_TABLE", "Parameters": {"classification": "parquet"},
          "StorageDescriptor": {"Columns": [{"Name": n, "Type": t, "Comment": c} for n, t, c in cols],
            "Location": f"s3://{BUCKET}/{tname}/", "InputFormat": "org.apache.hadoop.hive.ql.io.parquet.MapredParquetInputFormat",
            "OutputFormat": "org.apache.hadoop.hive.ql.io.parquet.MapredParquetOutputFormat",
            "SerdeInfo": {"SerializationLibrary": "org.apache.hadoop.hive.ql.io.parquet.serde.ParquetHiveSerDe"}}}
    try: glue.create_table(DatabaseName=DB, TableInput=ti)
    except glue.exceptions.AlreadyExistsException: glue.update_table(DatabaseName=DB, TableInput=ti)
st["tables"] = [f"{PREFIX}_loans", f"{PREFIX}_customers"]

# ---- Athena workgroup ----
try:
    ath.create_work_group(Name=WG, Configuration={"ResultConfiguration": {"OutputLocation": f"s3://{BUCKET}/athena-results/"}, "EnforceWorkGroupConfiguration": True,
                          "BytesScannedCutoffPerQuery": 10_000_000_000}, Tags=tag_list)
except ClientError as e:
    if "already" not in str(e).lower(): raise

# ---- IAM ingestion role ----
trust = {"Version": "2012-10-17", "Statement": [{"Effect": "Allow", "Principal": {"Service": "glue.amazonaws.com"}, "Action": "sts:AssumeRole",
  "Condition": {"StringEquals": {"aws:SourceAccount": ACC}, "ArnLike": {"aws:SourceArn": [f"arn:aws:glue:{REGION}:{ACC}:catalog", f"arn:aws:glue:{REGION}:{ACC}:catalog/*"]}}}]}
pol = {"Version": "2012-10-17", "Statement": [
  {"Effect": "Allow", "Action": "context:IngestAgentContext", "Resource": "*",
   "Condition": {"ArnLike": {"context:SourceArn": [f"arn:aws:glue:{REGION}:{ACC}:catalog", f"arn:aws:glue:{REGION}:{ACC}:catalog/*", f"arn:aws:glue:{REGION}:{ACC}:connection/*"]},
                 "StringEquals": {"aws:ResourceAccount": "${aws:PrincipalAccount}"}}},
  {"Effect": "Allow", "Action": "glue:SendMetadata", "Resource": f"arn:aws:glue:{REGION}:{ACC}:catalog"}]}
try:
    iam.create_role(RoleName=ROLE, AssumeRolePolicyDocument=json.dumps(trust), Tags=tag_list)
except iam.exceptions.EntityAlreadyExistsException:
    iam.update_assume_role_policy(RoleName=ROLE, PolicyDocument=json.dumps(trust))
iam.put_role_policy(RoleName=ROLE, PolicyName="ingest", PolicyDocument=json.dumps(pol))
st["ingestion_role_arn"] = f"arn:aws:iam::{ACC}:role/{ROLE}"
save_state(st)

# ---- Glue auto-discovery prerequisite ----
prev = glue.get_catalog_discovery()["Mode"]
st.setdefault("discovery_before", prev)
if prev != "OPTED_IN":
    glue.put_catalog_discovery(Mode="OPTED_IN")
save_state(st)
time.sleep(10)  # IAM propagation

# ---- Context: connection + agent context ----
c = ctx(); t0 = time.time()
if "connection_id" not in st:
    req = dict(name=f"{PREFIX}-glue-loans", dataSource={"type": "GLUE_DATA_CATALOG", "location": {"arn": f"arn:aws:glue:{REGION}:{ACC}:catalog"}},
               scope={"selectors": [{"path": [{"level": "glueService", "id": "GLUE"}, {"level": "glueDatabase", "id": DB}]}]},
               ingestionConfig={"roleArn": st["ingestion_role_arn"]}, tags=TAGS)  # no accessConfig -> caller credentials
    r, dt, e = timed(c.create_connection, **req)
    log["steps"]["CreateConnection"] = {"req": req, "resp": strip_meta(r), "sec": dt, "error": str(e)}
    if e: save_result("t1_build.json", log); print("CreateConnection failed:", e); sys.exit(1)
    st["connection_id"] = r["id"]; save_state(st)
print("connection", st["connection_id"])
cn = c.get_connection(connectionId=st["connection_id"]); log["steps"]["GetConnection"] = strip_meta(cn)
if "agent_context_id" not in st:
    req = dict(name=f"{PREFIX}-loans", description="ctxtest loan portfolio",
               connectionMappings=[{"connectionId": st["connection_id"], "ontologyMappings": [{"ontologyId": f"arn:aws:context:{REGION}::ontology/data"}]}], tags=TAGS)
    r, dt, e = timed(c.create_agent_context, **req)
    log["steps"]["CreateAgentContext"] = {"req": req, "resp": strip_meta(r), "sec": dt, "error": str(e)}
    if e: save_result("t1_build.json", log); print("CreateAgentContext failed:", e); sys.exit(1)
    st["agent_context_id"] = r["id"]; st["agent_context_arn"] = r.get("arn"); st["ctx_created_at"] = time.time(); save_state(st)
aid = st["agent_context_id"]; t0 = st.get("ctx_created_at", time.time()); polls = []
while True:
    g = strip_meta(c.get_agent_context(agentContextId=aid)); polls.append({"t": round(time.time() - t0, 1), "status": g["status"]})
    print(polls[-1])
    if g["status"] in ("ACTIVE", "FAILED") or time.time() - t0 > 1200: break
    time.sleep(15)
log["steps"]["GetAgentContext_final"] = g; log["polls"] = polls; log["time_to_active_sec"] = round(time.time() - t0, 1)
st["mcp_url"] = g.get("mcpServerUrl"); st["agent_context_arn"] = g["arn"]; save_state(st)
save_result("t1_build.json", log)
print(redact(json.dumps(g, default=str, indent=1)))
