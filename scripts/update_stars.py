#!/usr/bin/env python3
"""Fetch live GitHub stars, activity, and compute Trending Right Now scores."""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import json
import math
import os
import pathlib
import re
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
DATA_JSON = DOCS_DIR / "data.json"
STARS_JSON = DOCS_DIR / "stars.json"
README_PATH = ROOT / "Readme.md"

GH_REPO_RE = re.compile(r"^https?://github\.com/([^/]+)/([^/#?]+)")


def extract_owner_repo(url: str) -> str | None:
    m = GH_REPO_RE.match(url.strip())
    if not m:
        return None
    owner, repo = m.group(1), m.group(2)
    if repo.endswith(".git"):
        repo = repo[:-4]
    # Skip non-repo paths like /orgs/ or /topics/
    if owner.lower() in {"orgs", "topics", "marketplace", "sponsors", "features"}:
        return None
    return f"{owner}/{repo}"


def fetch_repo_stats(slug: str, token: str | None) -> tuple[str, dict | None]:
    headers = {"User-Agent": "NEXUM-StarTracker/1.0", "Accept": "application/json"}
    if token:
        url = f"https://api.github.com/repos/{slug}"
        headers["Authorization"] = f"Bearer {token}"
    else:
        url = f"https://ungh.cc/repos/{slug}"

    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            raw = json.loads(resp.read().decode("utf-8"))
            r = raw if token else raw.get("repo", {})
            if not r:
                return (slug, None)
            stars = int(r.get("stargazers_count") if token else r.get("stars", 0))
            forks = int(r.get("forks_count") if token else r.get("forks", 0))
            pushed_at = r.get("pushed_at") if token else r.get("pushedAt")
            created_at = r.get("created_at") if token else r.get("createdAt")
            return (
                slug,
                {
                    "stars": stars,
                    "forks": forks,
                    "pushedAt": pushed_at,
                    "createdAt": created_at,
                },
            )
    except Exception:
        return (slug, None)


def compute_trend_score(stats: dict, prev_stars: int | None, now: dt.datetime) -> float:
    stars = stats.get("stars", 0)
    if stars <= 0:
        return 0.0

    # Recency boost from pushedAt
    recency = 0.25
    pushed_str = stats.get("pushedAt")
    if pushed_str:
        try:
            pushed = dt.datetime.fromisoformat(pushed_str.replace("Z", "+00:00"))
            days_since_push = max(0.0, (now - pushed).total_seconds() / 86400.0)
            if days_since_push <= 3:
                recency = 2.0
            elif days_since_push <= 7:
                recency = 1.6
            elif days_since_push <= 30:
                recency = 1.15
            elif days_since_push <= 90:
                recency = 0.65
        except Exception:
            pass

    # Velocity boost (stars per day since creation, capped for very young repos)
    velocity = 0.0
    created_str = stats.get("createdAt")
    if created_str:
        try:
            created = dt.datetime.fromisoformat(created_str.replace("Z", "+00:00"))
            age_days = max(14.0, (now - created).total_seconds() / 86400.0)
            velocity = min(150.0, stars / age_days)
        except Exception:
            pass

    delta_boost = 0.0
    if prev_stars is not None and stars > prev_stars:
        delta_boost = math.log1p(stars - prev_stars) * 4.0

    base = math.log10(stars + 1) * 5.0 + math.log1p(velocity) * 3.5 + delta_boost
    return round(base * recency, 2)


def update_readme_trending(top_items: list[dict]) -> None:
    text = README_PATH.read_text(encoding="utf-8")
    start_tag = "<!-- TRENDING_START -->"
    end_tag = "<!-- TRENDING_END -->"
    if start_tag not in text or end_tag not in text:
        return

    rows = [
        "| Rank | Project | Category | Stars | Last Active |",
        "| :---: | :--- | :--- | :---: | :---: |",
    ]
    for idx, it in enumerate(top_items[:10], start=1):
        s = it["stars"]
        star_str = f"★ {s/1000:.1f}k".replace(".0k", "k") if s >= 1000 else f"★ {s}"
        pushed = (it.get("pushedAt") or "")[:10] or "Active"
        rows.append(
            f"| **{idx}** | **[{it['name']}]({it['url']})** | {it['subsection']} | `{star_str}` | `{pushed}` |"
        )

    block = f"{start_tag}\n" + "\n".join(rows) + f"\n{end_tag}"
    new_text = re.sub(
        f"{re.escape(start_tag)}.*?{re.escape(end_tag)}",
        block,
        text,
        flags=re.S,
    )
    README_PATH.write_text(new_text, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Update live GitHub stars and trending ranks.")
    parser.add_argument("--workers", type=int, default=24, help="Concurrent HTTP workers.")
    parser.add_argument("--update-readme", action="store_true", help="Update Readme.md trending table.")
    args = parser.parse_args()

    if not DATA_JSON.exists():
        print("docs/data.json missing; run scripts/build_site.py first.")
        return 1

    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    prev_cache: dict[str, dict] = {}
    if STARS_JSON.exists():
        prev_cache = json.loads(STARS_JSON.read_text(encoding="utf-8")).get("repos", {})

    slugs: dict[str, dict] = {}
    for it in data.get("items", []):
        slug = extract_owner_repo(it["url"])
        if slug and slug not in slugs:
            slugs[slug] = it

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    now = dt.datetime.now(dt.timezone.utc)
    results: dict[str, dict] = {}

    print(f"Fetching live GitHub stats for {len(slugs)} repositories...")
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        for slug, stats in pool.map(lambda s: fetch_repo_stats(s, token), slugs.keys()):
            if stats:
                prev_stars = prev_cache.get(slug, {}).get("stars")
                stats["trendScore"] = compute_trend_score(stats, prev_stars, now)
                results[slug] = stats

    # Rank trending repos
    ranked = sorted(results.items(), key=lambda kv: kv[1]["trendScore"], reverse=True)
    for rank, (slug, stats) in enumerate(ranked, start=1):
        stats["trendRank"] = rank
        stats["trending"] = rank <= 50

    STARS_JSON.write_text(
        json.dumps(
            {"updatedAt": now.isoformat(), "count": len(results), "repos": results},
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"Saved live stats for {len(results)} GitHub repos to docs/stars.json.")

    if args.update_readme:
        top_items = []
        for slug, stats in ranked[:10]:
            it = dict(slugs[slug])
            it["stars"] = stats["stars"]
            it["pushedAt"] = stats.get("pushedAt")
            top_items.append(it)
        update_readme_trending(top_items)
        print("Updated Readme.md trending showcase table.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
