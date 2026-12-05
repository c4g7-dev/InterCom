#!/usr/bin/env python3
"""Render Lattice Server's configuration from its templates.

    render.py --templates DIR --instance DIR [--dry-run]

Reads <instance>/settings.env (answers of the installer), <instance>/secrets.env (generated
secrets, mode 600) and <instance>/versions.env (pinned images), derives the URLs and switches
the templates use, and writes every generated file below <instance>. Generated files are
overwritten on every run; files meant for your own changes (homeserver.d/, config.local.yaml,
compose.override.yaml) are never touched.

Template syntax, deliberately small:
  ${NAME}          the value of NAME (upper case); an unknown NAME is an error
  #%if NAME        the following lines only if NAME is true (yes/true/1/on)
  #%if !NAME       ... only if NAME is false
  #%else / #%endif

Python 3.8+ standard library only.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import ipaddress
import json
import os
import re
import sys
from typing import Dict, List, Optional, Tuple

TRUE = {"yes", "true", "1", "on", "y"}

# (template, output, mode, condition). Outputs are relative to the instance directory.
OUTPUTS: List[Tuple[str, str, int, Optional[str]]] = [
    ("compose.yaml.tmpl", "compose.yaml", 0o644, None),
    ("traefik/traefik.yml.tmpl", "config/traefik/traefik.yml", 0o644, None),
    ("traefik/lattice.yml.tmpl", "config/traefik/dynamic/lattice.yml", 0o644, None),
    ("postgres/10-lattice.sh.tmpl", "config/postgres/initdb/10-lattice.sh", 0o755, None),
    ("synapse/homeserver.yaml.tmpl", "config/synapse/homeserver.yaml", 0o644, None),
    ("synapse/log.config.tmpl", "config/synapse/log.config", 0o644, None),
    ("synapse/lk-jwt-service.yaml.tmpl", "config/synapse/lk-jwt-service.yaml", 0o644, None),
    ("mas/config.yaml.tmpl", "config/mas/config.yaml", 0o644, None),
    ("livekit/livekit.yaml.tmpl", "config/livekit/livekit.yaml", 0o644, None),
    ("wellknown/default.conf.tmpl", "config/wellknown/default.conf", 0o644, None),
    ("wellknown/server.json.tmpl", "config/wellknown/matrix/server", 0o644, None),
    ("wellknown/client.json.tmpl", "config/wellknown/matrix/client", 0o644, None),
    ("wellknown/support.json.tmpl", "config/wellknown/matrix/support", 0o644, None),
    ("ntfy/server.yml.tmpl", "config/ntfy/server.yml", 0o644, "NTFY_ENABLED"),
    ("element/config.json.tmpl", "config/element/config.json", 0o644, "WEB_ENABLED"),
    ("ketesa/config.json.tmpl", "config/ketesa/config.json", 0o644, "ADMIN_UI_ENABLED"),
    ("draupnir/production.yaml.tmpl", "config/draupnir/production.yaml", 0o644, "DRAUPNIR_ENABLED"),
    ("coturn/turnserver.conf.tmpl", "config/coturn/turnserver.conf", 0o644, "COTURN_ENABLED"),
]

# Secret files below config/secrets/, written from secrets.env (the only place a secret is
# kept) and mounted into the containers as Compose secrets. A key ending in _B64 is decoded.
SECRET_FILES: List[Tuple[str, str]] = [
    ("postgres_password", "POSTGRES_PASSWORD"),
    ("synapse_db_password", "SYNAPSE_DB_PASSWORD"),
    ("mas_db_password", "MAS_DB_PASSWORD"),
    ("synapse_signing_key", "SYNAPSE_SIGNING_KEY"),
    ("synapse_macaroon", "SYNAPSE_MACAROON_SECRET"),
    ("synapse_form_secret", "SYNAPSE_FORM_SECRET"),
    ("mas_matrix_secret", "MAS_MATRIX_SECRET"),
    ("mas_encryption", "MAS_ENCRYPTION_SECRET"),
    ("mas_rsa_key", "MAS_RSA_KEY_B64"),
    ("mas_ec_key", "MAS_EC_KEY_B64"),
    ("mas_admin_client_secret", "MAS_ADMIN_CLIENT_SECRET"),
    ("livekit_secret", "LIVEKIT_API_SECRET"),
    ("turn_shared_secret", "TURN_SHARED_SECRET"),
]

# Files created once for the operator's own changes and never overwritten.
USER_FILES: List[Tuple[str, str]] = [
    ("config/synapse/homeserver.d/00-readme.yaml",
     "# Put your own Synapse settings into *.yaml files in this folder (this one too). They are\n"
     "# loaded after the generated homeserver.yaml, so a key set here wins. lattice-server never\n"
     "# changes this folder. Example:\n#max_upload_size: 2G\n{}\n"),
    ("config/mas/config.local.yaml",
     "# Your own Matrix Authentication Service settings, merged over the generated config.yaml.\n"
     "# Example: SMTP for password recovery\n"
     "#email:\n#  from: '\"Matrix\" <matrix@example.org>'\n#  transport: smtp\n#  mode: starttls\n"
     "#  hostname: smtp.example.org\n#  port: 587\n#  username: matrix@example.org\n#  password: ...\n"
     "#account:\n#  password_recovery_enabled: true\n{}\n"),
]

# The files each service reads at start. Their hash goes into a label of the service, so that
# `docker compose up` recreates the container when one of them changes (Compose itself only
# notices changes to compose.yaml). A path ending in / means everything below it.
CONFIG_DEPS: Dict[str, List[str]] = {
    "TRAEFIK": ["config/traefik/traefik.yml", "config/tls/"],
    "SYNAPSE": ["config/synapse/", "config/secrets/"],
    "MAS": ["config/mas/", "config/secrets/"],
    "LIVEKIT": ["config/livekit/", "config/secrets/livekit_secret"],
    "LK_JWT": ["config/synapse/lk-jwt-service.yaml", "config/secrets/livekit_secret"],
    "WELLKNOWN": ["config/wellknown/"],
    "NTFY": ["config/ntfy/"],
    "ELEMENT": ["config/element/"],
    "KETESA": ["config/ketesa/"],
    "DRAUPNIR": ["config/draupnir/"],
    "COTURN": ["config/coturn/", "config/secrets/turn_shared_secret"],
}

NAME_RE = re.compile(r"\$\{([A-Z][A-Z0-9_]*)\}")
ENV_LINE = re.compile(r"^([A-Z][A-Z0-9_]*)=(.*)$")


def read_env(path: str) -> Dict[str, str]:
    values: Dict[str, str] = {}
    if not os.path.exists(path):
        return values
    with open(path, encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            m = ENV_LINE.match(line)
            if not m:
                raise SystemExit(f"{path}: cannot read line: {line}")
            value = m.group(2)
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
                value = value[1:-1]
            values[m.group(1)] = value
    return values


def truthy(v: Optional[str]) -> bool:
    return (v or "").strip().lower() in TRUE


def yn(flag: bool) -> str:
    return "yes" if flag else "no"


def setdef(d: Dict[str, str], key: str, value: str) -> None:
    """Like dict.setdefault, but an empty value (KEY= in settings.env) also gets the default."""
    if not d.get(key, "").strip():
        d[key] = value


def derive(v: Dict[str, str]) -> Dict[str, str]:
    """Adds the values the templates use that follow from the settings."""
    d = dict(v)
    for key in ("DOMAIN", "MATRIX_HOST"):
        if not d.get(key):
            raise SystemExit(f"settings.env: {key} is not set")
    setdef(d, "HTTP_PORT", "80")
    setdef(d, "HTTPS_PORT", "443")
    port = d["HTTPS_PORT"]
    suffix = "" if port == "443" else f":{port}"
    d["HTTPS_SUFFIX"] = suffix
    d["MATRIX_URL"] = f"https://{d['MATRIX_HOST']}{suffix}"
    d["MAS_URL"] = f"{d['MATRIX_URL']}/auth/"
    d["LIVEKIT_PUBLIC_URL"] = f"wss://{d['MATRIX_HOST']}{suffix}/livekit-server"
    d["LK_JWT_PUBLIC_URL"] = f"{d['MATRIX_URL']}/livekit-jwt-service"
    d["FEDERATION_TARGET"] = f"{d['MATRIX_HOST']}:{port}"

    # Feature switches, normalised to yes/no so that #%if works on all of them
    for key in ("NTFY_ENABLED", "WEB_ENABLED", "ADMIN_UI_ENABLED", "DRAUPNIR_ENABLED", "COTURN_ENABLED",
                "HTTP3_ENABLED", "SERVE_APEX", "FEDERATION_ENABLED", "NTFY_PRIVATE", "RTC_ADVERTISE_STABLE"):
        d[key] = yn(truthy(d.get(key)))
    d["APEX_IS_MATRIX_HOST"] = yn(d["DOMAIN"] == d["MATRIX_HOST"])
    if d["APEX_IS_MATRIX_HOST"] == "yes":
        d["SERVE_APEX"] = "no"  # the matrix host already serves everything
    d["NTFY_URL"] = f"https://{d.get('NTFY_HOST', '')}{suffix}" if d["NTFY_ENABLED"] == "yes" else ""
    d["WEB_URL"] = f"https://{d.get('WEB_HOST', '')}{suffix}" if d["WEB_ENABLED"] == "yes" else ""
    setdef(d, "NTFY_HOST", "")
    setdef(d, "WEB_HOST", "")

    tls = d.get("TLS_MODE") or "letsencrypt"
    if tls not in ("letsencrypt", "selfsigned"):
        raise SystemExit(f"settings.env: TLS_MODE must be letsencrypt or selfsigned, not {tls}")
    d["TLS_LETSENCRYPT"] = yn(tls == "letsencrypt")
    d["TLS_SELFSIGNED"] = yn(tls == "selfsigned")
    d["ROUTER_TLS"] = "{certResolver: letsencrypt}" if tls == "letsencrypt" else "{}"
    d["ACME_EMAIL_SET"] = yn(bool(d.get("ACME_EMAIL")))
    setdef(d, "ACME_EMAIL", "")
    # In test mode the services must accept each other's self-signed certificates
    d["INSECURE_TLS"] = d["TLS_SELFSIGNED"]

    # Media (LiveKit): a fixed public address, or discovery over STUN
    node_ip = d.get("PUBLIC_IPV4", "").strip()
    d["PUBLIC_IPV4"] = node_ip
    d["LIVEKIT_NODE_IP_SET"] = yn(bool(node_ip))
    d["LIVEKIT_USE_EXTERNAL_IP"] = "false" if node_ip else "true"
    local_ip = d.get("LOCAL_IPV4", "").strip()
    # coturn behind NAT needs "public/private"
    d["COTURN_EXTERNAL_IP"] = f"{node_ip}/{local_ip}" if (local_ip and local_ip != node_ip) else node_ip

    # Internal network: fixed subnet, so that Traefik can have a fixed address that Synapse is
    # allowed to reach (push to our own ntfy) without trusting the whole range
    subnet = ipaddress.ip_network(d.get("LATTICE_SUBNET") or "172.31.250.0/24")
    d["LATTICE_SUBNET"] = str(subnet)
    hosts = list(subnet.hosts())
    d["TRAEFIK_IP"] = str(hosts[-1])
    setdef(d, "LATTICE_MTU", "1500")

    # Names Traefik answers to inside the internal network (no hairpin NAT needed)
    aliases = [d["MATRIX_HOST"]]
    if d["SERVE_APEX"] == "yes":
        aliases.append(d["DOMAIN"])
    if d["NTFY_ENABLED"] == "yes":
        aliases.append(d["NTFY_HOST"])
    if d["WEB_ENABLED"] == "yes":
        aliases.append(d["WEB_HOST"])
    d["TRAEFIK_ALIASES_YAML"] = "\n".join(f"          - {a}" for a in dict.fromkeys(aliases))

    # Router rules
    hosts_wellknown = [f"Host(`{d['MATRIX_HOST']}`)"]
    if d["SERVE_APEX"] == "yes":
        hosts_wellknown.append(f"Host(`{d['DOMAIN']}`)")
    d["WELLKNOWN_HOSTS_RULE"] = " || ".join(hosts_wellknown)

    # MatrixRTC transports. Lattice for Android needs the livekit transport with
    # livekit_service_url (it cannot use a transport with the SFU's URL alone); the stable
    # m.livekit entry is opt-in.
    legacy = {"type": "livekit", "livekit_service_url": d["LK_JWT_PUBLIC_URL"], "url": d["LIVEKIT_PUBLIC_URL"]}
    transports = [legacy]
    if d["RTC_ADVERTISE_STABLE"] == "yes":
        transports.insert(0, {"type": "m.livekit", "url": d["LIVEKIT_PUBLIC_URL"]})
    d["RTC_TRANSPORTS_JSON"] = json.dumps(transports)
    d["RTC_FOCI_JSON"] = json.dumps([{"type": "livekit", "livekit_service_url": d["LK_JWT_PUBLIC_URL"]}])

    # Calls: the share of the server's upload bandwidth Lattice clients may plan a screen share
    # with (all viewers together). Lattice reads it from .well-known/matrix/client.
    uplink = int(d.get("UPLINK_MBPS") or "100")
    budget = int(d.get("EGRESS_BUDGET_MBPS") or max(1, uplink * 8 // 10))
    d["UPLINK_MBPS"] = str(uplink)
    d["EGRESS_BUDGET_MBPS"] = str(budget)
    d["LATTICE_MEDIA_JSON"] = json.dumps({"server_egress_budget_mbps": budget})

    # Uploads
    mb = int(d.get("MAX_UPLOAD_MB") or "512")
    d["MAX_UPLOAD_MB"] = str(mb)
    setdef(d, "ADMIN_USER", "admin")
    d["ADMIN_MXID"] = f"@{d['ADMIN_USER']}:{d['DOMAIN']}"
    # A regular expression for the domain, escaped once more for a JSON string
    d["DOMAIN_REGEX"] = re.escape(d["DOMAIN"]).replace("\\", "\\\\")

    registration = d.get("REGISTRATION") or "token"
    if registration not in ("token", "open", "closed"):
        raise SystemExit("settings.env: REGISTRATION must be token, open or closed")
    d["REGISTRATION_ENABLED"] = "false" if registration == "closed" else "true"
    d["REGISTRATION_TOKEN_REQUIRED"] = "true" if registration == "token" else "false"

    setdef(d, "TURN_TLS_PORT", "5349")
    setdef(d, "TURN_UDP_PORT", "3478")
    setdef(d, "LIVEKIT_TCP_PORT", "7881")
    setdef(d, "LIVEKIT_UDP_PORT", "7882")
    setdef(d, "TURN_RELAY_START", "30000")
    setdef(d, "TURN_RELAY_END", "30199")
    start, end = int(d["TURN_RELAY_START"]), int(d["TURN_RELAY_END"])
    if not 1024 <= start <= end <= 65535:
        raise SystemExit("settings.env: TURN_RELAY_START..TURN_RELAY_END must be a range within 1024-65535")
    setdef(d, "COTURN_PORT", "3479")
    setdef(d, "COTURN_RELAY_START", "49160")
    setdef(d, "COTURN_RELAY_END", "49200")
    setdef(d, "COMPOSE_PROJECT", "lattice-server")
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", d["COMPOSE_PROJECT"]):
        raise SystemExit("settings.env: COMPOSE_PROJECT may hold lower-case letters, digits, - and _ only")
    setdef(d, "BIND_IP", "")
    d["BIND_PREFIX"] = f"{d['BIND_IP']}:" if d["BIND_IP"] else ""
    d["BIND_IP_SET"] = yn(bool(d["BIND_IP"]))
    d["HTTPS_INTERNAL_443"] = yn(d["HTTPS_PORT"] != "443")
    d["HTTPS_ENTRYPOINTS"] = "websecure, websecure-internal" if d["HTTPS_PORT"] != "443" else "websecure"
    return d


def render_text(text: str, values: Dict[str, str], where: str) -> str:
    out: List[str] = []
    stack: List[bool] = []  # whether each open block is active

    def active() -> bool:
        return all(stack)

    for n, line in enumerate(text.splitlines(keepends=True), 1):
        s = line.strip()
        if s.startswith("#%if "):
            name = s[5:].strip()
            neg = name.startswith("!")
            name = name.lstrip("!")
            if name not in values:
                raise SystemExit(f"{where}:{n}: unknown switch {name}")
            stack.append(truthy(values[name]) != neg)
            continue
        if s == "#%else":
            if not stack:
                raise SystemExit(f"{where}:{n}: #%else without #%if")
            stack[-1] = not stack[-1]
            continue
        if s == "#%endif":
            if not stack:
                raise SystemExit(f"{where}:{n}: #%endif without #%if")
            stack.pop()
            continue
        if not active():
            continue

        def sub(m: re.Match) -> str:
            name = m.group(1)
            if name not in values:
                raise SystemExit(f"{where}:{n}: unknown value ${{{name}}}")
            return values[name]

        out.append(NAME_RE.sub(sub, line))
    if stack:
        raise SystemExit(f"{where}: #%if without #%endif")
    return "".join(out)


def write(path: str, content: str, mode: int, dry_run: bool) -> bool:
    """Writes content if it changed; returns whether it changed."""
    old = None
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            old = f.read()
    if old == content:
        if not dry_run:
            os.chmod(path, mode)
        return False
    if not dry_run:
        os.makedirs(os.path.dirname(path), mode=0o755, exist_ok=True)
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(content)
        os.chmod(tmp, mode)
        os.replace(tmp, path)
    return True


def config_hashes(instance: str, rendered: Dict[str, str]) -> Dict[str, str]:
    """CONFIG_HASH_<SERVICE> for each service: the files on disk, overlaid with what this run
    renders (so that a dry run shows the same labels as the real run)."""
    files: Dict[str, bytes] = {}
    for top in ("config/traefik", "config/tls", "config/synapse", "config/mas", "config/livekit",
                "config/wellknown", "config/ntfy", "config/element", "config/ketesa", "config/draupnir",
                "config/coturn", "config/secrets"):
        for root, _dirs, names in os.walk(os.path.join(instance, top)):
            for n in names:
                if n.endswith(".tmp"):
                    continue
                path = os.path.join(root, n)
                try:
                    with open(path, "rb") as f:
                        files[os.path.relpath(path, instance)] = f.read()
                except OSError:
                    pass
    for rel, text in rendered.items():
        files[rel] = text.encode("utf-8")
    out = {}
    for svc, deps in CONFIG_DEPS.items():
        h = hashlib.sha256()
        for rel in sorted(files):
            if any(rel == d or (d.endswith("/") and rel.startswith(d)) for d in deps):
                h.update(rel.encode() + b"\0" + files[rel] + b"\0")
        out[f"CONFIG_HASH_{svc}"] = h.hexdigest()[:16]
    return out


def main(argv: List[str]) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--templates", required=True)
    p.add_argument("--instance", required=True)
    p.add_argument("--dry-run", action="store_true", help="show what would change, write nothing")
    p.add_argument("--print-value", metavar="NAME", help="print one derived value and exit")
    args = p.parse_args(argv)

    values: Dict[str, str] = {}
    for name in ("versions.env", "settings.env", "secrets.env"):
        values.update(read_env(os.path.join(args.instance, name)))
    values = derive(values)
    if args.print_value:
        print(values.get(args.print_value, ""))
        return 0

    changed = []
    rendered: Dict[str, str] = {}
    for output, content in USER_FILES:
        path = os.path.join(args.instance, output)
        if not os.path.exists(path):
            rendered[output] = content
            write(path, content, 0o644, args.dry_run)
            changed.append(output + " (created for your own settings)")
    for name, key in SECRET_FILES:
        if not values.get(key):
            raise SystemExit(f"secrets.env: {key} is missing (run `lattice-server install` to generate it)")
        content = values[key]
        if key.endswith("_B64"):
            content = base64.b64decode(content).decode("ascii")
        elif not content.endswith("\n") and name == "synapse_signing_key":
            content += "\n"
        # Readable inside the containers (they run as different users); the instance directory
        # itself is 0700, so nobody else on the host can reach these files.
        rendered[f"config/secrets/{name}"] = content
        if write(os.path.join(args.instance, "config", "secrets", name), content, 0o644, args.dry_run):
            changed.append(f"config/secrets/{name}")
    # compose.yaml last: it carries the hashes of the other files
    for template, output, mode, condition in OUTPUTS[1:] + OUTPUTS[:1]:
        if condition and not truthy(values.get(condition)):
            continue
        if output == "compose.yaml":
            values.update(config_hashes(args.instance, rendered))
        src = os.path.join(args.templates, template)
        with open(src, encoding="utf-8") as f:
            text = render_text(f.read(), values, template)
        rendered[output] = text
        if write(os.path.join(args.instance, output), text, mode, args.dry_run):
            changed.append(output)
    for c in changed:
        print(("would write " if args.dry_run else "wrote ") + c)
    if not changed:
        print("configuration unchanged")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
