#!/usr/bin/env python3
"""Zero-dependency deduplication and live HTTP/GitHub link verifier for NEXUM."""

from __future__ import annotations

import argparse
import concurrent.futures
import pathlib
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

README_PATH = pathlib.Path(__file__).resolve().parent.parent / "Readme.md"
ENTRY_RE = re.compile(r"^(?:\s*-\s+|\|\s+)\*\*\[([^\]]+)\]\((https?://[^\)]+)\)\*\*")


def canonical_url(url: str) -> str:
    """Normalize URL for duplicate detection."""
    parsed = urllib.parse.urlsplit(url.strip())
    host = parsed.netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    path = parsed.path.rstrip("/")
    return f"{host}{path}".lower()


def extract_entries(lines: list[str]) -> list[tuple[int, str, str]]:
    """Return list of (line_number, name, url) for all catalog entries."""
    entries: list[tuple[int, str, str]] = []
    for idx, line in enumerate(lines, start=1):
        m = ENTRY_RE.match(line)
        if m:
            entries.append((idx, m.group(1).strip(), m.group(2).strip()))
    return entries


def check_url_live(url: str, timeout: int = 12) -> tuple[str, int | str]:
    """Return (url, status_code_or_error). Uses HEAD with GET fallback."""
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; NEXUM-LinkChecker/1.0)",
        "Accept": "text/html,application/json,*/*",
    }
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return (url, resp.status)
        except urllib.error.HTTPError as e:
            if e.code in (405, 403, 429) and method == "HEAD":
                continue
            return (url, e.code)
        except Exception as exc:
            if method == "HEAD":
                continue
            return (url, str(exc))
    return (url, "UNKNOWN_ERROR")


def get_changed_urls(readme_path: pathlib.Path) -> set[str]:
    """Get URLs added in working tree / HEAD diff if --only-new is used."""
    try:
        diff = subprocess.check_output(
            ["git", "diff", "HEAD", "--", str(readme_path)],
            stderr=subprocess.DEVNULL,
            text=True,
            encoding="utf-8",
        )
    except Exception:
        return set()
    urls: set[str] = set()
    for line in diff.splitlines():
        if line.startswith("+") and not line.startswith("+++"):
            m = ENTRY_RE.match(line[1:])
            if m:
                urls.add(m.group(2).strip())
    return urls


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify NEXUM registry duplicates and live URLs.")
    parser.add_argument("--dedup-only", action="store_true", help="Only run duplicate checks (skip HTTP).")
    parser.add_argument("--only-new", action="store_true", help="HTTP-check only newly added URLs in git diff.")
    parser.add_argument("--workers", type=int, default=24, help="Concurrent HTTP workers.")
    args = parser.parse_args()

    lines = README_PATH.read_text(encoding="utf-8").splitlines()
    entries = extract_entries(lines)

    changed_urls = get_changed_urls(README_PATH)
    changed_canon = {canonical_url(u) for u in changed_urls}

    seen_urls: dict[str, tuple[int, str]] = {}
    seen_name_url: set[tuple[str, str]] = set()
    dup_new_urls: list[tuple[int, str, str, int]] = []
    dup_name_url: list[tuple[int, str, str]] = []
    for ln, name, url in entries:
        canon = canonical_url(url)
        key = (name.lower(), canon)
        if key in seen_name_url:
            dup_name_url.append((ln, name, url))
        seen_name_url.add(key)

        if canon in seen_urls:
            first_ln, _ = seen_urls[canon]
            if canon in changed_canon or not args.only_new:
                dup_new_urls.append((ln, name, url, first_ln))
        else:
            seen_urls[canon] = (ln, name)

    dead_urls: list[tuple[str, int | str]] = []
    checked_count = 0

    if not args.dedup_only:
        if args.only_new:
            target_urls = sorted(changed_urls)
        else:
            target_urls = sorted({url for _, _, url in entries})

        checked_count = len(target_urls)
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            for url, status in pool.map(check_url_live, target_urls):
                # 404, 410, 5xx, or network/DNS errors are dead
                if isinstance(status, str) or status == 404 or status == 410 or status >= 500:
                    dead_urls.append((url, status))

    print("=== NEXUM Link & Deduplication Report ===")
    print(f"Total entries scanned : {len(entries)}")
    print(f"Duplicate URLs        : {len(dup_new_urls)}")
    print(f"Duplicate Name+URL    : {len(dup_name_url)}")
    if not args.dedup_only:
        print(f"Live URLs checked     : {checked_count}")
        print(f"Dead/404 URLs         : {len(dead_urls)}")

    if dup_new_urls:
        print("\nDuplicate URLs found:")
        for ln, name, url, first_ln in dup_new_urls[:20]:
            print(f"  Line {ln} ({name}): {url} (duplicates line {first_ln})")

    if dup_name_url:
        print("\nDuplicate Name+URL entries found:")
        for ln, name, url in dup_name_url[:20]:
            print(f"  Line {ln} ({name}): {url}")

    if dead_urls:
        print("\nDead/404 URLs found:")
        for url, status in dead_urls[:30]:
            print(f"  [{status}] {url}")

    if dup_new_urls or dup_name_url or dead_urls:
        return 1

    print("\nPASSED: 0 duplicate URLs and 0 dead/404 URLs.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
