"""Comprehensive unit and CLI tests for scripts.validate_catalog."""
from __future__ import annotations

import json
import math
from pathlib import Path
import subprocess
import sys

import pytest

from scripts import build_readme as br
from scripts import validate_catalog as vc

REPO_ROOT = Path(__file__).resolve().parent.parent


def _make_entry(**overrides: object) -> dict[str, object]:
    base: dict[str, object] = {
        "id": "sample-tool",
        "title": "Sample Tool",
        "category": "official-portals-open-data",
        "kind": "tool",
        "url": "https://example.org/sample-tool",
        "author": "Example Author",
        "license": "MIT",
        "summary": "A concise synthetic tool entry.",
        "official": False,
        "last_release_date": None,
        "last_merge_date": None,
        "pr_stale_days_7d": None,
        "pr_stale_days_30d": None,
        "pr_stale_days_90d": None,
        "pr_stale_days_365d": None,
        "stars": None,
        "metrics_updated_at": "2027-01-01",
    }
    base.update(overrides)
    return base


def _write_valid_workspace(
    tmp_path: Path,
    entries: list[dict[str, object]] | None = None,
    extra_md: str = "",
    *,
    as_table: bool = False,
) -> tuple[Path, Path]:
    if entries is None:
        entries = [_make_entry()]
    catalog_path = tmp_path / "resources.json"
    catalog_path.write_text(json.dumps(entries, indent=2), encoding="utf-8")

    if as_table:
        rows = [
            "| Resource | Last Release | Last Merge | Avg PR Stale | Stars | Summary |",
            "| --- | :---: | :---: | :---: | ---: | --- |",
        ]
        for e in entries:
            if isinstance(e.get("url"), str):
                prefix = f"{vc.OFFICIAL_BADGE} " if e.get("official") is True else ""
                rows.append(
                    f"| {prefix}**[{e['title']}]({e['url']})** | — | — | — | — | {e['summary']} |"
                )
        body = "\n".join(rows)
    else:
        body = "\n".join(
            f"- [{e['title']}]({e['url']})" for e in entries if isinstance(e.get("url"), str)
        )

    readme_lines = [
        "# Awesome Project Vesuvius [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)",
        "",
        vc.CANONICAL_CROSSLINK_BAR,
        "",
        "## Overview",
        "",
        "- [Entries](#entries)",
        "- [Entries](#entries-1)",
        "",
        "## Entries",
        "",
        body,
        "",
        "## Entries",
        "",
        "```text",
        "ok",
        "```",
        "",
        extra_md,
    ]
    readme_path = tmp_path / "README.md"
    readme_path.write_text("\n".join(readme_lines), encoding="utf-8")
    return catalog_path, readme_path


def test_real_repository_catalog_and_readme_pass():
    assert vc.main(["--check", "--stats"]) == 0


def test_real_repository_stats_and_render_match_readme_verbatim():
    entries = vc.load_catalog(REPO_ROOT / "catalog" / "resources.json")
    stats = vc.format_stats(entries)
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    expected_block = f"```text\n{stats}\n```"
    assert expected_block in readme
    assert f"Official resources ({vc.OFFICIAL_BADGE}): " in stats
    assert readme == br.render_readme(entries)


def test_is_valid_http_url_cases():
    for good in (
        "https://github.com/mh0pe/awesome-project-vesuvius",
        "http://dl.ash2txt.org/bruniss-uploads/",
        "https://example.org/a/b?c=1#frag",
    ):
        assert vc.is_valid_http_url(good) is True

    for bad in (
        "",
        "ftp://example.org/file",
        "https://localhost/path",
        "https://lcparker/Mask3D",
        "https://example.org/with space",
        "https://.example.org/",
        "https://example.org./",
        "https://example..org/",
        "https://example.org/\nnewline",
    ):
        assert vc.is_valid_http_url(bad) is False


def test_is_valid_iso_date_cases():
    for good in ("2026-01-01", "2024-02-29", "2027-12-31"):
        assert vc.is_valid_iso_date(good) is True
    for bad in (
        "",
        "2026-02-30",
        "2025-02-29",
        "2026-13-01",
        "2026-00-10",
        "2026-1-1",
        "2026-01-01T00:00:00Z",
        "not-a-date",
    ):
        assert vc.is_valid_iso_date(bad) is False


def test_github_slug_duplicates_and_punctuation():
    seen: dict[str, int] = {}
    assert vc.github_slug("Official Portals, Open Data & Specifications", seen) == (
        "official-portals-open-data--specifications"
    )
    assert vc.github_slug("[Link Title](https://example.org) `v1`", seen) == "link-title-v1"
    assert vc.github_slug("Overview", seen) == "overview"
    assert vc.github_slug("Overview", seen) == "overview-1"


def test_validate_catalog_schema_17_keys_and_types():
    assert len(vc.REQUIRED_ENTRY_KEYS) == 17
    assert vc.validate_catalog_entries([_make_entry()]) == []
    assert "must not be empty" in vc.validate_catalog_entries([])[0]

    non_dict = vc.validate_catalog_entries(["not-an-object"])
    assert any("expected JSON object" in e for e in non_dict)

    missing_fields = vc.validate_catalog_entries([{"id": "only-id"}])
    assert any("missing required field(s):" in e for e in missing_fields)

    extra = _make_entry(unexpected_key="boom")
    extra_errs = vc.validate_catalog_entries([extra])
    assert any("unexpected extra field(s): unexpected_key" in e for e in extra_errs)

    blank_fields = vc.validate_catalog_entries([_make_entry(summary="   ", author=123)])
    assert any(".summary: must be a non-empty string" in e for e in blank_fields)
    assert any(".author: must be a non-empty string" in e for e in blank_fields)

    badge_in_title = vc.validate_catalog_entries([_make_entry(title=f"Bad {vc.OFFICIAL_BADGE} Title")])
    assert any(f"must not contain {vc.OFFICIAL_BADGE}" in e for e in badge_in_title)

    bad_slug = vc.validate_catalog_entries([_make_entry(id="Bad Slug!")])
    assert any("invalid slug" in e for e in bad_slug)

    dup_id_url = vc.validate_catalog_entries(
        [
            _make_entry(id="dup", url="https://example.org/dup"),
            _make_entry(id="dup", url="https://example.org/dup"),
        ]
    )
    assert any("duplicate id" in e for e in dup_id_url)
    assert any("duplicate url" in e for e in dup_id_url)

    bad_enum_and_url = vc.validate_catalog_entries(
        [
            _make_entry(
                category="no-such-category",
                kind="no-such-kind",
                url="https://lcparker/synthetic-pages",
            )
        ]
    )
    assert any("unknown category" in e for e in bad_enum_and_url)
    assert any("unknown kind" in e for e in bad_enum_and_url)
    assert any("invalid http(s) URL" in e for e in bad_enum_and_url)


@pytest.mark.parametrize("bad_official", [0, 1, "true", "false", None, []])
def test_validate_official_strict_bool(bad_official: object):
    errs = vc.validate_catalog_entries([_make_entry(official=bad_official)])
    assert any(".official: must be a boolean" in e for e in errs)


@pytest.mark.parametrize(
    "lookalike_url,marker",
    [
        ("https://github.com/ScrollPrize/villa/pull/42", "/pull/"),
        ("https://github.com/ScrollPrize/villa/issues/99", "/issues/"),
        ("https://dl.ash2txt.org/full-scrolls/PHerc0332/community-uploads/x", "/community-uploads/"),
        ("https://dl.ash2txt.org/full-scrolls/PHerc0332/bruniss-uploads/y", "/bruniss-uploads/"),
        ("https://www.kaggle.com/competitions/vesuvius/discussion/1234", "/discussion/"),
        ("https://www.kaggle.com/code/user/vesuvius-nb", "kaggle.com/code/"),
        ("https://www.kaggle.com/datasets/user/vesuvius-ds", "kaggle.com/datasets/"),
        ("https://github.com/mh0pe/vesuvius-worklog", "github.com/mh0pe/"),
        ("https://huggingface.co/mh0pe/some-model", "huggingface.co/mh0pe/"),
    ],
)
def test_validate_official_lookalike_url_guardrails(lookalike_url: str, marker: str):
    errs = vc.validate_catalog_entries([_make_entry(official=True, url=lookalike_url)])
    assert any(f"matches non-official pattern {marker!r}" in e for e in errs)
    # Same URL is permitted when official is False.
    assert vc.validate_catalog_entries([_make_entry(official=False, url=lookalike_url)]) == []


def test_validate_metric_dates_stars_and_staleness_bounds():
    valid = _make_entry(
        official=True,
        url="https://github.com/ScrollPrize/villa",
        last_release_date="2026-12-31",
        last_merge_date="2024-02-29",
        pr_stale_days_7d=0,
        pr_stale_days_30d=30.0,
        pr_stale_days_90d=45.5,
        pr_stale_days_365d=365,
        stars=0,
        metrics_updated_at="2027-01-01",
    )
    assert vc.validate_catalog_entries([valid]) == []

    # Invalid calendar dates (2026-02-30 etc.) and non-string dates.
    bad_dates = _make_entry(
        last_release_date="2026-02-30",
        last_merge_date=20260101,
        metrics_updated_at="2026-02-30",
    )
    errs = vc.validate_catalog_entries([bad_dates])
    assert any(".last_release_date:" in e for e in errs)
    assert any(".last_merge_date:" in e for e in errs)
    assert any(".metrics_updated_at:" in e for e in errs)

    # Null metrics_updated_at rejected.
    null_updated = vc.validate_catalog_entries([_make_entry(metrics_updated_at=None)])
    assert any(".metrics_updated_at:" in e for e in null_updated)

    # PR staleness bounds & invalid numeric types.
    bad_stale_cases = [
        ("pr_stale_days_7d", -0.1),
        ("pr_stale_days_7d", 7.1),
        ("pr_stale_days_30d", 31),
        ("pr_stale_days_90d", math.nan),
        ("pr_stale_days_90d", math.inf),
        ("pr_stale_days_90d", -math.inf),
        ("pr_stale_days_365d", True),
        ("pr_stale_days_365d", False),
        ("pr_stale_days_365d", "10.0"),
    ]
    for field, bad_val in bad_stale_cases:
        errs = vc.validate_catalog_entries([_make_entry(**{field: bad_val})])
        assert any(f".{field}:" in e for e in errs), f"Expected error for {field}={bad_val!r}"

    # Stars strict non-negative int.
    for bad_stars in (-1, 1.5, True, False, "42"):
        errs = vc.validate_catalog_entries([_make_entry(stars=bad_stars)])
        assert any(".stars: must be null or a non-negative integer" in e for e in errs)


def _touch_rendered_readme_targets(root: Path) -> None:
    """Create empty placeholder files for relative links emitted by render_readme."""
    for rel in (
        "assets/coverage.svg",
        "LICENSE",
        "pyproject.toml",
        "catalog/resources.json",
        "catalog/curation_config.json",
        "scripts/validate_catalog.py",
        "scripts/build_readme.py",
        "scripts/sync_ecosystem.py",
        ".github/workflows/sync-ecosystem.yml",
        "Dockerfile",
        "CONTRIBUTING.md",
    ):
        target = root / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("", encoding="utf-8")


def test_entry_sort_key_precedence_and_out_of_order_rejection():
    ordered = [
        _make_entry(id="rel-newer", url="https://example.org/1", last_release_date="2026-12-01"),
        _make_entry(
            id="rel-older-merge-newer",
            url="https://example.org/2",
            last_release_date="2026-11-01",
            last_merge_date="2026-12-20",
        ),
        _make_entry(
            id="rel-older-merge-older-7d-low",
            url="https://example.org/3",
            last_release_date="2026-11-01",
            last_merge_date="2026-11-15",
            pr_stale_days_7d=1.2,
            pr_stale_days_30d=4.0,
            pr_stale_days_90d=10.0,
            pr_stale_days_365d=20.0,
            stars=100,
        ),
        _make_entry(
            id="rel-older-merge-older-7d-high",
            url="https://example.org/4",
            last_release_date="2026-11-01",
            last_merge_date="2026-11-15",
            pr_stale_days_7d=3.5,
            pr_stale_days_30d=4.0,
            pr_stale_days_90d=10.0,
            pr_stale_days_365d=20.0,
            stars=100,
        ),
        _make_entry(
            id="rel-older-merge-older-7d-none-30d-low",
            url="https://example.org/5",
            last_release_date="2026-11-01",
            last_merge_date="2026-11-15",
            pr_stale_days_7d=None,
            pr_stale_days_30d=4.0,
            pr_stale_days_90d=10.0,
            pr_stale_days_365d=20.0,
            stars=100,
        ),
        _make_entry(
            id="rel-older-merge-older-90d-low",
            url="https://example.org/6",
            last_release_date="2026-11-01",
            last_merge_date="2026-11-15",
            pr_stale_days_30d=5.0,
            pr_stale_days_90d=10.0,
            pr_stale_days_365d=20.0,
            stars=100,
        ),
        _make_entry(
            id="rel-older-merge-older-365d-low",
            url="https://example.org/7",
            last_release_date="2026-11-01",
            last_merge_date="2026-11-15",
            pr_stale_days_30d=5.0,
            pr_stale_days_90d=12.0,
            pr_stale_days_365d=20.0,
            stars=100,
        ),
        _make_entry(
            id="stars-lower",
            url="https://example.org/8",
            last_release_date="2026-11-01",
            last_merge_date="2026-11-15",
            pr_stale_days_30d=5.0,
            pr_stale_days_90d=12.0,
            pr_stale_days_365d=25.0,
            stars=50,
            official=True,
        ),
        _make_entry(
            id="same-stars-nonofficial",
            title="Alpha",
            url="https://example.org/9",
            last_release_date="2026-11-01",
            last_merge_date="2026-11-15",
            pr_stale_days_30d=5.0,
            pr_stale_days_90d=12.0,
            pr_stale_days_365d=25.0,
            stars=50,
            official=False,
        ),
        _make_entry(
            id="tie-id-a",
            title="Zebra",
            url="https://example.org/10",
            last_release_date="2026-11-01",
            last_merge_date="2026-11-15",
            pr_stale_days_30d=5.0,
            pr_stale_days_90d=12.0,
            pr_stale_days_365d=25.0,
            stars=50,
            official=False,
        ),
        _make_entry(
            id="tie-id-b",
            title="Zebra",
            url="https://example.org/11",
            last_release_date="2026-11-01",
            last_merge_date="2026-11-15",
            pr_stale_days_30d=5.0,
            pr_stale_days_90d=12.0,
            pr_stale_days_365d=25.0,
            stars=50,
            official=False,
        ),
        _make_entry(
            id="next-category",
            category="data-access-streaming-audits",
            url="https://example.org/12",
            last_release_date="2027-01-01",
        ),
    ]
    assert [e["id"] for e in sorted(ordered, key=vc.entry_sort_key)] == [e["id"] for e in ordered]
    assert vc.validate_catalog_entries(ordered) == []

    swapped = [ordered[1], ordered[0]]
    errs = vc.validate_catalog_entries(swapped)
    assert any("out of order" in e for e in errs)


def test_validate_readme_badges_order_render_and_links(tmp_path: Path):
    entries = [
        _make_entry(
            id="official-a",
            title="Official A",
            url="https://github.com/ScrollPrize/a",
            official=True,
        ),
        _make_entry(
            id="community-b",
            title="Community B",
            url="https://example.org/b",
            official=False,
        ),
    ]

    # Bullet-list fallback passes with check_render=False.
    catalog_path, readme_path = _write_valid_workspace(tmp_path, entries, as_table=False)
    assert vc.validate_readme(readme_path, entries, check_render=False) == []

    # check_render=True catches drift from deterministic render.
    drift_errs = vc.validate_readme(readme_path, entries, check_render=True)
    assert any("does not match deterministic render" in e for e in drift_errs)

    # Full rendered README passes with check_render=True when relative targets exist.
    _touch_rendered_readme_targets(tmp_path)
    rendered_path = tmp_path / "README_rendered.md"
    rendered_path.write_text(br.render_readme(entries), encoding="utf-8")
    assert vc.validate_readme(rendered_path, entries, check_render=True) == []
    assert vc.main(["--catalog", str(catalog_path), "--readme", str(rendered_path)]) == 0
    assert vc._url_present_in_text("https://example.org/a", "link https://example.org/a)") is True
    assert vc._url_present_in_text("https://example.org/a", "link https://example.org/ab") is False

    # Valid table rows pass badge checks with check_render=False.
    _, table_readme = _write_valid_workspace(tmp_path, entries, as_table=True)
    assert vc.validate_readme(table_readme, entries, check_render=False) == []

    # Missing official badge & unwanted non-official badge in table rows.
    bad_badge_readme = tmp_path / "README_bad_badge.md"
    bad_badge_readme.write_text(
        "\n".join(
            [
                "# Awesome Project Vesuvius",
                "",
                vc.CANONICAL_CROSSLINK_BAR,
                "",
                "| Resource | Summary |",
                "| --- | --- |",
                "| [Official A](https://github.com/ScrollPrize/a) | missing badge |",
                f"| {vc.OFFICIAL_BADGE} [Community B](https://example.org/b) | extra badge |",
            ]
        ),
        encoding="utf-8",
    )
    badge_errs = vc.validate_readme(bad_badge_readme, entries, check_render=False)
    assert any("official entry 'official-a' missing" in e for e in badge_errs)
    assert any("non-official entry 'community-b' must not have" in e for e in badge_errs)

    # Sequential URL ordering check.
    reversed_readme = tmp_path / "README_reversed.md"
    reversed_readme.write_text(
        "\n".join(
            [
                "# Awesome Project Vesuvius",
                "",
                vc.CANONICAL_CROSSLINK_BAR,
                "",
                "- [Community B](https://example.org/b)",
                f"- {vc.OFFICIAL_BADGE} [Official A](https://github.com/ScrollPrize/a)",
            ]
        ),
        encoding="utf-8",
    )
    order_errs = vc.validate_readme(reversed_readme, entries, check_render=False)
    assert any("appears out of order" in e for e in order_errs)

    # Wrong line 1 and line 3.
    readme_path.write_text("# Wrong Heading\n\nWrong bar\n", encoding="utf-8")
    errs = vc.validate_readme(readme_path, entries, check_render=False)
    assert any("line 1 must start" in e for e in errs)
    assert any("canonical 8-repo portfolio crosslink bar" in e for e in errs)
    assert any("missing catalog URL" in e for e in errs)

    # Untagged and unclosed fences.
    _, readme_path = _write_valid_workspace(
        tmp_path,
        entries,
        extra_md="```\nuntagged\n```\n\n```bash\necho unclosed\n",
    )
    errs = vc.validate_readme(readme_path, entries, check_render=False)
    assert any("untagged code fence" in e for e in errs)
    assert any("unclosed code fence" in e for e in errs)

    # Broken anchor, missing relative link, escaping link, cross-file anchor.
    doc_md = tmp_path / "DOC.md"
    doc_md.write_text("# Real Doc Heading\n", encoding="utf-8")
    _, readme_path = _write_valid_workspace(
        tmp_path,
        entries,
        extra_md="\n".join(
            [
                "- [Broken](#no-such-heading)",
                "- [Missing](missing.md)",
                "- [Escape](../outside.md)",
                "- [Good Cross](DOC.md#real-doc-heading)",
                "- [Bad Cross](DOC.md#wrong-anchor)",
                "- [Mail](mailto:test@example.org)",
                "- Inline `[Ignored](#ignored)`",
            ]
        ),
    )
    errs = vc.validate_readme(readme_path, entries, check_render=False)
    assert any("broken anchor #no-such-heading" in e for e in errs)
    assert any("missing relative link target: missing.md" in e for e in errs)
    assert any("relative link escapes repo root" in e for e in errs)
    assert any("broken cross-file anchor DOC.md#wrong-anchor" in e for e in errs)
    assert not any("wrong-anchor" not in e and "DOC.md" in e for e in errs)
    assert not any("ignored" in e for e in errs)

    # Prefix-only URL must NOT satisfy full catalog URL check.
    prefix_entries = [_make_entry(url="https://example.org/foo")]
    readme_prefix = tmp_path / "README_prefix.md"
    readme_prefix.write_text(
        "\n".join(
            [
                "# Awesome Project Vesuvius",
                "",
                vc.CANONICAL_CROSSLINK_BAR,
                "",
                "- [Longer](https://example.org/foobar)",
            ]
        ),
        encoding="utf-8",
    )
    errs = vc.validate_readme(readme_prefix, prefix_entries, check_render=False)
    assert any("missing catalog URL" in e for e in errs)

    # Empty URL entry in validate_readme is safely skipped.
    assert vc.validate_readme(readme_prefix, [_make_entry(url="")], check_render=False) == []


def test_cli_filters_official_only_stats_and_error_exits(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    entries = [
        _make_entry(
            id="a",
            category="cross-scan-registration",
            kind="tool",
            url="https://github.com/ScrollPrize/a",
            official=True,
        ),
        _make_entry(
            id="b",
            category="cross-scan-registration",
            kind="paper",
            url="https://example.org/b",
            official=False,
        ),
        _make_entry(
            id="c",
            category="papers-preprints-reports",
            kind="paper",
            url="https://arxiv.org/abs/2304.02084",
            official=True,
        ),
    ]
    catalog_path, readme_path = _write_valid_workspace(tmp_path, entries)

    # Filter by category and kind.
    rc = vc.main(
        [
            "--catalog",
            str(catalog_path),
            "--readme",
            str(readme_path),
            "--category",
            "cross-scan-registration",
            "--kind",
            "paper",
        ]
    )
    assert rc == 0
    matched = json.loads(capsys.readouterr().out)
    assert [m["id"] for m in matched] == ["b"]

    # Filter by --official-only alone and combined with --kind.
    rc = vc.main(["--catalog", str(catalog_path), "--official-only"])
    assert rc == 0
    assert [m["id"] for m in json.loads(capsys.readouterr().out)] == ["a", "c"]

    rc = vc.main(["--catalog", str(catalog_path), "--official-only", "--kind", "paper"])
    assert rc == 0
    assert [m["id"] for m in json.loads(capsys.readouterr().out)] == ["c"]

    # Stats output includes Official resources line.
    rc = vc.main(["--catalog", str(catalog_path), "--stats"])
    assert rc == 0
    out = capsys.readouterr().out
    assert "Total resources: 3" in out
    assert f"Official resources ({vc.OFFICIAL_BADGE}): 2" in out
    assert "cross-scan-registration: 2" in out
    assert "paper: 2" in out

    # Invalid category / kind flags.
    assert vc.main(["--category", "bad-cat"]) == 2
    assert vc.main(["--kind", "bad-kind"]) == 2

    # Missing file and non-list JSON.
    assert vc.main(["--catalog", str(tmp_path / "nope.json")]) == 1
    bad_json = tmp_path / "bad.json"
    bad_json.write_text('{"not": "a list"}', encoding="utf-8")
    assert vc.main(["--catalog", str(bad_json)]) == 1

    # Validation failure exits 1.
    bad_cat = tmp_path / "invalid.json"
    bad_cat.write_text(json.dumps([_make_entry(url="not-a-url")]), encoding="utf-8")
    assert vc.main(["--catalog", str(bad_cat), "--readme", str(readme_path), "--check"]) == 1


def test_direct_script_invocation():
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "validate_catalog.py"), "--check"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0
    assert "OK: validated" in proc.stdout
