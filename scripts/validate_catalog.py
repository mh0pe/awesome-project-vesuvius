# SPDX-License-Identifier: MIT
# Copyright (c) 2027 Madison Hope Steiner (mh0pe)
"""Stdlib-only validator and query CLI for Awesome Project Vesuvius."""
from __future__ import annotations

import argparse
from collections import Counter
from collections.abc import Mapping, Sequence
import datetime
import json
import math
from pathlib import Path
import re
import sys
from typing import Any
import urllib.parse

CATEGORIES: tuple[str, ...] = (
    "official-portals-open-data",
    "data-access-streaming-audits",
    "interactive-viewers-visualization",
    "segmentation-surface-tracing",
    "mesh-repair-cutting-flattening",
    "cross-scan-registration",
    "ink-detection-inference",
    "huggingface-models-datasets",
    "papyrology-fusion-controls",
    "formal-verification-reproducibility",
    "papers-preprints-reports",
    "competitions-milestones-community",
)

CATEGORY_SET = frozenset(CATEGORIES)

KINDS: tuple[str, ...] = (
    "portal",
    "tool",
    "viewer",
    "model",
    "dataset",
    "benchmark",
    "proof",
    "paper",
    "report",
    "competition",
    "community",
    "material",
)

KIND_SET = frozenset(KINDS)

REQUIRED_FIELDS: tuple[str, ...] = (
    "id",
    "title",
    "category",
    "kind",
    "url",
    "author",
    "license",
    "summary",
)

OFFICIAL_BADGE = "📜"
METRIC_DATE_FIELDS: tuple[str, ...] = ("last_release_date", "last_merge_date")
PR_STALE_WINDOWS: tuple[tuple[str, int], ...] = (
    ("pr_stale_days_7d", 7),
    ("pr_stale_days_30d", 30),
    ("pr_stale_days_90d", 90),
    ("pr_stale_days_365d", 365),
)
PR_STALE_FIELDS: tuple[str, ...] = tuple(f for f, _ in PR_STALE_WINDOWS)
REQUIRED_ENTRY_KEYS: frozenset[str] = frozenset(
    (
        *REQUIRED_FIELDS,
        "official",
        *METRIC_DATE_FIELDS,
        *PR_STALE_FIELDS,
        "stars",
        "metrics_updated_at",
    )
)

_OFFICIAL_LOOKALIKE_SUBSTRINGS: tuple[str, ...] = (
    "/pull/",
    "/issues/",
    "/community-uploads/",
    "/bruniss-uploads/",
    "/discussion/",
    "kaggle.com/code/",
    "kaggle.com/datasets/",
    "github.com/mh0pe/",
    "huggingface.co/mh0pe/",
)

REQUIRED_LINE_1_PREFIX = "# Awesome Project Vesuvius"
CANONICAL_CROSSLINK_BAR = (
    "*Part of my **Vesuvius Challenge** open-source portfolio: "
    "[vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) · "
    "[fast-ink-maps](https://github.com/mh0pe/fast-ink-maps) · "
    "[vesuvius-accelerators](https://github.com/mh0pe/vesuvius-accelerators) · "
    "[vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill) · "
    "[marks-between-scans](https://github.com/mh0pe/marks-between-scans) · "
    "[cut-and-rejoin](https://github.com/mh0pe/cut-and-rejoin) · "
    "[faster-herculex](https://github.com/mh0pe/faster-herculex) · "
    "[**awesome-project-vesuvius**](https://github.com/mh0pe/awesome-project-vesuvius) · "
    "[Research Preprints](https://github.com/mh0pe/vesuvius-worklog/tree/main/papers)*"
)

_ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_FENCE_OPEN_RE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
_HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*$")
_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def is_valid_http_url(url: str) -> bool:
    """Return True if ``url`` is a syntactically valid http(s) URL with a dotted host."""
    if not url or any(ch.isspace() or ord(ch) < 32 for ch in url):
        return False
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme not in {"http", "https"}:
        return False
    host = parsed.hostname
    if not host or "." not in host:
        return False
    if host.startswith(".") or host.endswith(".") or ".." in host:
        return False
    return True


def is_valid_iso_date(val: str) -> bool:
    """Return True if ``val`` is a real ``YYYY-MM-DD`` calendar date."""
    if not _DATE_RE.match(val):
        return False
    try:
        datetime.date.fromisoformat(val)
    except ValueError:
        return False
    return True


def _date_desc_key(val: str | None) -> tuple[int, int]:
    if val is None:
        return (1, 0)
    return (0, -int(val.replace("-", "")))


def _float_asc_key(val: float | None) -> tuple[int, float]:
    if val is None:
        return (1, 0.0)
    return (0, float(val))


def _int_desc_key(val: int | None) -> tuple[int, int]:
    if val is None:
        return (1, 0)
    return (0, -int(val))


def entry_sort_key(entry: Mapping[str, object]) -> tuple[object, ...]:
    """Return the canonical deterministic sort key for a catalog entry."""
    return (
        CATEGORIES.index(str(entry["category"])),
        _date_desc_key(entry.get("last_release_date")),  # type: ignore[arg-type]
        _date_desc_key(entry.get("last_merge_date")),  # type: ignore[arg-type]
        _float_asc_key(entry.get("pr_stale_days_7d")),  # type: ignore[arg-type]
        _float_asc_key(entry.get("pr_stale_days_30d")),  # type: ignore[arg-type]
        _float_asc_key(entry.get("pr_stale_days_90d")),  # type: ignore[arg-type]
        _float_asc_key(entry.get("pr_stale_days_365d")),  # type: ignore[arg-type]
        _int_desc_key(entry.get("stars")),  # type: ignore[arg-type]
        0 if entry.get("official") is True else 1,
        str(entry["title"]).casefold(),
        str(entry["id"]),
    )


def github_slug(heading_md: str, seen: dict[str, int]) -> str:
    """Compute a GitHub-compatible heading anchor slug with duplicate suffixes."""
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", heading_md.strip())
    text = re.sub(r"[`*~]", "", text)
    text = text.lower()
    text = re.sub(r"[^\w\- ]", "", text)
    slug = text.replace(" ", "-")
    count = seen.get(slug, 0)
    seen[slug] = count + 1
    return slug if count == 0 else f"{slug}-{count}"


def load_catalog(catalog_path: Path) -> list[dict[str, Any]]:
    """Load catalog JSON and verify it is a list."""
    raw = json.loads(catalog_path.read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        raise ValueError(f"{catalog_path}: expected top-level JSON array")
    return raw


def validate_catalog_entries(entries: Sequence[object]) -> list[str]:
    """Validate exact 17-key schema, uniqueness, enums, URLs, guardrails, and sort order."""
    errors: list[str] = []
    if not entries:
        return ["catalog/resources.json must not be empty"]

    seen_ids: set[str] = set()
    seen_urls: set[str] = set()

    for idx, entry in enumerate(entries):
        label = f"entry[{idx}]"
        if not isinstance(entry, dict):
            errors.append(f"{label}: expected JSON object")
            continue

        keys = set(entry.keys())
        missing = sorted(REQUIRED_ENTRY_KEYS - keys)
        extra = sorted(keys - REQUIRED_ENTRY_KEYS)
        if missing:
            errors.append(f"{label}: missing required field(s): {', '.join(missing)}")
        if extra:
            errors.append(f"{label}: unexpected extra field(s): {', '.join(extra)}")
        if missing:
            continue

        for field in REQUIRED_FIELDS:
            val = entry[field]
            if not isinstance(val, str) or not val.strip():
                errors.append(f"{label}.{field}: must be a non-empty string")

        title = entry["title"]
        if isinstance(title, str) and OFFICIAL_BADGE in title:
            errors.append(f"{label}.title: must not contain {OFFICIAL_BADGE}")

        entry_id = entry["id"]
        if isinstance(entry_id, str) and entry_id.strip():
            if not _ID_RE.match(entry_id):
                errors.append(f"{label}.id: invalid slug {entry_id!r}")
            elif entry_id in seen_ids:
                errors.append(f"{label}.id: duplicate id {entry_id!r}")
            seen_ids.add(entry_id)

        category = entry["category"]
        if isinstance(category, str) and category.strip() and category not in CATEGORY_SET:
            errors.append(f"{label}.category: unknown category {category!r}")

        kind = entry["kind"]
        if isinstance(kind, str) and kind.strip() and kind not in KIND_SET:
            errors.append(f"{label}.kind: unknown kind {kind!r}")

        url = entry["url"]
        if isinstance(url, str) and url.strip():
            if not is_valid_http_url(url):
                errors.append(f"{label}.url: invalid http(s) URL {url!r}")
            elif url in seen_urls:
                errors.append(f"{label}.url: duplicate url {url!r}")
            seen_urls.add(url)

        official = entry["official"]
        if type(official) is not bool:
            errors.append(f"{label}.official: must be a boolean")
        elif official is True and isinstance(url, str):
            url_lower = url.lower()
            for marker in _OFFICIAL_LOOKALIKE_SUBSTRINGS:
                if marker in url_lower:
                    errors.append(
                        f"{label}.official: URL {url!r} matches non-official pattern {marker!r}"
                    )
                    break

        for field in METRIC_DATE_FIELDS:
            val = entry[field]
            if val is not None and (not isinstance(val, str) or not is_valid_iso_date(val)):
                errors.append(f"{label}.{field}: must be null or a valid YYYY-MM-DD date")

        for field, window_days in PR_STALE_WINDOWS:
            val = entry[field]
            if val is None:
                continue
            if (
                not isinstance(val, (int, float))
                or isinstance(val, bool)
                or not math.isfinite(val)
                or not (0.0 <= float(val) <= float(window_days))
            ):
                errors.append(
                    f"{label}.{field}: must be null or a finite number in [0, {window_days}]"
                )

        stars = entry["stars"]
        if stars is not None and (type(stars) is not int or stars < 0):
            errors.append(f"{label}.stars: must be null or a non-negative integer")

        updated_at = entry["metrics_updated_at"]
        if not isinstance(updated_at, str) or not is_valid_iso_date(updated_at):
            errors.append(f"{label}.metrics_updated_at: must be a valid YYYY-MM-DD date")

    if not errors:
        for idx in range(len(entries) - 1):
            cur = entries[idx]
            nxt = entries[idx + 1]
            if entry_sort_key(cur) > entry_sort_key(nxt):  # type: ignore[arg-type]
                errors.append(
                    f"entry[{idx}] ({cur['id']!r}) is out of order before "  # type: ignore[index]
                    f"entry[{idx + 1}] ({nxt['id']!r}) under canonical sort order"  # type: ignore[index]
                )
                break

    return errors


def _scan_markdown_headings_and_fences(
    path: Path,
) -> tuple[set[str], list[tuple[int, str]], list[str]]:
    """Return ``(slugs, non_fenced_lines, errors)`` for a Markdown file."""
    lines = path.read_text(encoding="utf-8").splitlines()
    seen: dict[str, int] = {}
    slugs: set[str] = set()
    non_fenced: list[tuple[int, str]] = []
    errors: list[str] = []

    in_fence = False
    fence_char = ""
    fence_len = 0
    fence_start = 0

    for lineno, line in enumerate(lines, 1):
        if not in_fence:
            match = _FENCE_OPEN_RE.match(line)
            if match:
                marker, info = match.group(1), match.group(2).strip()
                if not info:
                    errors.append(f"{path}:{lineno}: untagged code fence")
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
                fence_start = lineno
                continue
            hm = _HEADING_RE.match(line)
            if hm:
                slugs.add(github_slug(hm.group(1), seen))
            non_fenced.append((lineno, line))
        else:
            if re.match(rf"^\s*{re.escape(fence_char)}{{{fence_len},}}\s*$", line):
                in_fence = False

    if in_fence:
        errors.append(f"{path}:{fence_start}: unclosed code fence")

    return slugs, non_fenced, errors


def _find_url_match(url: str, text: str) -> re.Match[str] | None:
    """Return the first complete URL-token match for ``url`` in ``text``."""
    pattern = re.escape(url) + r'(?=[\s)\]">\',|]|$)'
    return re.search(pattern, text)


def _url_present_in_text(url: str, text: str) -> bool:
    """Return True if ``url`` appears as a complete URL token in ``text``."""
    return _find_url_match(url, text) is not None


def validate_readme(
    readme_path: Path,
    entries: Sequence[Mapping[str, Any]],
    *,
    check_render: bool = True,
) -> list[str]:
    """Validate README header lines, fences, links, anchors, ordering, badges, and render."""
    errors: list[str] = []
    root = readme_path.parent.resolve()
    text = readme_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    if not lines or not lines[0].startswith(REQUIRED_LINE_1_PREFIX):
        errors.append(
            f"{readme_path}:1: line 1 must start with {REQUIRED_LINE_1_PREFIX!r}"
        )

    if len(lines) < 3 or lines[2] != CANONICAL_CROSSLINK_BAR:
        errors.append(
            f"{readme_path}:3: line 3 must match the canonical 8-repo portfolio crosslink bar"
        )

    slugs, non_fenced, fence_errors = _scan_markdown_headings_and_fences(readme_path)
    errors.extend(fence_errors)

    slug_cache: dict[Path, set[str]] = {readme_path.resolve(): slugs}

    for lineno, line in non_fenced:
        clean = re.sub(r"`[^`]*`", "CODE", line)
        for raw_target in _LINK_RE.findall(clean):
            if raw_target.startswith(("http://", "https://", "mailto:")):
                continue
            if raw_target.startswith("#"):
                anchor = urllib.parse.unquote(raw_target[1:])
                if anchor not in slugs:
                    errors.append(f"{readme_path}:{lineno}: broken anchor #{anchor}")
                continue

            rel_part, _, frag = raw_target.partition("#")
            rel_path = urllib.parse.unquote(rel_part)
            resolved = (readme_path.parent / rel_path).resolve()
            if not resolved.is_relative_to(root):
                errors.append(
                    f"{readme_path}:{lineno}: relative link escapes repo root: {raw_target}"
                )
                continue
            if not resolved.exists():
                errors.append(
                    f"{readme_path}:{lineno}: missing relative link target: {raw_target}"
                )
                continue
            if frag and resolved.suffix.lower() == ".md":
                if resolved not in slug_cache:
                    target_slugs, _, target_errors = _scan_markdown_headings_and_fences(resolved)
                    slug_cache[resolved] = target_slugs
                    errors.extend(target_errors)
                anchor = urllib.parse.unquote(frag)
                if anchor not in slug_cache[resolved]:
                    errors.append(
                        f"{readme_path}:{lineno}: broken cross-file anchor {raw_target}"
                    )

    table_rows = [
        (lineno, line)
        for lineno, line in non_fenced
        if line.lstrip().startswith("|")
    ]
    prev_pos: tuple[int, int] | None = None

    for entry in entries:
        url = entry.get("url", "")
        entry_id = entry.get("id", "<unknown>")
        if not isinstance(url, str) or not url:
            continue

        official = entry.get("official")
        table_matches: list[tuple[int, int, str]] = []
        for lineno, line in table_rows:
            match = _find_url_match(url, line)
            if match is not None:
                table_matches.append((lineno, match.start(), line))
                if official is True and OFFICIAL_BADGE not in line:
                    errors.append(
                        f"{readme_path}:{lineno}: official entry {entry_id!r} missing "
                        f"{OFFICIAL_BADGE} badge in table row"
                    )
                elif official is False and OFFICIAL_BADGE in line:
                    errors.append(
                        f"{readme_path}:{lineno}: non-official entry {entry_id!r} must not "
                        f"have {OFFICIAL_BADGE} badge in table row"
                    )

        pos: tuple[int, int] | None = None
        if table_matches:
            pos = (table_matches[0][0], table_matches[0][1])
        else:
            for lineno, line in non_fenced:
                match = _find_url_match(url, line)
                if match is not None:
                    pos = (lineno, match.start())
                    break

        if pos is None:
            errors.append(f"{readme_path}: missing catalog URL for {entry_id!r}: {url}")
            continue

        if prev_pos is not None and pos <= prev_pos:
            errors.append(
                f"{readme_path}:{pos[0]}: catalog URL for {entry_id!r} appears out of order "
                f"(expected after line {prev_pos[0]})"
            )
        prev_pos = pos

    if check_render and not errors:
        try:
            from scripts.build_readme import render_readme
        except ImportError:
            from build_readme import render_readme  # type: ignore[no-redef]
        expected = render_readme(entries)
        if text != expected:
            errors.append(
                f"{readme_path}: README does not match deterministic render "
                "(run: python3 scripts/build_readme.py --write)"
            )

    return errors


def format_stats(entries: Sequence[Mapping[str, Any]]) -> str:
    """Render deterministic summary statistics for the catalog."""
    cat_counts = Counter(e["category"] for e in entries)
    kind_counts = Counter(e["kind"] for e in entries)
    official_count = sum(1 for e in entries if e.get("official") is True)

    lines = [
        f"Total resources: {len(entries)}",
        f"Official resources ({OFFICIAL_BADGE}): {official_count}",
        f"Categories: {len(cat_counts)}/{len(CATEGORIES)}",
        "By category:",
    ]
    for cat in CATEGORIES:
        lines.append(f"  {cat}: {cat_counts.get(cat, 0)}")
    lines.append("By kind:")
    for kind in KINDS:
        lines.append(f"  {kind}: {kind_counts.get(kind, 0)}")
    return "\n".join(lines)


def filter_entries(
    entries: Sequence[dict[str, Any]],
    category: str | None = None,
    kind: str | None = None,
    official_only: bool = False,
) -> list[dict[str, Any]]:
    """Filter catalog entries by optional ``category``, ``kind``, and ``official_only``."""
    return [
        entry
        for entry in entries
        if (category is None or entry["category"] == category)
        and (kind is None or entry["kind"] == kind)
        and (not official_only or entry.get("official") is True)
    ]


def build_parser() -> argparse.ArgumentParser:
    """Create the argument parser for ``validate_catalog.py``."""
    parser = argparse.ArgumentParser(
        description="Validate and query the Awesome Project Vesuvius catalog."
    )
    parser.add_argument(
        "--catalog",
        type=Path,
        default=Path("catalog/resources.json"),
        help="Path to catalog JSON file (default: catalog/resources.json).",
    )
    parser.add_argument(
        "--readme",
        type=Path,
        default=Path("README.md"),
        help="Path to README Markdown file (default: README.md).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate catalog schema, sort order, README rules, links, fences, and render.",
    )
    parser.add_argument(
        "--stats",
        action="store_true",
        help="Print deterministic resource counts by category, kind, and official badge.",
    )
    parser.add_argument(
        "--category",
        default=None,
        help="Filter catalog entries by exact category slug (outputs JSON).",
    )
    parser.add_argument(
        "--kind",
        default=None,
        help="Filter catalog entries by exact kind (outputs JSON).",
    )
    parser.add_argument(
        "--official-only",
        action="store_true",
        help="Filter catalog entries to official resources only (outputs JSON).",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point."""
    args = build_parser().parse_args(argv)

    if args.category is not None and args.category not in CATEGORY_SET:
        print(f"error: unknown category {args.category!r}", file=sys.stderr)
        return 2
    if args.kind is not None and args.kind not in KIND_SET:
        print(f"error: unknown kind {args.kind!r}", file=sys.stderr)
        return 2

    try:
        entries = load_catalog(args.catalog)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    do_check = args.check or (
        not args.stats
        and args.category is None
        and args.kind is None
        and not args.official_only
    )

    if do_check:
        errors = validate_catalog_entries(entries)
        if not errors:
            errors.extend(validate_readme(args.readme, entries))
        if errors:
            for err in errors:
                print(f"FAIL: {err}", file=sys.stderr)
            return 1
        print(f"OK: validated {len(entries)} resources across {len(CATEGORIES)} categories.")

    if args.stats:
        print(format_stats(entries))

    if args.category is not None or args.kind is not None or args.official_only:
        matched = filter_entries(
            entries,
            category=args.category,
            kind=args.kind,
            official_only=args.official_only,
        )
        print(json.dumps(matched, indent=2, ensure_ascii=False))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
