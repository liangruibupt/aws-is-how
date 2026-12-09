"""04_governance.py - T4: identity & governance matrix over the MCP tools.

Creates 4 roles (ctxtest-reader / ctxtest-denied / ctxtest-nodata / ctxtest-dataread), assumes each, calls a set of MCP tools
and records allow/deny with verbatim errors. 'nodata' = may call every context action but has NO Glue/S3/Athena permissions;
'dataread' = same plus Glue/S3/LakeFormation read. Compares ExecuteSql / AgenticRetrieve results to test 'agents only see what the caller may see'.
"""
import asyncio, json, time
from common import *
from mcp_sigv4 import open_session, call

st = load_state(); ACC = st["account"]; AID = st["agent_context_id"]; CONN = st["connection_id"]; ARN = st["agent_context_arn"]
iam = session().client("iam"); sts = session().client("sts"); tag = [{"Key": k, "Value": v} for k, v in TAGS.items()]
TARN = f"arn:aws:glue:{REGION}:{ACC}:table/{st['db']}/{PREFIX}_loans"
trust = {"Version": "2012-10-17", "Statement": [{"Effect": "Allow", "Principal": {"AWS": f"arn:aws:iam::{ACC}:root"}, "Action": "sts:AssumeRole"}]}
ALL_CTX = ["context:SearchAgentContext", "context:TraverseAgentContext", "context:AgenticRetrieve", "context:AgenticRetrieveStream", "context:ExecuteSql", "context:GetAgentContext"]
roles = {
 "ctxtest-reader": [{"Effect": "Allow", "Action": ["context:SearchAgentContext", "context:AgenticRetrieve"], "Resource": ARN}],
 "ctxtest-denied": [{"Effect": "Allow", "Action": ["context:*"], "Resource": "*"}, {"Effect": "Deny", "Action": "context-mcp:InvokeMcp", "Resource": "*"}],
 "ctxtest-nodata": [{"Effect": "Allow", "Action": ALL_CTX + ["context:ListAgentContexts"], "Resource": "*"}],
 "ctxtest-dataread": [{"Effect": "Allow", "Action": ALL_CTX + ["context:ListAgentContexts"], "Resource": "*"},
                      {"Effect": "Allow", "Action": ["glue:GetTable", "glue:GetTables", "glue:GetDatabase", "glue:GetPartitions", "lakeformation:GetDataAccess"], "Resource": "*"},
                      {"Effect": "Allow", "Action": ["s3:GetObject", "s3:ListBucket"], "Resource": [f"arn:aws:s3:::{st['bucket']}", f"arn:aws:s3:::{st['bucket']}/*"]}],
}
st["roles"] = list(roles)
for n, stm in roles.items():
    try: iam.create_role(RoleName=n, AssumeRolePolicyDocument=json.dumps(trust), Tags=tag)
    except iam.exceptions.EntityAlreadyExistsException: pass
    iam.put_role_policy(RoleName=n, PolicyName="p", PolicyDocument=json.dumps({"Version": "2012-10-17", "Statement": stm}))
save_state(st); time.sleep(15)


def role_creds(n):
    for i in range(6):
        try:
            c = sts.assume_role(RoleArn=f"arn:aws:iam::{ACC}:role/{n}", RoleSessionName="ctxtest")["Credentials"]
            from botocore.credentials import Credentials
            return Credentials(c["AccessKeyId"], c["SecretAccessKey"], c["SessionToken"])
        except Exception:
            time.sleep(8)
    raise RuntimeError("assume failed " + n)


async def matrix(node_id):
    res = {}
    tools = {
     "SearchAgentContext": {"agentContextId": AID, "query": "loans", "searchType": "AUTO", "maxResults": 3},
     "TraverseAgentContext": {"agentContextId": AID, "nodeId": node_id, "traversalStrategy": {"direction": "BOTH", "maxDepth": 1}, "maxResults": 3},
     "ExecuteSql": {"agentContextId": AID, "connectionId": CONN, "query": {"sql": {"statement": f'SELECT COUNT(*) AS "n" FROM "{TARN}"', "tables": [{"glueTableArn": TARN}]}}},
     "AgenticRetrieve": {"agentContextId": AID, "messages": [{"role": "USER", "content": "How many rows are in the loans table? Use the data."}]},
     "GetAgentContext": {"agentContextId": AID},
     "ListAgentContexts": {},
     "ListChangeSets": {"agentContextId": AID, "status": "PUBLISHED"},
     "ListCurationProposals": {"agentContextId": AID, "status": "PENDING_REVIEW"},
    }
    for role in ["admin"] + list(roles):
        creds = session().get_credentials().get_frozen_credentials() if role == "admin" else role_creds(role)
        res[role] = {}
        try:
            async with open_session(creds) as s:
                for t, a in tools.items():
                    if role == "admin" and t == "AgenticRetrieve": continue  # already measured elsewhere; save agent units
                    try:
                        p, dt, e, raw = await call(s, f"context___{t}", a)
                        res[role][t] = {"allowed": not e, "seconds": round(dt, 1), "response": redact(raw[:700])}
                    except Exception as ex:
                        res[role][t] = {"allowed": False, "exception": redact(f"{type(ex).__name__}: {ex}")[:700]}
        except BaseException as ex:
            subs = getattr(ex, "exceptions", None) or [ex]
            def leaf(e):
                while getattr(e, "exceptions", None): e = e.exceptions[0]
                return e
            le = leaf(ex); detail = f"{type(le).__name__}: {le}"
            if hasattr(le, "response"): detail += f" | status={le.response.status_code} body={le.response.text[:600] if hasattr(le.response,'text') else ''}"
            res[role]["_session"] = {"allowed": False, "exception": redact(detail)[:1500]}
        print(role, {k: (v.get("allowed")) for k, v in res[role].items()}, flush=True)
    return res


async def main():
    creds = session().get_credentials().get_frozen_credentials()
    async with open_session(creds) as s:
        p, *_ = await call(s, "context___SearchAgentContext", {"agentContextId": AID, "query": "ctxtest_loans table", "searchType": "KEYWORD", "maxResults": 5})
    node = next(i["nodeId"] for i in p["items"] if i["nodeId"].startswith("glueTable:"))
    out = await matrix(node)
    save_result("t4_governance.json", out)

asyncio.run(main())
