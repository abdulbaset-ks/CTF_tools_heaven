#!/usr/bin/env python3
"""Verify every link in the README and CONTRIBUTING files.

GitHub repositories are checked in batches through the GitHub GraphQL API, so
the `gh` CLI must be installed and authenticated. Each repository is reported as
MISSING, ARCHIVED, RENAMED (the link redirects to a new name), or ok. Other
links are fetched over HTTP. In-page anchors are checked against the headings.

Usage:  python3 tools/check_links.py [files...]
Exit status is 1 if a link is missing, archived, or unreachable.
Sites that block automated requests (HTTP 403) are reported as warnings to check by hand.
"""
import json
import re
import ssl
import subprocess
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_FILES = ["README.md", "CONTRIBUTING.md"]
GH_REPO = re.compile(r"https?://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?=[/#?)\s]|$)")
URL = re.compile(r"https?://[^\s)\]\"'<>]+")
UA = {"User-Agent": "Mozilla/5.0 (link-check)"}
CTX = ssl.create_default_context()


def slugify(heading):
    """GitHub's heading-to-anchor rule: lowercase, drop punctuation, spaces to hyphens."""
    text = heading.strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def check_github(repos):
    results = {}
    for start in range(0, len(repos), 40):
        chunk = repos[start:start + 40]
        parts = [
            f'r{i}: repository(owner:"{o}", name:"{r}") {{ nameWithOwner isArchived }}'
            for i, (o, r) in enumerate(chunk)
        ]
        query = "query { " + " ".join(parts) + " }"
        out = subprocess.run(["gh", "api", "graphql", "-f", f"query={query}"],
                             capture_output=True, text=True)
        try:
            data = json.loads(out.stdout).get("data") or {}
        except (json.JSONDecodeError, AttributeError):
            data = {}
        if not data:
            sys.exit(f"GitHub API call failed; is `gh` installed and logged in?\n{out.stderr.strip()}")
        for i, (o, r) in enumerate(chunk):
            info = data.get(f"r{i}")
            key = f"{o}/{r}"
            if not info:
                results[key] = "MISSING"
            elif info["isArchived"]:
                results[key] = "ARCHIVED"
            elif info["nameWithOwner"].lower() != key.lower():
                results[key] = f"RENAMED to {info['nameWithOwner']}"
            else:
                results[key] = "ok"
    return results


def check_http(url):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=25, context=CTX) as resp:
            return resp.status, None
    except urllib.error.HTTPError as err:
        return err.code, None
    except Exception as err:  # DNS failure, timeout, TLS error
        return None, type(err).__name__


def main(argv):
    files = [ROOT / f for f in (argv or DEFAULT_FILES)]
    failures, warnings = [], []
    repos, urls, anchors_by_file = [], set(), {}
    for path in files:
        text = path.read_text(encoding="utf-8")
        anchors_by_file[path] = {slugify(m.group(2)) for m in re.finditer(r"^(#+)\s+(.*)$", text, re.M)}
        for m in GH_REPO.finditer(text):
            key = (m.group(1), m.group(2).rstrip("."))
            if key not in repos:
                repos.append(key)
        for u in URL.findall(text):
            if not GH_REPO.match(u):
                urls.add(u.rstrip(".,;:"))

    gh_status = check_github(repos)
    for key, status in gh_status.items():
        if status != "ok":
            (failures if status in ("MISSING", "ARCHIVED") else warnings).append(f"github {key}: {status}")

    with ThreadPoolExecutor(max_workers=12) as pool:
        for url, (code, err) in zip(sorted(urls), pool.map(check_http, sorted(urls))):
            if err or code is None:
                failures.append(f"{url}: unreachable ({err})")
            elif code == 403:
                warnings.append(f"{url}: HTTP 403 (site blocks automated checks; verify by hand)")
            elif code >= 400:
                failures.append(f"{url}: HTTP {code}")

    for path, text in ((p, p.read_text(encoding="utf-8")) for p in files):
        for m in re.finditer(r"\]\(#([^)]+)\)", text):
            if m.group(1) not in anchors_by_file[path]:
                failures.append(f"{path.name}: broken in-page anchor #{m.group(1)}")

    print(f"GitHub repos checked: {len(repos)}  |  other URLs checked: {len(urls)}")
    for line in warnings:
        print("WARN ", line)
    for line in failures:
        print("FAIL ", line)
    if not failures:
        print("OK: no missing, archived, or unreachable links.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
