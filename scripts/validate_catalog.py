# SPDX-License-Identifier: MIT
# Copyright (c) 2027 Madison Hope Steiner (mh0pe)
"""Stdlib-only validator and query CLI for Awesome Project Vesuvius."""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys
from typing import Sequence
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


def load_catalog(catalog_path: Path) -> list[dict[str, str]]:
    """Load catalog JSON and verify it is a list."""
    raw = json.loads(catalog_path.read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        raise ValueError(f"{catalog_path}: expected top-level JSON array")
    return raw


def validate_catalog_entries(entries: Sequence[object]) -> list[str]:
    """Validate schema, uniqueness, enums, and URLs for all catalog entries."""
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

        missing = [field for field in REQUIRED_FIELDS if field not in entry]
        if missing:
            errors.append(f"{label}: missing required field(s): {', '.join(missing)}")
            continue

        for field in REQUIRED_FIELDS:
            val = entry[field]
            if not isinstance(val, str) or not val.strip():
                errors.append(f"{label}.{field}: must be a non-empty string")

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


def _url_present_in_text(url: str, text: str) -> bool:
    """Return True if ``url`` appears as a complete URL token in ``text``."""
    pattern = re.escape(url) + r'(?=[\s)\]">\',|]|$)'
    return re.search(pattern, text) is not None


def validate_readme(readme_path: Path, entries: Sequence[dict[str, str]]) -> list[str]:
    """Validate README header lines, fences, links, anchors, and catalog coverage."""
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

    for entry in entries:
        url = entry.get("url", "")
        if isinstance(url, str) and url and not _url_present_in_text(url, text):
            entry_id = entry.get("id", "<unknown>")
            errors.append(f"{readme_path}: missing catalog URL for {entry_id!r}: {url}")

    return errors


def format_stats(entries: Sequence[dict[str, str]]) -> str:
    """Render deterministic summary statistics for the catalog."""
    cat_counts = Counter(e["category"] for e in entries)
    kind_counts = Counter(e["kind"] for e in entries)

    lines = [
        f"Total resources: {len(entries)}",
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
    entries: Sequence[dict[str, str]],
    category: str | None = None,
    kind: str | None = None,
) -> list[dict[str, str]]:
    """Filter catalog entries by optional ``category`` and ``kind``."""
    return [
        entry
        for entry in entries
        if (category is None or entry["category"] == category)
        and (kind is None or entry["kind"] == kind)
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
        help="Validate catalog schema, README rules, links, fences, and URL coverage.",
    )
    parser.add_argument(
        "--stats",
        action="store_true",
        help="Print deterministic resource counts by category and kind.",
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
        not args.stats and args.category is None and args.kind is None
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

    if args.category is not None or args.kind is not None:
        matched = filter_entries(entries, category=args.category, kind=args.kind)
        print(json.dumps(matched, indent=2, ensure_ascii=False))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
