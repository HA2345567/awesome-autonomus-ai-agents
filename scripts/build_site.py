#!/usr/bin/env python3
"""Parse Readme.md into docs/data.json and docs/data.js for the NEXUM Web UI."""

from __future__ import annotations

import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = ROOT / "Readme.md"
DOCS_DIR = ROOT / "docs"
STARS_JSON = DOCS_DIR / "stars.json"

BULLET_RE = re.compile(
    r"^\s*-\s+\*\*\[([^\]]+)\]\((https?://[^\)]+)\)\*\*(.*?)\s+—\s+(.+)$"
)
TABLE_RE = re.compile(
    r"^\|\s+\*\*\[([^\]]+)\]\((https?://[^\)]+)\)\*\*\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|"
)
TAG_RE = re.compile(r"`([^`]+)`")


def parse_stars(tags: list[str]) -> int:
    for t in tags:
        m = re.search(r"★?(\d+(?:\.\d+)?)\s*([kKmM])?(?:\+)?(?:\s*Stars)?", t)
        if m and ("★" in t or "Star" in t):
            val = float(m.group(1))
            unit = (m.group(2) or "").lower()
            if unit == "k":
                val *= 1000
            elif unit == "m":
                val *= 1_000_000
            return int(val)
    return 0


def build() -> int:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    lines = README.read_text(encoding="utf-8").splitlines()

    items: list[dict] = []
    cur_h2 = "General"
    cur_h3 = ""
    cur_h4 = ""

    for line in lines:
        if line.startswith("## "):
            cur_h2 = line[3:].strip()
            cur_h3 = ""
            cur_h4 = ""
            continue
        if line.startswith("### "):
            cur_h3 = line[4:].strip()
            cur_h4 = ""
            continue
        if line.startswith("#### "):
            cur_h4 = line[5:].strip()
            continue

        m_b = BULLET_RE.match(line)
        if m_b:
            name, url, raw_tags, desc = m_b.groups()
            tags = TAG_RE.findall(raw_tags)
            items.append(
                {
                    "name": name.strip(),
                    "url": url.strip(),
                    "tags": tags,
                    "stars": parse_stars(tags),
                    "desc": desc.strip(),
                    "section": cur_h2,
                    "subsection": cur_h4 or cur_h3 or cur_h2,
                }
            )
            continue

        m_t = TABLE_RE.match(line)
        if m_t:
            name, url, col1, col2, col3 = m_t.groups()
            tags = [col1.strip().strip("`"), col2.strip().strip("`")]
            items.append(
                {
                    "name": name.strip(),
                    "url": url.strip(),
                    "tags": [t for t in tags if t],
                    "stars": 0,
                    "desc": col3.strip(),
                    "section": cur_h2,
                    "subsection": cur_h3 or cur_h2,
                }
            )

    stars_cache: dict[str, dict] = {}
    stars_updated = ""
    if STARS_JSON.exists():
        raw_stars = json.loads(STARS_JSON.read_text(encoding="utf-8"))
        stars_cache = raw_stars.get("repos", {})
        stars_updated = raw_stars.get("updatedAt", "")

    gh_re = re.compile(r"^https?://github\.com/([^/]+)/([^/#?]+)")
    for it in items:
        m = gh_re.match(it["url"])
        if m:
            slug = f"{m.group(1)}/{m.group(2).removesuffix('.git')}"
            st = stars_cache.get(slug)
            if st:
                it["stars"] = st.get("stars", it["stars"])
                it["forks"] = st.get("forks", 0)
                it["pushedAt"] = st.get("pushedAt", "")
                it["trendScore"] = st.get("trendScore", 0)
                it["trendRank"] = st.get("trendRank", 9999)
                it["trending"] = bool(st.get("trending", False))

    payload = {
        "total": len(items),
        "starsUpdatedAt": stars_updated,
        "sections": sorted({i["section"] for i in items}),
        "items": items,
    }

    (DOCS_DIR / "data.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (DOCS_DIR / "data.js").write_text(
        "window.NEXUM_DATA = " + json.dumps(payload, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )
    print(f"Built docs/data.json and docs/data.js with {len(items)} entries.")
    return 0


if __name__ == "__main__":
    raise SystemExit(build())
