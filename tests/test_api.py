"""The local API: every address refuses a request without the session token, and the ones that no window test reaches work."""
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

import pytest

from dvsynq import server
from dvsynq.__main__ import _free_port, start_server

OPEN = {"/auth/callback", "/oauth/{provider:openai|gemini|azure}/callback", "/oauth/openrouter/callback", "/oauth/openrouter/callback/{state}"}


@pytest.fixture(scope="module")
def app(tmp_path_factory):
    d = tmp_path_factory.mktemp("api")
    with pytest.MonkeyPatch.context() as m:
        m.setenv("DVSYNQ_NO_BROWSER", "1")
        m.setenv("DVSYNQ_DOWNLOADS", str(d / "Downloads"))
        core, link, _, stop = start_server(_free_port(), str(d / "data"))
        yield core, link.split("/?")[0], d
        stop()


def call(app, method, path, data=None, token=True, raw=False):
    core, base, _ = app
    body = data if isinstance(data, bytes) else json.dumps(data).encode() if data is not None else (b"{}" if method == "POST" else None)
    rq = urllib.request.Request(base + path, data=body, method=method, headers={"Content-Type": "application/json", **({"X-DT-Token": core.token} if token else {})})
    try:
        with urllib.request.urlopen(rq, timeout=20) as r:
            t = r.read()
            return r.status, t if raw else json.loads(t or b"{}")
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def routes():
    src = Path(server.__file__).read_text("utf-8")
    out = re.findall(r'add_(get|post|put|delete)\("([^"]+)"', src)
    return [(m.upper(), p) for m, p in out if sys.platform == "darwin" or "/native/" not in p]


def test_every_address_needs_the_token(app):
    """Any web page could send requests to 127.0.0.1, so nothing may answer without the token of this start."""
    rs = routes()
    assert len(rs) > 90
    bad = []
    for method, p in rs:
        if p in OPEN:
            continue                                            # checked by their own one-time state, see test_browser_auth.py
        path = re.sub(r"\{[^}]+\}", "x", p)
        st, _ = call(app, method, path, token=False, raw=True)
        if st != 403:
            bad.append((method, p, st))
    assert not bad


def test_sign_in_callbacks_refuse_an_unknown_state(app):
    for p in ("/auth/callback?code=c&state=nope", "/oauth/gemini/callback?code=c&state=nope", "/oauth/openrouter/callback/nope?code=c"):
        st, body = call(app, "GET", p, token=False, raw=True)
        text = (body if isinstance(body, bytes) else b"").decode("utf-8", "replace").lower()
        assert st >= 400 or "expired" in text or "invalid" in text or "again" in text, (p, st, text[:200])


def test_state_export_attachments_and_provider_pages(app):
    core, _, d = app
    core.store.upsert_session({"name": "web-01", "host": "192.0.2.1", "username": "ops"}, "S3cret-pw")
    st, snap = call(app, "GET", "/api/agent/state")
    assert st == 200 and isinstance(snap, (dict, list))
    st, doc = call(app, "GET", "/api/config/export")
    assert st == 200 and "web-01" in json.dumps(doc) and "S3cret-pw" not in json.dumps(doc)
    st, res = call(app, "GET", "/api/attachments")
    assert st == 200
    assert call(app, "DELETE", "/api/attachments/none", raw=True)[0] in (200, 400, 404)
    assert call(app, "POST", "/api/ai/browser", {"provider": "unknown", "action": "start"}, raw=True)[0] == 400
    st, res = call(app, "POST", "/api/pick", {"kind": "save", "name": "x.log"})
    assert st == 200 and res.get("typed")                       # no window: the user types the path


@pytest.mark.skipif(sys.platform != "darwin", reason="addresses of the Mac window")
def test_mac_window_addresses(app):
    core, _, d = app
    st, r = call(app, "POST", "/api/native/save?name=notes.txt", b"hello")
    assert st == 200 and Path(r["saved"]).read_bytes() == b"hello"
    st, r = call(app, "POST", "/api/native/fetch", {"path": "/api/config/export"})
    assert st == 200 and Path(r["saved"]).suffix == ".json"
    assert call(app, "POST", "/api/native/fetch", {"path": "/etc/passwd"}, raw=True)[0] >= 400
    assert call(app, "POST", "/api/native/reveal", {"path": "/etc/passwd"}, raw=True)[0] >= 400
    assert call(app, "POST", "/api/native/open_url", {"url": "https://example.net/"})[1]["opened"] == "https://example.net/"
    assert call(app, "POST", "/api/native/open_url", {"url": "file:///etc/passwd"}, raw=True)[0] >= 400
