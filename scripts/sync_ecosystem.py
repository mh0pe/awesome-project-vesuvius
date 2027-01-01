# SPDX-License-Identifier: MIT
# Copyright (c) 2027 Madison Hope Steiner (mh0pe)
"""Stdlib-only ecosystem telemetry sync and auto-curation for Awesome Project Vesuvius."""
from __future__ import annotations

import argparse
import base64
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from typing import Any, Mapping, Sequence
import urllib.error
import urllib.parse
import urllib.request

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.validate_catalog import CATEGORIES, entry_sort_key

CATEGORY_SET = frozenset(CATEGORIES)

ENTRY_KEY_ORDER: tuple[str, ...] = (
    "id",
    "title",
    "category",
    "kind",
    "url",
    "author",
    "license",
    "summary",
    "official",
    "last_release_date",
    "last_merge_date",
    "pr_stale_days_7d",
    "pr_stale_days_30d",
    "pr_stale_days_90d",
    "pr_stale_days_365d",
    "stars",
    "metrics_updated_at",
)

OFFICIAL_EXACT_IDS: frozenset[str] = frozenset(
    {
        "arxiv-educelab-scrolls",
        "kaggle-ink-detection",
        "kaggle-surface-detection",
        "scrollprize-discord",
        "grand-prize-presentation",
    }
)

STALENESS_WINDOWS: tuple[int, ...] = (7, 30, 90, 365)
GRAPHQL_BATCH_SIZE = 15
MAX_PR_PAGES = 10
USER_AGENT = "awesome-project-vesuvius-sync/1.0"
GITHUB_API_BASE = "https://api.github.com"
GITHUB_GRAPHQL_URL = "https://api.github.com/graphql"
HF_API_BASE = "https://huggingface.co/api"

_MARKDOWN_LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
_SLUG_INVALID_RE = re.compile(r"[^a-z0-9._-]+")
_SLUG_TRIM_RE = re.compile(r"^[._-]+|[._-]+$")


def empty_metrics(metrics_updated_at: str) -> dict[str, Any]:
    """Return a fresh metric dictionary with all nullable fields set to None."""
    return {
        "last_release_date": None,
        "last_merge_date": None,
        "pr_stale_days_7d": None,
        "pr_stale_days_30d": None,
        "pr_stale_days_90d": None,
        "pr_stale_days_365d": None,
        "stars": None,
        "metrics_updated_at": metrics_updated_at,
    }


def normalize_url_key(url: str) -> str:
    """Return a canonical deduplication key for ``url``."""
    parsed = urllib.parse.urlsplit(url.strip())
    scheme = parsed.scheme.lower()
    host = (parsed.hostname or "").lower()
    path = parsed.path.rstrip("/")

    if host in {"github.com", "www.github.com"}:
        host = "github.com"
        parts = [p for p in path.strip("/").split("/") if p]
        if len(parts) >= 2:
            parts[0] = parts[0].lower()
            parts[1] = parts[1].removesuffix(".git").lower()
            path = "/" + "/".join(parts)
    elif host in {"huggingface.co", "www.huggingface.co"}:
        host = "huggingface.co"
        path = path.lower()

    netloc = f"{host}:{parsed.port}" if parsed.port else host
    return urllib.parse.urlunsplit((scheme, netloc, path, parsed.query, ""))


def normalize_repo_key(owner_repo: str) -> str:
    """Normalize a GitHub ``owner/repo`` identifier to lowercase without ``.git``."""
    owner, repo = owner_repo.strip().split("/", 1)
    return f"{owner.lower()}/{repo.removesuffix('.git').lower()}"


def classify_official(url: str, entry_id: str | None = None) -> bool:
    """Return True if a catalog entry qualifies for the official ``📜`` badge."""
    if entry_id in OFFICIAL_EXACT_IDS:
        return True

    parsed = urllib.parse.urlsplit(url.strip())
    host = (parsed.hostname or "").lower()
    path = parsed.path
    path_lower = path.lower()

    if host == "scrollprize.org" or host.endswith(".scrollprize.org"):
        return True

    if host in {"github.com", "www.github.com"}:
        parts = [p for p in path.strip("/").split("/") if p]
        if len(parts) >= 2 and parts[0].lower() in {"scrollprize", "educelab"}:
            if "/pull/" in path_lower or "/issues/" in path_lower:
                return False
            return True
        return False

    if host in {"huggingface.co", "www.huggingface.co"}:
        parts = [p for p in path.strip("/").split("/") if p]
        if (
            len(parts) >= 3
            and parts[0].lower() == "datasets"
            and parts[1].lower() == "scrollprize"
        ):
            return True
        if len(parts) >= 2 and parts[0].lower() == "scrollprize":
            return True
        return False

    if host == "dl.ash2txt.org":
        if path_lower.startswith("/full-scrolls/"):
            if "/community-uploads/" in path_lower or "/bruniss-uploads/" in path_lower:
                return False
            return True
        return False

    return False


def parse_url_target(url: str, kind: str) -> tuple[str, str | None]:
    """Classify a resource URL into a telemetry fetch target."""
    parsed = urllib.parse.urlsplit(url.strip())
    host = (parsed.hostname or "").lower()
    parts = [p for p in parsed.path.strip("/").split("/") if p]

    if host in {"github.com", "www.github.com"} and len(parts) >= 2:
        owner, repo = parts[0], parts[1].removesuffix(".git")
        if len(parts) >= 4 and parts[2] == "pull" and parts[3].isdigit():
            return ("github_pr", f"{owner}/{repo}#{parts[3]}")
        if kind in {"paper", "report"} and "/blob/" in parsed.path:
            return ("none", None)
        return ("github_repo", f"{owner}/{repo}")

    if host in {"huggingface.co", "www.huggingface.co"} and len(parts) >= 2:
        if parts[0] == "datasets" and len(parts) >= 3:
            return ("hf_dataset", f"{parts[1]}/{parts[2]}")
        if parts[0] not in {"datasets", "spaces"}:
            return ("hf_model", f"{parts[0]}/{parts[1]}")

    return ("none", None)


def _parse_iso_dt(value: str | None) -> datetime | None:
    if not value:
        return None
    normalized = value[:-1] + "+00:00" if value.endswith("Z") else value
    dt = datetime.fromisoformat(normalized)
    if dt.tzinfo is None:
        return dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def parse_now_arg(raw_now: str | None) -> datetime:
    """Parse an optional ISO-8601 UTC timestamp string, defaulting to current UTC time."""
    if raw_now is None:
        return datetime.now(timezone.utc)
    parsed = _parse_iso_dt(raw_now)
    if parsed is None:
        raise ValueError(f"Invalid --now timestamp: {raw_now!r}")
    return parsed


def compute_pr_staleness_windows(
    prs: Sequence[Mapping[str, Any]],
    now: datetime,
) -> dict[str, float | None]:
    """Compute mean active PR age (in days) within 7/30/90/365-day rolling windows."""
    now_utc = now.astimezone(timezone.utc) if now.tzinfo else now.replace(tzinfo=timezone.utc)

    deduped: dict[Any, Mapping[str, Any]] = {}
    fallback_idx = 0
    for pr in prs:
        num = pr.get("number")
        if num is not None:
            deduped[num] = pr
        else:
            deduped[f"__idx_{fallback_idx}"] = pr
            fallback_idx += 1

    parsed_prs: list[tuple[datetime, datetime | None]] = []
    for pr in deduped.values():
        created = _parse_iso_dt(pr.get("createdAt"))
        if created is None or created > now_utc:
            continue
        merged = _parse_iso_dt(pr.get("mergedAt"))
        closed = _parse_iso_dt(pr.get("closedAt"))
        ended = merged or closed
        parsed_prs.append((created, ended))

    result: dict[str, float | None] = {}
    for window_days in STALENESS_WINDOWS:
        window_start = now_utc - timedelta(days=window_days)
        ages: list[float] = []
        for created, ended in parsed_prs:
            if ended is not None and ended < window_start:
                continue
            effective_start = max(created, window_start)
            effective_end = min(ended if ended is not None else now_utc, now_utc)
            age_days = max(0.0, (effective_end - effective_start).total_seconds() / 86400.0)
            ages.append(age_days)
        key = f"pr_stale_days_{window_days}d"
        if not ages:
            result[key] = None
        else:
            mean_val = round(sum(ages) / len(ages), 1)
            result[key] = max(0.0, min(float(window_days), mean_val))
    return result


def resolve_github_token() -> str | None:
    """Resolve a GitHub API token from env vars or ``gh auth token``."""
    for env_name in ("GITHUB_TOKEN", "GH_TOKEN"):
        token = os.environ.get(env_name, "").strip()
        if token:
            return token
    try:
        proc = subprocess.run(
            ["gh", "auth", "token"],
            check=True,
            capture_output=True,
            text=True,
            timeout=10,
        )
        token = proc.stdout.strip()
        return token or None
    except (OSError, subprocess.SubprocessError):
        return None


def resolve_hf_token() -> str | None:
    """Resolve an optional Hugging Face token from ``HF_TOKEN``."""
    token = os.environ.get("HF_TOKEN", "").strip()
    return token or None


def _http_get_json(url: str, headers: Mapping[str, str], timeout: int = 25) -> Any:
    req = urllib.request.Request(url, headers=dict(headers))
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _github_headers(token: str | None) -> dict[str, str]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": USER_AGENT,
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def _github_graphql(
    query: str,
    variables: Mapping[str, Any] | None,
    token: str | None,
    timeout: int = 30,
) -> dict[str, Any]:
    if not token:
        raise RuntimeError("GitHub token is required for GraphQL telemetry queries.")
    payload = json.dumps({"query": query, "variables": dict(variables or {})}).encode("utf-8")
    headers = _github_headers(token)
    headers["Content-Type"] = "application/json"
    req = urllib.request.Request(GITHUB_GRAPHQL_URL, data=payload, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _graphql_str(val: str) -> str:
    return json.dumps(val)


def _extract_last_release_date(repo_node: Mapping[str, Any]) -> str | None:
    releases = (repo_node.get("releases") or {}).get("nodes") or []
    release_dates = [
        rel["publishedAt"][:10]
        for rel in releases
        if rel and not rel.get("isDraft") and rel.get("publishedAt")
    ]
    if release_dates:
        return max(release_dates)

    tags = (repo_node.get("latestTag") or {}).get("nodes") or []
    tag_dates: list[str] = []
    for tag in tags:
        if not tag:
            continue
        target = tag.get("target") or {}
        raw_date = (
            (target.get("tagger") or {}).get("date")
            or ((target.get("target") or {}).get("committedDate"))
            or target.get("committedDate")
        )
        if raw_date:
            tag_dates.append(raw_date[:10])
    return max(tag_dates) if tag_dates else None


def _paginate_repo_prs(
    owner: str,
    repo: str,
    states: str,
    initial_cursor: str,
    cutoff: datetime | None,
    token: str | None,
) -> list[dict[str, Any]]:
    collected: list[dict[str, Any]] = []
    cursor: str | None = initial_cursor
    query = """
    query($owner: String!, $repo: String!, $cursor: String) {
      repository(owner: $owner, name: $repo) {
        pullRequests(states: [__STATES__], first: 100, after: $cursor, orderBy: {field: UPDATED_AT, direction: DESC}) {
          nodes { number createdAt mergedAt closedAt updatedAt }
          pageInfo { hasNextPage endCursor }
        }
      }
    }
    """.replace("__STATES__", states)

    for _ in range(MAX_PR_PAGES):
        if not cursor:
            break
        resp = _github_graphql(
            query,
            {"owner": owner, "repo": repo, "cursor": cursor},
            token,
        )
        pr_conn = ((resp.get("data") or {}).get("repository") or {}).get("pullRequests") or {}
        nodes = [n for n in (pr_conn.get("nodes") or []) if n]
        if not nodes:
            break
        collected.extend(nodes)
        page_info = pr_conn.get("pageInfo") or {}
        if not page_info.get("hasNextPage"):
            break
        if cutoff is not None:
            last_updated = _parse_iso_dt(nodes[-1].get("updatedAt"))
            if last_updated is not None and last_updated < cutoff:
                break
        cursor = page_info.get("endCursor")
    return collected


def fetch_github_repo_metrics(
    repos: Sequence[str],
    token: str | None,
    now: datetime,
) -> dict[str, dict[str, Any]]:
    """Fetch stars, release/tag dates, merge dates, and PR staleness via batched GraphQL."""
    now_utc = now.astimezone(timezone.utc) if now.tzinfo else now.replace(tzinfo=timezone.utc)
    metrics_date = now_utc.date().isoformat()
    cutoff_365 = now_utc - timedelta(days=365)

    unique_repos: dict[str, str] = {}
    for repo in repos:
        key = normalize_repo_key(repo)
        unique_repos.setdefault(key, repo)

    results: dict[str, dict[str, Any]] = {
        key: empty_metrics(metrics_date) for key in unique_repos
    }
    items = sorted(unique_repos.items())
    if not items or not token:
        return results

    for start in range(0, len(items), GRAPHQL_BATCH_SIZE):
        batch = items[start : start + GRAPHQL_BATCH_SIZE]
        fragments: list[str] = []
        for idx, (_, owner_repo) in enumerate(batch):
            owner, name = owner_repo.split("/", 1)
            fragments.append(
                f"r{idx}: repository(owner: {_graphql_str(owner)}, name: {_graphql_str(name)}) {{\n"
                "  stargazerCount\n"
                "  releases(first: 10, orderBy: {field: CREATED_AT, direction: DESC}) {\n"
                "    nodes { isDraft publishedAt }\n"
                "  }\n"
                '  latestTag: refs(refPrefix: "refs/tags/", first: 10, orderBy: {field: TAG_COMMIT_DATE, direction: DESC}) {\n'
                "    nodes {\n"
                "      target {\n"
                "        ... on Tag { tagger { date } target { ... on Commit { committedDate } } }\n"
                "        ... on Commit { committedDate }\n"
                "      }\n"
                "    }\n"
                "  }\n"
                "  mergedByUpdate: pullRequests(states: [MERGED], first: 50, orderBy: {field: UPDATED_AT, direction: DESC}) {\n"
                "    nodes { number createdAt mergedAt closedAt updatedAt }\n"
                "    pageInfo { hasNextPage endCursor }\n"
                "  }\n"
                "  mergedByCreate: pullRequests(states: [MERGED], first: 20, orderBy: {field: CREATED_AT, direction: DESC}) {\n"
                "    nodes { number createdAt mergedAt closedAt updatedAt }\n"
                "  }\n"
                "  openPrs: pullRequests(states: [OPEN], first: 100, orderBy: {field: UPDATED_AT, direction: DESC}) {\n"
                "    nodes { number createdAt mergedAt closedAt updatedAt }\n"
                "    pageInfo { hasNextPage endCursor }\n"
                "  }\n"
                "  closedPrs: pullRequests(states: [CLOSED], first: 50, orderBy: {field: UPDATED_AT, direction: DESC}) {\n"
                "    nodes { number createdAt mergedAt closedAt updatedAt }\n"
                "    pageInfo { hasNextPage endCursor }\n"
                "  }\n"
                "}"
            )
        query = "query {\n" + "\n".join(fragments) + "\n}"
        resp = _github_graphql(query, None, token)
        data = resp.get("data") or {}

        for idx, (key, owner_repo) in enumerate(batch):
            node = data.get(f"r{idx}")
            if not node:
                continue
            owner, name = owner_repo.split("/", 1)
            merged_update_conn = node.get("mergedByUpdate") or {}
            merged_create_conn = node.get("mergedByCreate") or {}
            open_conn = node.get("openPrs") or {}
            closed_conn = node.get("closedPrs") or {}

            merged_nodes = [n for n in (merged_update_conn.get("nodes") or []) if n]
            merged_create_nodes = [n for n in (merged_create_conn.get("nodes") or []) if n]
            open_nodes = [n for n in (open_conn.get("nodes") or []) if n]
            closed_nodes = [n for n in (closed_conn.get("nodes") or []) if n]

            open_page = open_conn.get("pageInfo") or {}
            if open_page.get("hasNextPage") and open_page.get("endCursor"):
                open_nodes.extend(
                    _paginate_repo_prs(owner, name, "OPEN", open_page["endCursor"], None, token)
                )

            merged_page = merged_update_conn.get("pageInfo") or {}
            if merged_page.get("hasNextPage") and merged_page.get("endCursor") and merged_nodes:
                last_updated = _parse_iso_dt(merged_nodes[-1].get("updatedAt"))
                if last_updated is None or last_updated >= cutoff_365:
                    merged_nodes.extend(
                        _paginate_repo_prs(
                            owner, name, "MERGED", merged_page["endCursor"], cutoff_365, token
                        )
                    )

            closed_page = closed_conn.get("pageInfo") or {}
            if closed_page.get("hasNextPage") and closed_page.get("endCursor") and closed_nodes:
                last_updated = _parse_iso_dt(closed_nodes[-1].get("updatedAt"))
                if last_updated is None or last_updated >= cutoff_365:
                    closed_nodes.extend(
                        _paginate_repo_prs(
                            owner, name, "CLOSED", closed_page["endCursor"], cutoff_365, token
                        )
                    )

            all_merged = merged_nodes + merged_create_nodes
            merge_dates = [n["mergedAt"][:10] for n in all_merged if n.get("mergedAt")]
            last_merge_date = max(merge_dates) if merge_dates else None

            staleness = compute_pr_staleness_windows(
                all_merged + open_nodes + closed_nodes,
                now_utc,
            )

            stars = node.get("stargazerCount")
            results[key] = {
                "last_release_date": _extract_last_release_date(node),
                "last_merge_date": last_merge_date,
                "pr_stale_days_7d": staleness["pr_stale_days_7d"],
                "pr_stale_days_30d": staleness["pr_stale_days_30d"],
                "pr_stale_days_90d": staleness["pr_stale_days_90d"],
                "pr_stale_days_365d": staleness["pr_stale_days_365d"],
                "stars": int(stars) if isinstance(stars, int) and not isinstance(stars, bool) else None,
                "metrics_updated_at": metrics_date,
            }

    return results


def fetch_github_pr_metrics(
    pr_targets: Sequence[str],
    token: str | None,
    metrics_date: str,
) -> dict[str, dict[str, Any]]:
    """Fetch merge dates for specific GitHub pull requests via batched GraphQL."""
    unique: dict[str, str] = {}
    for target in pr_targets:
        repo_part, num_str = target.rsplit("#", 1)
        key = f"{normalize_repo_key(repo_part)}#{num_str}"
        unique.setdefault(key, f"{repo_part}#{num_str}")

    results: dict[str, dict[str, Any]] = {
        key: empty_metrics(metrics_date) for key in unique
    }
    items = sorted(unique.items())
    if not items or not token:
        return results

    for start in range(0, len(items), GRAPHQL_BATCH_SIZE):
        batch = items[start : start + GRAPHQL_BATCH_SIZE]
        fragments: list[str] = []
        for idx, (_, target) in enumerate(batch):
            repo_part, num_str = target.rsplit("#", 1)
            owner, name = repo_part.split("/", 1)
            fragments.append(
                f"p{idx}: repository(owner: {_graphql_str(owner)}, name: {_graphql_str(name)}) {{\n"
                f"  pullRequest(number: {int(num_str)}) {{ merged mergedAt }}\n"
                "}"
            )
        query = "query {\n" + "\n".join(fragments) + "\n}"
        resp = _github_graphql(query, None, token)
        data = resp.get("data") or {}
        for idx, (key, _) in enumerate(batch):
            pr_node = (data.get(f"p{idx}") or {}).get("pullRequest")
            if pr_node and pr_node.get("merged") and pr_node.get("mergedAt"):
                results[key]["last_merge_date"] = pr_node["mergedAt"][:10]
    return results


def fetch_hf_metrics(
    hf_targets: Sequence[tuple[str, str]],
    hf_token: str | None,
    metrics_date: str,
) -> dict[tuple[str, str], dict[str, Any]]:
    """Fetch ``lastModified`` dates for Hugging Face datasets and models."""
    headers = {"User-Agent": USER_AGENT}
    if hf_token:
        headers["Authorization"] = f"Bearer {hf_token}"

    results: dict[tuple[str, str], dict[str, Any]] = {}
    for target_kind, hf_id in sorted(set(hf_targets)):
        metrics = empty_metrics(metrics_date)
        endpoint = "datasets" if target_kind == "hf_dataset" else "models"
        url = f"{HF_API_BASE}/{endpoint}/{hf_id}"
        try:
            obj = _http_get_json(url, headers=headers, timeout=20)
            last_mod = obj.get("lastModified")
            if isinstance(last_mod, str) and len(last_mod) >= 10:
                metrics["last_release_date"] = last_mod[:10]
        except (urllib.error.URLError, TimeoutError, ValueError):
            pass
        results[(target_kind, hf_id)] = metrics
    return results


def _slugify(raw: str) -> str:
    slug = _SLUG_INVALID_RE.sub("-", raw.lower())
    slug = re.sub(r"-{2,}", "-", slug)
    slug = _SLUG_TRIM_RE.sub("", slug)
    return slug or "resource"


def _unique_id(candidate: str, seen_ids: set[str]) -> str:
    base = _slugify(candidate)
    if base not in seen_ids:
        seen_ids.add(base)
        return base
    suffix = 2
    while f"{base}-{suffix}" in seen_ids:
        suffix += 1
    unique = f"{base}-{suffix}"
    seen_ids.add(unique)
    return unique


def _format_spdx_license(repo_obj: Mapping[str, Any], default: str = "Unspecified") -> str:
    lic = repo_obj.get("license") or {}
    spdx = lic.get("spdx_id")
    if isinstance(spdx, str) and spdx and spdx != "NOASSERTION":
        return spdx
    return default


def _fetch_org_repos(org: str, token: str | None) -> list[dict[str, Any]]:
    repos: list[dict[str, Any]] = []
    headers = _github_headers(token)
    page = 1
    while True:
        url = f"{GITHUB_API_BASE}/orgs/{org}/repos?per_page=100&type=public&page={page}"
        batch = _http_get_json(url, headers=headers, timeout=25)
        if not isinstance(batch, list) or not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return repos


def discover_official_github_repos(
    config: Mapping[str, Any],
    existing_repo_keys: set[str],
    existing_ids: set[str],
    token: str | None,
) -> list[dict[str, Any]]:
    """Discover new public repos under configured official GitHub organizations."""
    discovered: list[dict[str, Any]] = []
    orgs_cfg = config.get("github_orgs") or {}
    for org, org_cfg in orgs_cfg.items():
        include_archived = bool(org_cfg.get("include_archived", False))
        allow_set = {r.lower() for r in (org_cfg.get("allow_repos") or [])}
        exclude_set = {r.lower() for r in (org_cfg.get("exclude_repos") or [])}
        overrides_raw = org_cfg.get("overrides") or {}
        overrides = {k.lower(): v for k, v in overrides_raw.items()}
        default_category = org_cfg.get("default_category", "official-portals-open-data")
        default_kind = org_cfg.get("default_kind", "tool")
        default_author = org_cfg.get("default_author", org)

        for repo in _fetch_org_repos(org, token):
            name = repo.get("name", "")
            full_name = repo.get("full_name", f"{org}/{name}")
            if not name or repo.get("private"):
                continue
            if not include_archived and repo.get("archived"):
                continue
            name_lower = name.lower()
            if name_lower in exclude_set:
                continue
            if allow_set and name_lower not in allow_set:
                continue
            repo_key = normalize_repo_key(full_name)
            if repo_key in existing_repo_keys:
                continue

            ov = overrides.get(full_name.lower(), {})
            entry_id = _unique_id(ov.get("id") or full_name.replace("/", "-"), existing_ids)
            url = repo.get("html_url") or f"https://github.com/{full_name}"
            category = ov.get("category") or default_category
            if category not in CATEGORY_SET:
                category = default_category
            summary = (
                ov.get("summary")
                or (repo.get("description") or "").strip()
                or f"Official {org} repository: {full_name}."
            )
            discovered.append(
                {
                    "id": entry_id,
                    "title": ov.get("title") or full_name,
                    "category": category,
                    "kind": ov.get("kind") or default_kind,
                    "url": url,
                    "author": ov.get("author") or default_author,
                    "license": ov.get("license") or _format_spdx_license(repo),
                    "summary": summary,
                    "official": classify_official(url, entry_id),
                }
            )
            existing_repo_keys.add(repo_key)
    return discovered


def _format_hf_license(item: Mapping[str, Any], default: str = "See HF model card") -> str:
    card = item.get("cardData") or {}
    lic = card.get("license")
    if isinstance(lic, str) and lic.strip():
        return lic.strip()
    for tag in item.get("tags") or []:
        if isinstance(tag, str) and tag.startswith("license:"):
            return tag.split(":", 1)[1].strip()
    return default


def discover_hf_resources(
    config: Mapping[str, Any],
    existing_url_keys: set[str],
    existing_ids: set[str],
    hf_token: str | None,
) -> list[dict[str, Any]]:
    """Discover new public Hugging Face datasets and models for configured authors."""
    discovered: list[dict[str, Any]] = []
    authors = config.get("huggingface_authors") or []
    hf_cfg = config.get("huggingface") or {}
    exclude_patterns = [re.compile(p) for p in (hf_cfg.get("exclude_model_patterns") or [])]
    exclude_datasets = {d.lower() for d in (hf_cfg.get("exclude_datasets") or [])}
    overrides_raw = hf_cfg.get("overrides") or {}
    overrides = {k.lower(): v for k, v in overrides_raw.items()}
    default_category = hf_cfg.get("default_category", "huggingface-models-datasets")

    headers = {"User-Agent": USER_AGENT}
    if hf_token:
        headers["Authorization"] = f"Bearer {hf_token}"

    for author in authors:
        ds_url = f"{HF_API_BASE}/datasets?author={urllib.parse.quote(author)}&limit=1000"
        for item in _http_get_json(ds_url, headers=headers, timeout=25):
            if item.get("private") or item.get("gated"):
                continue
            ds_id = item.get("id", "")
            if not ds_id or ds_id.lower() in exclude_datasets:
                continue
            url = f"https://huggingface.co/datasets/{ds_id}"
            url_key = normalize_url_key(url)
            if url_key in existing_url_keys:
                continue
            ov = overrides.get(f"datasets/{ds_id}".lower(), {})
            entry_id = _unique_id(ov.get("id") or f"hf-{ds_id.replace('/', '-')}", existing_ids)
            discovered.append(
                {
                    "id": entry_id,
                    "title": ov.get("title") or ds_id,
                    "category": ov.get("category") or default_category,
                    "kind": ov.get("kind") or "dataset",
                    "url": url,
                    "author": ov.get("author") or author,
                    "license": ov.get("license") or _format_hf_license(item, "See HF dataset card"),
                    "summary": ov.get("summary") or f"Official Hugging Face dataset {ds_id}.",
                    "official": classify_official(url, entry_id),
                }
            )
            existing_url_keys.add(url_key)

        models_url = f"{HF_API_BASE}/models?author={urllib.parse.quote(author)}&limit=1000"
        for item in _http_get_json(models_url, headers=headers, timeout=25):
            if item.get("private") or item.get("gated"):
                continue
            model_id = item.get("id", "")
            if not model_id:
                continue
            if any(pat.search(model_id) for pat in exclude_patterns):
                continue
            url = f"https://huggingface.co/{model_id}"
            url_key = normalize_url_key(url)
            if url_key in existing_url_keys:
                continue
            ov = overrides.get(model_id.lower(), {})
            entry_id = _unique_id(ov.get("id") or f"hf-{model_id.replace('/', '-')}", existing_ids)
            discovered.append(
                {
                    "id": entry_id,
                    "title": ov.get("title") or model_id,
                    "category": ov.get("category") or default_category,
                    "kind": ov.get("kind") or "model",
                    "url": url,
                    "author": ov.get("author") or author,
                    "license": ov.get("license") or _format_hf_license(item, "See HF model card"),
                    "summary": ov.get("summary") or f"Official Hugging Face model {model_id}.",
                    "official": classify_official(url, entry_id),
                }
            )
            existing_url_keys.add(url_key)
    return discovered


def _match_section_category(heading_stack: Sequence[str], section_map: Mapping[str, str]) -> str:
    for heading in reversed(heading_stack):
        lower = heading.lower()
        for keyword, category in section_map.items():
            if keyword.lower() in lower and category in CATEGORY_SET:
                return category
    return "competitions-milestones-community"


def discover_community_projects(
    config: Mapping[str, Any],
    existing_url_keys: set[str],
    existing_repo_keys: set[str],
    existing_ids: set[str],
    token: str | None,
) -> list[dict[str, Any]]:
    """Discover new community links from ``ScrollPrize/villa`` community projects markdown."""
    src = config.get("community_projects_source")
    if not src:
        return []

    repo = src["repo"]
    path = src["path"]
    ignored_keys = {normalize_url_key(u) for u in (src.get("ignored_community_urls") or [])}
    ignored_substrings = tuple(src.get("ignored_url_substrings") or [])
    section_map = src.get("section_category_map") or {}
    overrides = {normalize_url_key(k): v for k, v in (src.get("overrides") or {}).items()}

    api_url = f"{GITHUB_API_BASE}/repos/{repo}/contents/{path}"
    obj = _http_get_json(api_url, headers=_github_headers(token), timeout=25)
    content = base64.b64decode(obj["content"]).decode("utf-8")

    discovered: list[dict[str, Any]] = []
    heading_stack: list[str] = []
    for line in content.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            level = len(stripped) - len(stripped.lstrip("#"))
            title = stripped[level:].strip()
            heading_stack = heading_stack[: max(0, level - 1)]
            heading_stack.append(title)
            continue

        for match in _MARKDOWN_LINK_RE.finditer(line):
            label, url = match.group(1).strip(), match.group(2).strip()
            if any(sub in url for sub in ignored_substrings):
                continue
            url_key = normalize_url_key(url)
            if url_key in ignored_keys or url_key in existing_url_keys:
                continue

            target_kind, target_val = parse_url_target(url, "tool")
            if target_kind == "github_repo" and target_val:
                repo_key = normalize_repo_key(target_val)
                if repo_key in existing_repo_keys:
                    continue

            ov = overrides.get(url_key, {})
            default_cat = _match_section_category(heading_stack, section_map)
            category = ov.get("category") or default_cat
            if category not in CATEGORY_SET:
                category = "competitions-milestones-community"

            author = ov.get("author") or "Vesuvius Challenge Community"
            license_str = ov.get("license") or "Unspecified"
            summary = ov.get("summary") or f"Community resource listed in ScrollPrize community projects: {label}."
            entry_kind = ov.get("kind") or "tool"
            if target_kind == "github_repo" and target_val and not ov:
                owner, name = target_val.split("/", 1)
                author = owner
                try:
                    repo_obj = _http_get_json(
                        f"{GITHUB_API_BASE}/repos/{owner}/{name}",
                        headers=_github_headers(token),
                        timeout=15,
                    )
                    if repo_obj.get("archived"):
                        continue
                    license_str = _format_spdx_license(repo_obj, "Unspecified")
                    desc = (repo_obj.get("description") or "").strip()
                    if desc:
                        summary = desc
                except (urllib.error.URLError, TimeoutError, ValueError):
                    continue

            raw_id = ov.get("id") or (target_val.split("/", 1)[1] if target_kind == "github_repo" and target_val else label)
            entry_id = _unique_id(raw_id, existing_ids)
            discovered.append(
                {
                    "id": entry_id,
                    "title": ov.get("title") or label,
                    "category": category,
                    "kind": entry_kind,
                    "url": url,
                    "author": author,
                    "license": license_str,
                    "summary": summary,
                    "official": classify_official(url, entry_id),
                }
            )
            existing_url_keys.add(url_key)
            if target_kind == "github_repo" and target_val:
                existing_repo_keys.add(normalize_repo_key(target_val))
    return discovered


def _canonicalize_entry(entry: Mapping[str, Any], metrics: Mapping[str, Any]) -> dict[str, Any]:
    merged = dict(entry)
    merged["official"] = classify_official(str(entry["url"]), str(entry["id"]))
    for key, val in metrics.items():
        merged[key] = val
    return {key: merged[key] for key in ENTRY_KEY_ORDER}


def sync_catalog(
    entries: Sequence[Mapping[str, Any]],
    config: Mapping[str, Any],
    *,
    now: datetime,
    github_token: str | None = None,
    hf_token: str | None = None,
    skip_discovery: bool = False,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Run optional discovery, official classification, telemetry fetch, and sorting."""
    now_utc = now.astimezone(timezone.utc) if now.tzinfo else now.replace(tzinfo=timezone.utc)
    metrics_date = now_utc.date().isoformat()

    working: list[dict[str, Any]] = [dict(e) for e in entries]
    existing_ids = {str(e["id"]) for e in working}
    existing_url_keys = {normalize_url_key(str(e["url"])) for e in working}
    existing_repo_keys: set[str] = set()
    for e in working:
        t_kind, t_val = parse_url_target(str(e["url"]), str(e["kind"]))
        if t_kind == "github_repo" and t_val:
            existing_repo_keys.add(normalize_repo_key(t_val))

    added_entries: list[dict[str, Any]] = []
    if not skip_discovery:
        added_gh = discover_official_github_repos(
            config, existing_repo_keys, existing_ids, github_token
        )
        added_hf = discover_hf_resources(
            config, existing_url_keys, existing_ids, hf_token
        )
        added_community = discover_community_projects(
            config, existing_url_keys, existing_repo_keys, existing_ids, github_token
        )
        added_entries = added_gh + added_hf + added_community
        working.extend(added_entries)

    gh_repos: list[str] = []
    gh_prs: list[str] = []
    hf_targets: list[tuple[str, str]] = []
    entry_targets: list[tuple[str, str | None]] = []

    for e in working:
        t_kind, t_val = parse_url_target(str(e["url"]), str(e["kind"]))
        entry_targets.append((t_kind, t_val))
        if t_kind == "github_repo" and t_val:
            gh_repos.append(t_val)
        elif t_kind == "github_pr" and t_val:
            gh_prs.append(t_val)
        elif t_kind in {"hf_dataset", "hf_model"} and t_val:
            hf_targets.append((t_kind, t_val))

    repo_metrics = fetch_github_repo_metrics(gh_repos, github_token, now_utc)
    pr_metrics = fetch_github_pr_metrics(gh_prs, github_token, metrics_date)
    hf_metrics = fetch_hf_metrics(hf_targets, hf_token, metrics_date)

    final_entries: list[dict[str, Any]] = []
    missing_repos: list[str] = []
    for entry, (t_kind, t_val) in zip(working, entry_targets):
        if t_kind == "github_repo" and t_val:
            key = normalize_repo_key(t_val)
            m = repo_metrics.get(key, empty_metrics(metrics_date))
            if m["stars"] is None:
                missing_repos.append(t_val)
        elif t_kind == "github_pr" and t_val:
            repo_part, num_str = t_val.rsplit("#", 1)
            key = f"{normalize_repo_key(repo_part)}#{num_str}"
            m = pr_metrics.get(key, empty_metrics(metrics_date))
        elif t_kind in {"hf_dataset", "hf_model"} and t_val:
            m = hf_metrics.get((t_kind, t_val), empty_metrics(metrics_date))
        else:
            m = empty_metrics(metrics_date)
        final_entries.append(_canonicalize_entry(entry, m))

    final_entries.sort(key=entry_sort_key)

    report = {
        "total": len(final_entries),
        "official_count": sum(1 for e in final_entries if e["official"]),
        "added_ids": [e["id"] for e in added_entries],
        "missing_github_repos": sorted(set(missing_repos)),
        "metrics_updated_at": metrics_date,
    }
    return final_entries, report


def render_catalog_json(entries: Sequence[Mapping[str, Any]]) -> str:
    """Serialize catalog entries as canonical 2-space UTF-8 JSON with trailing newline."""
    return json.dumps(list(entries), indent=2, ensure_ascii=False) + "\n"


def build_parser() -> argparse.ArgumentParser:
    """Create the argument parser for ``sync_ecosystem.py``."""
    parser = argparse.ArgumentParser(
        description="Sync ecosystem telemetry and auto-curate Awesome Project Vesuvius."
    )
    parser.add_argument(
        "--catalog",
        type=Path,
        default=Path("catalog/resources.json"),
        help="Path to catalog JSON file (default: catalog/resources.json).",
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("catalog/curation_config.json"),
        help="Path to curation config JSON file (default: catalog/curation_config.json).",
    )
    parser.add_argument(
        "--write",
        action="store_true",
        help="Write the updated catalog back to --catalog.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit non-zero if --catalog differs from the freshly synced output.",
    )
    parser.add_argument(
        "--skip-discovery",
        action="store_true",
        help="Refresh metrics and official flags without discovering new resources.",
    )
    parser.add_argument(
        "--now",
        default=None,
        help="Override current UTC timestamp with an ISO-8601 string.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point."""
    args = build_parser().parse_args(argv)
    now = parse_now_arg(args.now)

    entries = json.loads(args.catalog.read_text(encoding="utf-8"))
    config = json.loads(args.config.read_text(encoding="utf-8"))
    github_token = resolve_github_token()
    hf_token = resolve_hf_token()

    updated, report = sync_catalog(
        entries,
        config,
        now=now,
        github_token=github_token,
        hf_token=hf_token,
        skip_discovery=args.skip_discovery,
    )
    rendered = render_catalog_json(updated)
    original = args.catalog.read_text(encoding="utf-8")

    if args.write:
        args.catalog.write_text(rendered, encoding="utf-8")
        print(
            f"WROTE {args.catalog}: total={report['total']} "
            f"official={report['official_count']} added={len(report['added_ids'])} "
            f"missing_gh={len(report['missing_github_repos'])}"
        )
    else:
        print(
            f"SYNC REPORT: total={report['total']} "
            f"official={report['official_count']} added={len(report['added_ids'])} "
            f"missing_gh={len(report['missing_github_repos'])}"
        )

    if report["added_ids"]:
        print("Added IDs:", ", ".join(report["added_ids"]))
    if report["missing_github_repos"]:
        print("Missing/null GitHub repos:", ", ".join(report["missing_github_repos"]))

    if args.check and rendered != original:
        print(f"DRIFT: {args.catalog} differs from synced output.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
