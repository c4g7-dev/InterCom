#!/usr/bin/env python3
"""Pinned upstream images of Lattice Server: look up, verify and bump.

Lattice Server runs the official upstream images only. Every image is pinned to an exact
version in a versions file (``server/versions.env`` for new installs, ``<instance>/versions.env``
for a running server). This tool:

  check   compares each pin with the newest stable upstream release and prints what would
          change, with links to the release notes. Exit status 0: all current, 10: updates
          available, 2: a lookup failed.
  bump    writes the newest versions into the file (after checking that each new image tag
          exists in its registry) and prints a diff. Major versions only with --allow-major.
  verify  checks that every pinned tag exists in its registry.

Python 3.8+ standard library only. GitHub's API allows 60 anonymous requests an hour; set
GITHUB_TOKEN for more.
"""

from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Tuple

USER_AGENT = "lattice-server-versions/1"
TIMEOUT = 20


@dataclass
class Component:
    key: str  # variable name in versions.env, e.g. SYNAPSE_IMAGE
    name: str  # human name
    image: str  # registry/repository without tag
    source: str  # "github:owner/repo" or "dockerhub:namespace/repo"
    # turns an upstream release tag into the image tag (and back for comparison)
    to_image_tag: Callable[[str], str]
    # regular expression an upstream tag must match to count as a stable release
    tag_re: str
    notes: str  # release notes URL, {tag} and {version} are filled in
    major_note: str = ""  # what a major upgrade needs
    hold_major: bool = True  # never cross a major version without --allow-major
    # How many leading version numbers a patch-level update keeps (--patch-only, used by the
    # automatic updates): 2 = same major.minor. PostgreSQL's x.y releases are its bug-fix
    # releases within major x, so 1 there.
    patch_parts: int = 2


def _same(tag: str) -> str:
    return tag


def _strip_v(tag: str) -> str:
    return tag[1:] if tag.startswith("v") else tag


def _coturn(tag: str) -> str:
    # GitHub releases of the image are tagged docker/4.19.2-r0; the image tag is 4.19.2-r0
    return tag.split("/", 1)[1] if tag.startswith("docker/") else tag


COMPONENTS: List[Component] = [
    Component("TRAEFIK_IMAGE", "Traefik", "docker.io/library/traefik", "github:traefik/traefik",
              _same, r"^v\d+\.\d+\.\d+$", "https://github.com/traefik/traefik/releases/tag/{tag}",
              "https://doc.traefik.io/traefik/migrate/v3/"),
    Component("POSTGRES_IMAGE", "PostgreSQL", "docker.io/library/postgres", "dockerhub:library/postgres",
              _same, r"^\d+\.\d+-alpine$", "https://www.postgresql.org/docs/release/{version}/",
              "a new PostgreSQL major needs a dump and restore: see server/README.md, Updating",
              patch_parts=1),
    Component("SYNAPSE_IMAGE", "Synapse", "ghcr.io/element-hq/synapse", "github:element-hq/synapse",
              _same, r"^v\d+\.\d+\.\d+$", "https://github.com/element-hq/synapse/releases/tag/{tag}",
              "https://element-hq.github.io/synapse/latest/upgrade.html"),
    Component("MAS_IMAGE", "Matrix Authentication Service", "ghcr.io/element-hq/matrix-authentication-service",
              "github:element-hq/matrix-authentication-service", _strip_v, r"^v\d+\.\d+\.\d+$",
              "https://github.com/element-hq/matrix-authentication-service/releases/tag/{tag}"),
    Component("LIVEKIT_IMAGE", "LiveKit SFU", "docker.io/livekit/livekit-server", "github:livekit/livekit",
              _same, r"^v\d+\.\d+\.\d+$", "https://github.com/livekit/livekit/releases/tag/{tag}"),
    Component("LK_JWT_IMAGE", "MatrixRTC Authorization Service (lk-jwt-service)",
              "ghcr.io/element-hq/lk-jwt-service", "github:element-hq/lk-jwt-service", _strip_v,
              r"^v\d+\.\d+\.\d+$", "https://github.com/element-hq/lk-jwt-service/releases/tag/{tag}",
              "https://github.com/element-hq/lk-jwt-service/blob/main/docs/deployment.md#upgrading-an-existing-deployment"),
    Component("NTFY_IMAGE", "ntfy", "docker.io/binwiederhier/ntfy", "github:binwiederhier/ntfy",
              _same, r"^v\d+\.\d+\.\d+$", "https://github.com/binwiederhier/ntfy/releases/tag/{tag}"),
    Component("NGINX_IMAGE", "nginx (well-known files)", "docker.io/library/nginx", "dockerhub:library/nginx",
              _same, r"^\d+\.\d+\.\d+-alpine$", "https://nginx.org/en/CHANGES"),
    Component("ELEMENT_WEB_IMAGE", "Element Web (optional)", "docker.io/vectorim/element-web",
              "github:element-hq/element-web", _same, r"^v\d+\.\d+\.\d+$",
              "https://github.com/element-hq/element-web/releases/tag/{tag}"),
    Component("KETESA_IMAGE", "Ketesa admin UI (optional)", "ghcr.io/etkecc/ketesa", "github:etkecc/ketesa",
              _same, r"^v\d+\.\d+\.\d+$", "https://github.com/etkecc/ketesa/releases/tag/{tag}"),
    Component("DRAUPNIR_IMAGE", "Draupnir (optional)", "ghcr.io/the-draupnir-project/draupnir",
              "github:the-draupnir-project/Draupnir", _same, r"^v\d+\.\d+\.\d+$",
              "https://github.com/the-draupnir-project/Draupnir/releases/tag/{tag}"),
    Component("COTURN_IMAGE", "coturn (optional)", "docker.io/coturn/coturn", "github:coturn/coturn",
              _coturn, r"^docker/\d+\.\d+\.\d+-r\d+$", "https://github.com/coturn/coturn/releases/tag/{tag}"),
]


# --------------------------------------------------------------------------------------------
# HTTP helpers

def _request(url: str, headers: Optional[Dict[str, str]] = None, method: str = "GET"):
    req = urllib.request.Request(url, method=method, headers={"User-Agent": USER_AGENT, **(headers or {})})
    return urllib.request.urlopen(req, timeout=TIMEOUT)


def _get_json(url: str, headers: Optional[Dict[str, str]] = None):
    with _request(url, headers) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _github_headers() -> Dict[str, str]:
    headers = {"Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = "Bearer " + token
    return headers


# --------------------------------------------------------------------------------------------
# Version parsing

def numeric(version: str) -> Tuple[int, ...]:
    """The numbers of a version, for ordering: 'v1.13.11' -> (1, 13, 11), '18.7-alpine' -> (18, 7)."""
    core = re.sub(r"^(docker/)?v?", "", version)
    nums = re.findall(r"\d+", core.split("-alpine")[0])
    return tuple(int(n) for n in nums)


def major(version: str) -> Tuple[int, ...]:
    """The part of a version whose change is a major upgrade: 0.x counts its minor too."""
    nums = numeric(version)
    if not nums:
        return ()
    return nums[:2] if nums[0] == 0 else nums[:1]


# --------------------------------------------------------------------------------------------
# Upstream lookups

def latest_github(repo: str, tag_re: str, current: str, allow_major: bool,
                  patch_parts: Optional[int] = None) -> Tuple[str, Optional[str]]:
    """Newest stable release tag (not a pre-release or draft) on GitHub, and the newest across majors."""
    releases = _get_json(f"https://api.github.com/repos/{repo}/releases?per_page=50", _github_headers())
    tags = [r["tag_name"] for r in releases
            if not r.get("draft") and not r.get("prerelease") and re.match(tag_re, r["tag_name"])]
    if not tags:
        raise RuntimeError(f"no stable release found for {repo}")
    return _pick(tags, current, allow_major, patch_parts)


def latest_dockerhub(repo: str, tag_re: str, current: str, allow_major: bool,
                     patch_parts: Optional[int] = None) -> Tuple[str, Optional[str]]:
    """Newest tag on Docker Hub matching tag_re (Docker Hub has no notion of a release)."""
    tags: List[str] = []
    url: Optional[str] = f"https://hub.docker.com/v2/repositories/{repo}/tags?page_size=100&ordering=last_updated"
    pages = 0
    while url and pages < 5:
        data = _get_json(url)
        tags.extend(t["name"] for t in data.get("results", []) if re.match(tag_re, t["name"]))
        url = data.get("next")
        pages += 1
    if not tags:
        raise RuntimeError(f"no tag matching {tag_re} on Docker Hub for {repo}")
    return _pick(tags, current, allow_major, patch_parts)


def _pick(tags: List[str], current: str, allow_major: bool,
          patch_parts: Optional[int] = None) -> Tuple[str, Optional[str]]:
    """The newest tag within the current major (or overall with allow_major, or within the
    current patch series with patch_parts), and the overall newest."""
    newest_overall = max(tags, key=numeric)
    if patch_parts:
        series = numeric(current)[:patch_parts]
        same_series = [t for t in tags if numeric(t)[:patch_parts] == series]
        return (max(same_series, key=numeric) if same_series else current), newest_overall
    same_major = [t for t in tags if major(t) == major(current)]
    if allow_major or not same_major:
        return newest_overall, newest_overall
    return max(same_major, key=numeric), newest_overall


def upstream_latest(c: Component, current_image_tag: str, allow_major: bool,
                    patch_only: bool = False) -> Tuple[str, str, Optional[str]]:
    """Returns (upstream tag, image tag, newest image tag across majors)."""
    kind, repo = c.source.split(":", 1)
    parts = c.patch_parts if patch_only else None
    # compare in upstream-tag terms
    current_upstream = current_image_tag
    if kind == "github":
        if c.to_image_tag is _strip_v and not current_image_tag.startswith("v"):
            current_upstream = "v" + current_image_tag
        if c.to_image_tag is _coturn:
            current_upstream = "docker/" + current_image_tag
        tag, overall = latest_github(repo, c.tag_re, current_upstream, allow_major, parts)
    else:
        tag, overall = latest_dockerhub(repo, c.tag_re, current_upstream, allow_major, parts)
    return tag, c.to_image_tag(tag), (c.to_image_tag(overall) if overall else None)


# --------------------------------------------------------------------------------------------
# Registry checks (anonymous pull tokens, Docker Registry HTTP API v2)

MANIFEST_ACCEPT = ", ".join([
    "application/vnd.oci.image.index.v1+json",
    "application/vnd.docker.distribution.manifest.list.v2+json",
    "application/vnd.oci.image.manifest.v1+json",
    "application/vnd.docker.distribution.manifest.v2+json",
])


def image_exists(image: str, tag: str) -> Tuple[bool, str]:
    """Whether image:tag exists in its registry; returns (exists, digest or reason)."""
    registry, repo = image.split("/", 1)
    try:
        if registry == "docker.io":
            token = _get_json("https://auth.docker.io/token?service=registry.docker.io"
                              f"&scope=repository:{repo}:pull")["token"]
            base = "https://registry-1.docker.io"
        elif registry == "ghcr.io":
            token = _get_json(f"https://ghcr.io/token?scope=repository:{repo}:pull")["token"]
            base = "https://ghcr.io"
        else:
            return False, f"unknown registry {registry}"
        with _request(f"{base}/v2/{repo}/manifests/{tag}", method="HEAD",
                      headers={"Authorization": "Bearer " + token, "Accept": MANIFEST_ACCEPT}) as resp:
            return True, resp.headers.get("Docker-Content-Digest", "")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return False, "not found"
        return False, f"HTTP {e.code}"
    except (urllib.error.URLError, OSError, KeyError, ValueError) as e:
        return False, str(e)


# --------------------------------------------------------------------------------------------
# versions.env handling

LINE_RE = re.compile(r"^([A-Z][A-Z0-9_]*)=(\S+)\s*$")


def read_pins(path: str) -> Dict[str, str]:
    pins: Dict[str, str] = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            m = LINE_RE.match(line.strip())
            if m:
                pins[m.group(1)] = m.group(2)
    return pins


def split_ref(ref: str) -> Tuple[str, str]:
    image, _, tag = ref.rpartition(":")
    return image, tag


def write_pins(path: str, changes: Dict[str, str]) -> Tuple[str, str]:
    with open(path, encoding="utf-8") as f:
        before = f.read()
    lines = []
    for line in before.splitlines(keepends=True):
        m = LINE_RE.match(line.strip())
        if m and m.group(1) in changes:
            line = f"{m.group(1)}={changes[m.group(1)]}\n"
        lines.append(line)
    after = "".join(lines)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(after)
    os.replace(tmp, path)
    return before, after


# --------------------------------------------------------------------------------------------
# Commands

def survey(path: str, allow_major: bool, only: Optional[List[str]], patch_only: bool = False):
    pins = read_pins(path)
    rows = []
    failed = False
    for c in COMPONENTS:
        if c.key not in pins or (only and c.key not in only):
            continue
        image, current = split_ref(pins[c.key])
        if image != c.image:
            rows.append((c, current, None, None, f"pinned image {image} is not the upstream {c.image}"))
            failed = True
            continue
        try:
            up_tag, new_tag, overall = upstream_latest(c, current, allow_major, patch_only)
        except (urllib.error.URLError, OSError, RuntimeError, ValueError, KeyError) as e:
            rows.append((c, current, None, None, f"lookup failed: {e}"))
            failed = True
            continue
        note = ""
        if patch_only:
            if overall and numeric(overall) > numeric(new_tag):
                note = f"newer release {overall} is not a patch update (lattice-server update)"
        elif overall and overall != new_tag and numeric(overall) > numeric(new_tag) \
                and major(overall) != major(new_tag):
            note = f"new major {overall} available (--allow-major; {c.major_note or 'read its release notes'})"
        if numeric(new_tag) < numeric(current):
            new_tag = current  # never go backwards (a pin newer than the newest release)
        rows.append((c, current, new_tag, up_tag, note))
    return rows, failed


def notes_url(c: Component, up_tag: str) -> str:
    version = ".".join(str(n) for n in numeric(up_tag))
    return c.notes.format(tag=up_tag, version=version)


def print_rows(rows, as_json: bool) -> int:
    updates = 0
    out = []
    for c, current, new, up_tag, note in rows:
        changed = bool(new) and new != current
        updates += changed
        out.append({"key": c.key, "name": c.name, "current": current, "latest": new or "",
                    "update": changed, "notes": notes_url(c, up_tag) if (changed and up_tag) else "",
                    "remark": note})
    if as_json:
        print(json.dumps(out, indent=2))
        return updates
    width = max((len(r["name"]) for r in out), default=10)
    for r in out:
        if r["update"]:
            print(f"  {r['name']:<{width}}  {r['current']} -> {r['latest']}   {r['notes']}")
        elif r["latest"]:
            print(f"  {r['name']:<{width}}  {r['current']} (current)")
        else:
            print(f"  {r['name']:<{width}}  {r['current']} (?)")
        if r["remark"]:
            print(f"  {'':<{width}}  note: {r['remark']}")
    return updates


def cmd_check(args) -> int:
    rows, failed = survey(args.file, args.allow_major, args.only, args.patch_only)
    updates = print_rows(rows, args.json)
    if not args.json:
        print()
        print(f"{updates} update(s) available." if updates else "Everything is on its newest release.")
    if failed:
        return 2
    return 10 if updates else 0


def cmd_bump(args) -> int:
    rows, failed = survey(args.file, args.allow_major, args.only, args.patch_only)
    changes: Dict[str, str] = {}
    pins = read_pins(args.file)
    for c, current, new, up_tag, note in rows:
        if not new or new == current:
            continue
        image, _ = split_ref(pins[c.key])
        ok, info = image_exists(image, new)
        if not ok:
            print(f"  skip {c.name} {new}: image {image}:{new} {info} (released, not yet published?)")
            continue
        changes[c.key] = f"{image}:{new}"
        print(f"  {c.name}: {current} -> {new}   {notes_url(c, up_tag)}")
        if note:
            print(f"      note: {note}")
    if not changes:
        print("Nothing to bump." if not failed else "Nothing bumped (some lookups failed).")
        return 2 if failed else 0
    if args.dry_run:
        print("\n(dry run: file unchanged)")
        return 10
    before, after = write_pins(args.file, changes)
    print()
    sys.stdout.writelines(difflib.unified_diff(before.splitlines(keepends=True), after.splitlines(keepends=True),
                                               fromfile=args.file + " (before)", tofile=args.file))
    return 2 if failed else 10


def cmd_verify(args) -> int:
    pins = read_pins(args.file)
    bad = 0
    known = {c.key for c in COMPONENTS}
    for key, ref in pins.items():
        if not key.endswith("_IMAGE"):
            continue
        image, tag = split_ref(ref)
        if tag in ("", "latest") or not tag:
            print(f"  FAIL {key}: {ref} is not pinned to a version")
            bad += 1
            continue
        ok, info = image_exists(image, tag)
        print(f"  {'ok  ' if ok else 'FAIL'} {ref}  {info if ok else '(' + info + ')'}"
              + ("" if key in known else "  [not managed by this tool]"))
        bad += not ok
    return 1 if bad else 0


def main(argv: List[str]) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("check", "bump", "verify"):
        sp = sub.add_parser(name)
        sp.add_argument("--file", required=True, help="versions file (KEY=registry/repo:tag lines)")
        if name != "verify":
            sp.add_argument("--allow-major", action="store_true", help="also cross major versions")
            sp.add_argument("--only", type=lambda s: s.split(","), help="comma-separated keys, e.g. SYNAPSE_IMAGE")
            sp.add_argument("--patch-only", action="store_true",
                            help="only patch-level updates (same major.minor; for PostgreSQL the same major)")
        if name == "check":
            sp.add_argument("--json", action="store_true")
        if name == "bump":
            sp.add_argument("--dry-run", action="store_true")
    args = p.parse_args(argv)
    return {"check": cmd_check, "bump": cmd_bump, "verify": cmd_verify}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
