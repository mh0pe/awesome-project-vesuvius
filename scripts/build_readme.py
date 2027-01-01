# SPDX-License-Identifier: MIT
# Copyright (c) 2027 Madison Hope Steiner (mh0pe)
"""Deterministic stdlib-only README builder for Awesome Project Vesuvius."""
from __future__ import annotations

import argparse
from collections import defaultdict
from collections.abc import Mapping, Sequence
import difflib
from pathlib import Path
import re
import sys
from typing import Any

try:
    from scripts.validate_catalog import (
        CANONICAL_CROSSLINK_BAR,
        CATEGORIES,
        OFFICIAL_BADGE,
        entry_sort_key,
        format_stats,
        github_slug,
        load_catalog,
    )
except ImportError:
    from validate_catalog import (  # type: ignore[no-redef]
        CANONICAL_CROSSLINK_BAR,
        CATEGORIES,
        OFFICIAL_BADGE,
        entry_sort_key,
        format_stats,
        github_slug,
        load_catalog,
    )

CATEGORY_METADATA: tuple[tuple[str, str, str], ...] = (
    (
        "official-portals-open-data",
        "Official Portals, Open Data & Specifications",
        "Primary Vesuvius Challenge portals, open-data archives, the core `villa` monorepo, and official volumetric annotation cubes.",
    ),
    (
        "data-access-streaming-audits",
        "Data Access, Streaming, Compression & Open-Data Audits",
        "Libraries, chunk loaders, Zarr/OME-Zarr tooling, compression utilities, shared native kernels, and open-data integrity audits.",
    ),
    (
        "interactive-viewers-visualization",
        "Interactive Viewers, Cartography GUIs & 3D Visualization",
        "Desktop and browser viewers, manual annotation GUIs, slab browsers, and pipeline visualizers for scroll CT volumes and meshes.",
    ),
    (
        "segmentation-surface-tracing",
        "3D Segmentation, Surface Tracing & Winding Estimation",
        "Virtual unrolling toolkits, automatic sheet tracers, winding-number solvers, GPU MLS ports, training augmentations, and surface-prediction materials.",
    ),
    (
        "mesh-repair-cutting-flattening",
        "Mesh Repair, Layer-Switch Cutting, Joining & Flattening",
        "Tools for detecting self-intersections, repairing `tifxyz` metadata, cutting layer switches, joining patches, unmerging welds, and UV flattening.",
    ),
    (
        "cross-scan-registration",
        "Cross-Scan Registration & Volume Alignment",
        "Local and parametric registration pipelines aligning traced surfaces, labels, and point clouds across rebuilt or multi-energy CT scans.",
    ),
    (
        "ink-detection-inference",
        "Ink Detection Models & Accelerated Inference",
        "3D volumetric, segment-based, and fragment-based ink detectors, fast Rust/CUDA/single-fetch inference engines, and public prediction archives.",
    ),
    (
        "huggingface-models-datasets",
        "Hugging Face Models, Checkpoints & Surface Datasets",
        "Open model weights, Greek letter classifiers, surface-patch benchmarks, crosswalk tables, and traced-sheet atlases hosted on Hugging Face.",
    ),
    (
        "papyrology-fusion-controls",
        "Letter Recognition, Papyrology, Evidence Fusion & Controls",
        "Review workflows, log-odds fusion, control-gated hypothesis testing, validation harnesses, and topological-repair companion datasets.",
    ),
    (
        "formal-verification-reproducibility",
        "Formal Verification, Numerical Reproducibility & Audit Suites",
        "Lean 4 equivalence proofs, cross-device reproducibility audits, phantom contamination checks, compiler precision fixes, and validation suites.",
    ),
    (
        "papers-preprints-reports",
        "Research Papers, Preprints & Technical Reports",
        "Foundational papers, dissertation, technical reports, historical notes, and all 18 publication-cleared research preprints (Markdown, PDF, and LaTeX).",
    ),
    (
        "competitions-milestones-community",
        "Competitions, Milestones & Community",
        "Kaggle competitions, top-10 solution write-ups, official prize tracks, open-problems roadmaps, talks, and the community Discord.",
    ),
)

_ECOSYSTEM_MERMAID = """```mermaid
flowchart LR
    C1["1. Official Portals & Open Data"]
    C2["2. Data Access, Streaming & Audits"]
    C3["3. Viewers & 3D Visualization"]
    C4["4. 3D Segmentation & Tracing"]
    C5["5. Mesh Repair, Cut/Join & Flattening"]
    C6["6. Cross-Scan Registration"]
    C7["7. Ink Detection & Fast Inference"]
    C8["8. Hugging Face Models & Datasets"]
    C9["9. Papyrology, Fusion & Controls"]
    C10["10. Formal Proofs & Reproducibility"]
    C11["11. Papers, Preprints & Reports"]
    C12["12. Competitions & Community"]

    C1 --> C2 --> C3
    C2 --> C4 --> C5 --> C6 --> C7
    C4 --> C8
    C7 --> C8
    C7 --> C9
    C8 --> C9
    C5 --> C10
    C7 --> C10
    C9 --> C11
    C10 --> C11
    C12 -.-> C1
    C12 -.-> C7
    C12 -.-> C11
```"""

_PREPRINT_URL_RE = re.compile(
    r"^https://github\.com/mh0pe/vesuvius-worklog/blob/main/papers/([^/]+)\.md$"
)


def _escape_cell(text: str) -> str:
    """Collapse internal newlines to spaces and escape Markdown table pipes."""
    return " ".join(text.splitlines()).replace("|", r"\|").strip()


def _format_optional_date(val: object) -> str:
    return f"`{val}`" if isinstance(val, str) and val else "—"


def _format_stale_days(val: object) -> str:
    return f"{float(val):.1f}d" if isinstance(val, (int, float)) and not isinstance(val, bool) else "—"


def _format_stale_column(entry: Mapping[str, Any]) -> str:
    values = (
        entry.get("pr_stale_days_7d"),
        entry.get("pr_stale_days_30d"),
        entry.get("pr_stale_days_90d"),
        entry.get("pr_stale_days_365d"),
    )
    if all(v is None for v in values):
        return "—"
    return " / ".join(_format_stale_days(v) for v in values)


def _format_stars(val: object) -> str:
    return f"{val:,}" if type(val) is int else "—"


def _render_entry_row(entry: Mapping[str, Any]) -> str:
    title = _escape_cell(str(entry["title"]))
    url = str(entry["url"])
    author = _escape_cell(str(entry["author"]))
    license_str = _escape_cell(str(entry["license"]))
    summary = _escape_cell(str(entry["summary"]))

    preprint_match = _PREPRINT_URL_RE.match(url)
    if preprint_match:
        slug = preprint_match.group(1)
        summary = (
            f"{summary} ([MD]({url}) · "
            f"[PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/{slug}.pdf) · "
            f"[TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/{slug}.tex))"
        )

    prefix = f"{OFFICIAL_BADGE} " if entry.get("official") is True else ""
    resource = f"{prefix}**[{title}]({url})** *({author} · {license_str})*"
    last_release = _format_optional_date(entry.get("last_release_date"))
    last_merge = _format_optional_date(entry.get("last_merge_date"))
    pr_stale = _format_stale_column(entry)
    stars = _format_stars(entry.get("stars"))
    return f"| {resource} | {last_release} | {last_merge} | {pr_stale} | {stars} | {summary} |"


def render_readme(entries: Sequence[Mapping[str, Any]]) -> str:
    """Render the full deterministic ``README.md`` from catalog entries."""
    if not entries:
        raise ValueError("Cannot render README from an empty catalog")

    sorted_entries = sorted(entries, key=entry_sort_key)
    by_category: dict[str, list[Mapping[str, Any]]] = defaultdict(list)
    for entry in sorted_entries:
        by_category[str(entry["category"])].append(entry)

    official_count = sum(1 for e in sorted_entries if e.get("official") is True)
    snapshot_date = max(str(e["metrics_updated_at"]) for e in sorted_entries)
    stats_block = format_stats(sorted_entries)

    seen_slugs: dict[str, int] = {}
    eco_slug = github_slug("Ecosystem Map", seen_slugs)
    overview_slug = github_slug("Catalog Overview", seen_slugs)
    github_slug("Contents", seen_slugs)
    toc_categories: list[tuple[str, str, int]] = []
    for cat_slug, heading, _ in CATEGORY_METADATA:
        anchor = github_slug(heading, seen_slugs)
        toc_categories.append((heading, anchor, len(by_category[cat_slug])))
    auto_slug = github_slug("Automated Official Curation", seen_slugs)
    cli_slug = github_slug("Catalog CLI & Validation", seen_slugs)
    docker_slug = github_slug("Docker", seen_slugs)
    contrib_slug = github_slug("Contributing", seen_slugs)
    license_slug = github_slug("License & Attribution", seen_slugs)

    lines: list[str] = [
        "# Awesome Project Vesuvius [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
        "",
        CANONICAL_CROSSLINK_BAR,
        "",
        "[![CI](https://github.com/mh0pe/awesome-project-vesuvius/actions/workflows/ci.yml/badge.svg)](https://github.com/mh0pe/awesome-project-vesuvius/actions/workflows/ci.yml)",
        "[![Sync Ecosystem](https://github.com/mh0pe/awesome-project-vesuvius/actions/workflows/sync-ecosystem.yml/badge.svg)](https://github.com/mh0pe/awesome-project-vesuvius/actions/workflows/sync-ecosystem.yml)",
        "[![Coverage](assets/coverage.svg)](https://github.com/mh0pe/awesome-project-vesuvius/actions/workflows/ci.yml)",
        "[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)",
        "[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776AB.svg)](https://www.python.org/)",
        "[![Commitizen: 2027.1.a](https://img.shields.io/badge/Commitizen-2027.1.a-purple.svg)](pyproject.toml)",
        "",
        "A curated, machine-validated catalog of open-source software, viewers, models, Hugging Face datasets, formal verification proofs, research preprints, and competition write-ups for the [Vesuvius Challenge](https://scrollprize.org/) — reading the carbonized Herculaneum papyri from X-ray micro-CT.",
        "",
        "This repository **complements** the official [`scrollprize.org/community_projects`](https://scrollprize.org/community_projects) directory (`ScrollPrize/villa`'s Awesome Scroll Tools page) by additionally indexing **Hugging Face models, weights, and surface datasets**, **arXiv papers and 18 research preprints** (`MD · PDF · TeX`), **cross-scan registration pipelines**, **formal verification & Lean 4 proof suites**, **late-2026 / January 2027 accelerators and repair tools**, and a structured, schema-checked JSON registry ([`catalog/resources.json`](catalog/resources.json)) verified on every commit by [`scripts/validate_catalog.py`](scripts/validate_catalog.py) and rendered deterministically by [`scripts/build_readme.py`](scripts/build_readme.py).",
        "",
        f"> **Hygiene & Scope:** Every entry links strictly to a verified public resource. No private paths, credentials, raw CT arrays, third-party model weights, sealed-scroll coordinates, or unpublished papyrus readings are included. Official releases carry the {OFFICIAL_BADGE} badge, and automated curation syncs daily from `ScrollPrize`, `educelab`, and Hugging Face `scrollprize`. Two malformed upstream GitHub links from the community catalog snapshot (`lcparker/synthetic-pages` and `lcparker/Mask3D`) are corrected here; broken empty rows and third-party OneDrive links are omitted.",
        "",
        f"> **Sorting, Metrics & Official {OFFICIAL_BADGE} Legend**",
        ">",
        "> - **Deterministic sort order** within every category: `last_release_date` DESC → `last_merge_date` DESC → avg PR stale days (`7d / 30d / 90d / 365d`) ASC → `stars` DESC → official → title → id (`—` sorts last).",
        "> - **Window-bounded PR staleness:** For PRs open during `[T - W, T]`, each column reports the average days spent unresolved inside `[T - W, T]`, bounded in `[0, W]` (`—` when zero PRs overlapped window `W`).",
        f"> - **Official badge ({OFFICIAL_BADGE}):** Marks official organizational releases (`ScrollPrize`, `scrollprize.org`, `educelab`, `huggingface.co/scrollprize`, `dl.ash2txt.org/full-scrolls`, official Kaggle/Discord/YouTube, and the mandatory EduceLab citation `arXiv:2304.02084`).",
        f"> - **Metrics snapshot date:** `{snapshot_date}` (refreshed daily by [`scripts/sync_ecosystem.py`](scripts/sync_ecosystem.py)).",
        "",
        "## Ecosystem Map",
        "",
        _ECOSYSTEM_MERMAID,
        "",
        "## Catalog Overview",
        "",
        f"The catalog currently tracks **{len(sorted_entries)} verified public resources** (**{official_count} official {OFFICIAL_BADGE}**) across **{len(CATEGORIES)}/{len(CATEGORIES)} categories** (metrics snapshot: `{snapshot_date}`). Every URL in [`catalog/resources.json`](catalog/resources.json) is rendered in canonical sorted order below and verified automatically in CI.",
        "",
        "## Contents",
        "",
        f"- [Ecosystem Map](#{eco_slug})",
        f"- [Catalog Overview](#{overview_slug})",
    ]

    for heading, anchor, count in toc_categories:
        lines.append(f"  - [{heading}](#{anchor}) ({count})")

    lines.extend(
        [
            f"- [Automated Official Curation](#{auto_slug})",
            f"- [Catalog CLI & Validation](#{cli_slug})",
            f"- [Docker](#{docker_slug})",
            f"- [Contributing](#{contrib_slug})",
            f"- [License & Attribution](#{license_slug})",
        ]
    )

    for cat_slug, heading, description in CATEGORY_METADATA:
        lines.extend(
            [
                "",
                f"## {heading}",
                "",
                description,
                "",
                "| Resource | Last Release | Last Merge | Avg PR Stale (7 / 30 / 90 / 365d) | ★ Stars | Summary |",
                "| --- | :---: | :---: | :---: | ---: | --- |",
            ]
        )
        for entry in by_category[cat_slug]:
            lines.append(_render_entry_row(entry))

    lines.extend(
        [
            "",
            "## Automated Official Curation",
            "",
            f"[`scripts/sync_ecosystem.py`](scripts/sync_ecosystem.py) runs daily at `06:17 UTC` (and on `workflow_dispatch`) via [`.github/workflows/sync-ecosystem.yml`](.github/workflows/sync-ecosystem.yml) to refresh repository metrics and discover new official releases from four upstream sources:",
            "",
            "1. **`ScrollPrize` GitHub org** — official repositories, releases, merges, PR staleness, and stars.",
            "2. **`educelab` GitHub org** — foundational EduceLab virtual unwrapping and ink-detection tooling.",
            "3. **Hugging Face `scrollprize`** — official model cards and open surface datasets.",
            "4. **`ScrollPrize/villa:scrollprize.org/docs/20_community_projects.md`** — newly awarded community directory entries.",
            "",
            "Denylists, category pins, and explicit overrides live in [`catalog/curation_config.json`](catalog/curation_config.json). Filtering out scratch checkpoints, adding arXiv preprints, indexing Discord discoveries, and verifying non-official community entries remain human-curated via pull requests.",
            "",
            "## Catalog CLI & Validation",
            "",
            f"[`scripts/validate_catalog.py`](scripts/validate_catalog.py) is a zero-dependency Python 3.12+ validator and query CLI. It checks the exact 17-key schema, canonical sort order, official {OFFICIAL_BADGE} lookalike guardrails, slug and URL uniqueness, dotted `http(s)` URL syntax, `README.md` header and crosslink bar rules, tagged and closed Markdown code fences, GitHub-compatible `#anchor` and relative links, exact table-row ordering and badge consistency, and deterministic rendering against [`scripts/build_readme.py`](scripts/build_readme.py).",
            "",
            "```bash",
            "# Run full validation suite (schema, sort order, links, badges, render)",
            "python3 scripts/validate_catalog.py --check",
            "",
            "# Check or regenerate README.md deterministically",
            "python3 scripts/build_readme.py --check",
            "python3 scripts/build_readme.py --write",
            "",
            "# Refresh official sources and repo metrics",
            "python3 scripts/sync_ecosystem.py --write",
            "",
            "# Print deterministic catalog statistics",
            "python3 scripts/validate_catalog.py --stats",
            "",
            "# Query by category, resource kind, or official badge (outputs JSON)",
            "python3 scripts/validate_catalog.py --category huggingface-models-datasets",
            "python3 scripts/validate_catalog.py --kind proof",
            "python3 scripts/validate_catalog.py --official-only",
            "python3 scripts/validate_catalog.py --category ink-detection-inference --kind tool",
            "```",
            "",
            "Exact verbatim output of `python3 scripts/validate_catalog.py --stats` (verified automatically by CI):",
            "",
            "```text",
            stats_block,
            "```",
            "",
            "## Docker",
            "",
            "Run the self-contained Python 3.12 test and validation container via [`Dockerfile`](Dockerfile):",
            "",
            "```bash",
            "docker build -t awesome-project-vesuvius:ci .",
            "docker run --rm awesome-project-vesuvius:ci",
            "```",
            "",
            "## Contributing",
            "",
            "Contributions are welcome! Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) before opening a pull request. Every resource belongs in [`catalog/resources.json`](catalog/resources.json) in canonical sort order, after which `python3 scripts/build_readme.py --write` regenerates `README.md`. All PRs must pass `validate_catalog.py --check`, `build_readme.py --check`, `pytest` (`>= 95%` coverage), Commitizen checks, and Docker verification.",
            "",
            "## License & Attribution",
            "",
            "This catalog, validator CLI, builder, tests, and documentation are released under the **MIT License** ([`LICENSE`](LICENSE)). Individual linked repositories, datasets, and model weights carry their respective upstream licenses.",
            "",
            "Scroll-derived datasets and references follow [Vesuvius Challenge Open Data](https://scrollprize.org/data) (**CC BY-NC 4.0**). Mandatory foundational citation:",
            "",
            "> Stephen Parsons, C. Seth Parker, Christy Chapman, Mami Hayashida, and W. Brent Seales. 2023. *EduceLab-Scrolls: Verifiable Recovery of Text from Herculaneum Papyri Using X-ray CT.* arXiv:2304.02084. https://arxiv.org/abs/2304.02084",
            "",
        ]
    )

    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    """Create the argument parser for ``build_readme.py``."""
    parser = argparse.ArgumentParser(
        description="Render or verify README.md deterministically from catalog/resources.json."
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
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--write",
        action="store_true",
        help="Write rendered README.md to disk.",
    )
    mode.add_argument(
        "--check",
        action="store_true",
        help="Verify README.md matches the deterministic render (default).",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point."""
    args = build_parser().parse_args(argv)

    try:
        entries = load_catalog(args.catalog)
        rendered = render_readme(entries)
    except (OSError, ValueError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if args.write:
        args.readme.write_text(rendered, encoding="utf-8")
        print(f"Wrote {args.readme} ({len(entries)} resources).")
        return 0

    try:
        actual = args.readme.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if actual != rendered:
        diff = list(
            difflib.unified_diff(
                actual.splitlines(),
                rendered.splitlines(),
                fromfile=str(args.readme),
                tofile="rendered",
                lineterm="",
            )
        )
        print(
            f"FAIL: {args.readme} is out of date (run: python3 scripts/build_readme.py --write).",
            file=sys.stderr,
        )
        for line in diff[:30]:
            print(line, file=sys.stderr)
        if len(diff) > 30:
            print(f"... ({len(diff) - 30} more diff lines)", file=sys.stderr)
        return 1

    print(f"OK: {args.readme} matches deterministic render ({len(entries)} resources).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
