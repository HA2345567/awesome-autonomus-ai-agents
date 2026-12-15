#!/usr/bin/env python3
"""Zero-dependency registry validator for NEXUM (Readme.md)."""

from __future__ import annotations

import pathlib
import re
import sys

README_PATH = pathlib.Path(__file__).resolve().parent.parent / "Readme.md"
MIN_EXPECTED_ENTRIES = 1200


def github_slug(heading: str) -> str:
    """Convert a Markdown heading to its GitHub anchor slug."""
    s = heading.strip().lower()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"\s", "-", s)
    return s


def validate_readme(path: pathlib.Path) -> int:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()

    # 1. Count catalog entries (bullet entries + table rows)
    bullet_entries = [
        (i + 1, line)
        for i, line in enumerate(lines)
        if re.match(r"^\s*-\s+\*\*\[.+?\]\(.+?\)", line)
    ]
    table_rows = [
        (i + 1, line)
        for i, line in enumerate(lines)
        if re.match(r"^\|\s+\*\*\[.+?\]\(.+?\)", line)
    ]
    total_entries = len(bullet_entries) + len(table_rows)

    # 2. Check internal anchor links against heading slugs
    headings = re.findall(r"^#{1,6}\s+(.+)$", text, re.M)
    slugs: set[str] = set()
    counts: dict[str, int] = {}
    for h in headings:
        base = github_slug(h)
        idx = counts.get(base, 0)
        counts[base] = idx + 1
        slugs.add(base if idx == 0 else f"{base}-{idx}")

    anchors = sorted(set(re.findall(r"\]\(#([^\)]+)\)", text)))
    broken_anchors = [a for a in anchors if a not in slugs]

    # 3. Check for unclosed markdown links outside fenced code blocks
    unclosed_links: list[tuple[int, str]] = []
    in_fence = False
    for i, line in enumerate(lines, start=1):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        # Detect `([text](url)` missing closing `)` or `[text](url` at EOL
        if re.search(r"\[[^\]]+\]\([^\)\s]+$", line):
            unclosed_links.append((i, line.strip()))
        elif re.search(r"\(\[[^\]]+\]\([^\)]+\)(?!\))", line) and line.count("(") > line.count(")"):
            unclosed_links.append((i, line.strip()))

    # 4. Check hyphen separator violations (` - ` instead of ` — `) on bullet entries
    hyphen_violations = [
        (ln, line)
        for ln, line in bullet_entries
        if re.match(r"^\s*-\s+\*\*\[.+?\]\(.+?\)\*\*(?:\s+`[^`]+`)*\s+-\s+", line)
    ]

    # 5. Check tracking query params (?ref= / ?utm_ / &ref= / &utm_)
    tracking_params = [
        (i + 1, line)
        for i, line in enumerate(lines)
        if re.search(r"[?&](?:ref|utm_[a-z_]+)=", line, re.IGNORECASE)
    ]

    # 6. Check content after the closing footer </div>
    footer_div_lines = [i for i, line in enumerate(lines) if line.strip() == "</div>"]
    trailing_lines: list[tuple[int, str]] = []
    if footer_div_lines:
        last_div_idx = footer_div_lines[-1]
        for j in range(last_div_idx + 1, len(lines)):
            if lines[j].strip():
                trailing_lines.append((j + 1, lines[j]))

    # Print report
    print("=== NEXUM Registry Validation Report ===")
    print(f"Total entries            : {total_entries} ({len(bullet_entries)} bullets + {len(table_rows)} table rows)")
    print(f"Broken internal anchors  : {len(broken_anchors)}")
    print(f"Unclosed markdown links  : {len(unclosed_links)}")
    print(f"Hyphen separator errors  : {len(hyphen_violations)}")
    print(f"Tracking query params    : {len(tracking_params)}")
    print(f"Content after footer div : {len(trailing_lines)} lines")

    failures: list[str] = []
    if total_entries < MIN_EXPECTED_ENTRIES:
        failures.append(f"Expected >= {MIN_EXPECTED_ENTRIES} entries, found {total_entries}")
    if broken_anchors:
        failures.append(f"Broken anchors: {broken_anchors}")
    if unclosed_links:
        failures.append(f"Unclosed links at lines: {[ln for ln, _ in unclosed_links]}")
    if hyphen_violations:
        failures.append(f"Hyphen separators at lines: {[ln for ln, _ in hyphen_violations]}")
    if tracking_params:
        failures.append(f"Tracking params at lines: {[ln for ln, _ in tracking_params]}")
    if trailing_lines:
        failures.append(f"Trailing content after footer at lines: {[ln for ln, _ in trailing_lines]}")

    if failures:
        print("\nFAILED:")
        for msg in failures:
            print(f"  - {msg}")
        return 1

    print("\nPASSED: All registry invariants verified.")
    return 0


if __name__ == "__main__":
    sys.exit(validate_readme(README_PATH))
