"""mcp_sigv4.py - minimal SigV4-signed MCP (Streamable HTTP) client helpers for AWS Context.

Endpoint: https://context-mcp.<region>.api.aws/mcp ; signing service name: context-mcp.
Every HTTP request (POST/GET/DELETE) is signed with botocore SigV4Auth using the given credentials.
"""
import contextlib, json, time
import httpx
from botocore.auth import SigV4Auth
from botocore.awsrequest import AWSRequest
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

REGION = "us-east-1"
URL = f"https://context-mcp.{REGION}.api.aws/mcp"


class SigV4HttpxAuth(httpx.Auth):
    requires_request_body = True

    def __init__(self, creds, region=REGION, service="context-mcp"):
        self.creds, self.region, self.service = creds, region, service

    def auth_flow(self, request):
        body = request.content or b""
        hdrs = {k: v for k, v in request.headers.items() if k.lower() not in ("connection", "content-length", "accept-encoding")}
        aws = AWSRequest(method=request.method, url=str(request.url), data=body, headers=hdrs)
        SigV4Auth(self.creds, self.service, self.region).add_auth(aws)
        for k, v in aws.headers.items():
            request.headers[k] = v
        yield request


def make_httpx_factory(creds):
    def factory(headers=None, timeout=None, auth=None):
        return httpx.AsyncClient(headers=headers, timeout=timeout or httpx.Timeout(120, read=300), auth=SigV4HttpxAuth(creds), follow_redirects=True)
    return factory


@contextlib.asynccontextmanager
async def open_session(creds, url=URL):
    async with streamablehttp_client(url, httpx_client_factory=make_httpx_factory(creds), timeout=120, sse_read_timeout=300) as (r, w, _):
        async with ClientSession(r, w) as s:
            await s.initialize()
            yield s


async def list_all_tools(s):
    """Follow tools/list pagination. Returns (pages, tools) where pages = [[names...], ...]."""
    pages, tools, cursor = [], [], None
    while True:
        res = await s.list_tools(cursor=cursor) if cursor else await s.list_tools()
        pages.append([t.name for t in res.tools]); tools += res.tools
        cursor = res.nextCursor
        if not cursor:
            return pages, tools


async def call(s, name, args):
    """Returns (parsed_result, seconds, is_error, raw_text)."""
    t = time.time()
    res = await s.call_tool(name, args)
    dt = time.time() - t
    txt = "".join(getattr(c, "text", "") for c in res.content)
    try:
        parsed = json.loads(txt)
    except Exception:
        parsed = txt
    return parsed, dt, bool(res.isError), txt
