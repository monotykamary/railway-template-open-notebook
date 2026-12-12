"""Read-only checks for the public proxy and private notebook API."""
import os
from urllib import error, parse, request

class NoRedirect(request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None

origin = os.environ["BASE_URL"].rstrip("/")
target = parse.urlsplit(origin)
if target.scheme != "https" or not target.hostname or target.username or target.path or target.query or target.fragment:
    raise SystemExit("Expected HTTPS origin")
client = request.build_opener(NoRedirect)
with client.open(origin + "/health", timeout=30) as response:
    if response.status != 200 or response.read(16).strip() != b"ok":
        raise SystemExit("Proxy health check failed")
try:
    with client.open(origin + "/api/notebooks", timeout=30):
        raise SystemExit("Anonymous notebook access was not rejected")
except error.HTTPError as exc:
    if exc.code not in (401, 403):
        raise
print("Proxy healthy and anonymous access denied")
