"""Lattice Server: accounts and registration tokens through MAS's admin API.

lattice-server runs this inside the Synapse container (which has Python and sits on the
internal network next to MAS) as `python -c <this file>`, and sends the request as JSON on
standard input. Passwords therefore never appear on a command line, where `ps` would show them.

Input:  {"client_id", "client_secret", "token_url", "api", "action", ...}
  action "user":     username, password (optional), admin (bool), displayname (optional)
  action "password": username, password
  action "token":    token, usage_limit (optional), expires_at (optional, RFC 3339)
Output: one JSON object on standard output; exit status 1 with {"error": ...} on failure.

Python 3.8+ standard library only.
"""

import base64
import json
import sys
import urllib.error
import urllib.parse
import urllib.request


def call(method, url, token=None, body=None, form=None, basic=None):
    headers = {"Accept": "application/json"}
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
    if form is not None:
        data = urllib.parse.urlencode(form).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if token:
        headers["Authorization"] = "Bearer " + token
    if basic:
        headers["Authorization"] = "Basic " + base64.b64encode(":".join(basic).encode()).decode()
    req = urllib.request.Request(url, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read()
            return resp.status, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as e:
        raw = e.read()
        try:
            return e.code, json.loads(raw)
        except ValueError:
            return e.code, {"raw": raw.decode("utf-8", "replace")[:300]}


def fail(message):
    print(json.dumps({"error": message}))
    sys.exit(1)


def main():
    req = json.load(sys.stdin)
    status, tok = call("POST", req["token_url"], basic=(req["client_id"], req["client_secret"]),
                       form={"grant_type": "client_credentials", "scope": "urn:mas:admin"})
    if status != 200 or "access_token" not in tok:
        fail(f"admin token: HTTP {status} {tok}")
    token = tok["access_token"]
    api = req["api"].rstrip("/") + "/api/admin/v1"
    action = req["action"]

    if action in ("user", "password"):
        name = req["username"]
        status, found = call("GET", f"{api}/users/by-username/{urllib.parse.quote(name, safe='')}", token)
        created = False
        if status == 200:
            user_id = found["data"]["id"]
        elif status == 404 and action == "user":
            body = {"username": name}
            if req.get("displayname"):
                body["displayname"] = req["displayname"]
            status, made = call("POST", f"{api}/users", token, body)
            if status not in (200, 201):
                fail(f"create @{name}: HTTP {status} {made}")
            user_id = made["data"]["id"]
            created = True
        else:
            fail(f"look up @{name}: HTTP {status} {found}")
        if req.get("password") and (created or action == "password" or req.get("reset_password")):
            status, out = call("POST", f"{api}/users/{user_id}/set-password", token,
                               {"password": req["password"], "skip_password_check": True})
            if status not in (200, 204):
                fail(f"set password of @{name}: HTTP {status} {out}")
        if action == "user" and req.get("admin") is not None:
            status, out = call("POST", f"{api}/users/{user_id}/set-admin", token, {"admin": bool(req["admin"])})
            if status not in (200, 204):
                fail(f"set admin of @{name}: HTTP {status} {out}")
        print(json.dumps({"user_id": user_id, "created": created}))
        return

    if action == "token":
        body = {"token": req["token"]}
        if req.get("usage_limit") is not None:
            body["usage_limit"] = int(req["usage_limit"])
        if req.get("expires_at"):
            body["expires_at"] = req["expires_at"]
        status, out = call("POST", f"{api}/user-registration-tokens", token, body)
        if status not in (200, 201):
            fail(f"registration token: HTTP {status} {out}")
        print(json.dumps({"token_id": out["data"]["id"]}))
        return

    fail(f"unknown action {action}")


main()
