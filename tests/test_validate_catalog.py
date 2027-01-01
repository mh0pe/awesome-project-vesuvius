"""Comprehensive unit and CLI tests for scripts.validate_catalog."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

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
    }
    base.update(overrides)
    return base


def _write_valid_workspace(
    tmp_path: Path,
    entries: list[dict[str, object]] | None = None,
    extra_md: str = "",
) -> tuple[Path, Path]:
    if entries is None:
        entries = [_make_entry()]
    catalog_path = tmp_path / "resources.json"
    catalog_path.write_text(json.dumps(entries, indent=2), encoding="utf-8")

    linked_urls = "\n".join(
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
        linked_urls,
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


def test_real_repository_stats_match_readme_verbatim():
    entries = vc.load_catalog(REPO_ROOT / "catalog" / "resources.json")
    stats = vc.format_stats(entries)
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    expected_block = f"```text\n{stats}\n```"
    assert expected_block in readme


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


def test_github_slug_duplicates_and_punctuation():
    seen: dict[str, int] = {}
    assert vc.github_slug("Official Portals, Open Data & Specifications", seen) == (
        "official-portals-open-data--specifications"
    )
    assert vc.github_slug("[Link Title](https://example.org) `v1`", seen) == "link-title-v1"
    assert vc.github_slug("Overview", seen) == "overview"
    assert vc.github_slug("Overview", seen) == "overview-1"


def test_validate_catalog_entries_negative_cases():
    assert "must not be empty" in vc.validate_catalog_entries([])[0]

    non_dict = vc.validate_catalog_entries(["not-an-object"])
    assert any("expected JSON object" in e for e in non_dict)

    missing_fields = vc.validate_catalog_entries([{"id": "only-id"}])
    assert any("missing required field" in e for e in missing_fields)

    blank_fields = vc.validate_catalog_entries([_make_entry(summary="   ", author=123)])
    assert any(".summary: must be a non-empty string" in e for e in blank_fields)
    assert any(".author: must be a non-empty string" in e for e in blank_fields)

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


def test_validate_readme_negative_cases(tmp_path: Path):
    entries = [_make_entry(url="https://example.org/tool-a")]
    catalog_path, readme_path = _write_valid_workspace(tmp_path, entries)
    assert vc.validate_readme(readme_path, entries) == []

    # Wrong line 1 and line 3.
    readme_path.write_text("# Wrong Heading\n\nWrong bar\n", encoding="utf-8")
    errs = vc.validate_readme(readme_path, entries)
    assert any("line 1 must start" in e for e in errs)
    assert any("canonical 8-repo portfolio crosslink bar" in e for e in errs)
    assert any("missing catalog URL" in e for e in errs)

    # Untagged and unclosed fences.
    _, readme_path = _write_valid_workspace(
        tmp_path,
        entries,
        extra_md="```\nuntagged\n```\n\n```bash\necho unclosed\n",
    )
    errs = vc.validate_readme(readme_path, entries)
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
    errs = vc.validate_readme(readme_path, entries)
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
    errs = vc.validate_readme(readme_prefix, prefix_entries)
    assert any("missing catalog URL" in e for e in errs)

    # Valid catalog check path via CLI defaults.
    catalog_path, readme_path = _write_valid_workspace(tmp_path, entries)
    assert vc.main(["--catalog", str(catalog_path), "--readme", str(readme_path)]) == 0


def test_cli_filters_stats_and_error_exits(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    entries = [
        _make_entry(id="a", category="cross-scan-registration", kind="tool", url="https://example.org/a"),
        _make_entry(id="b", category="cross-scan-registration", kind="paper", url="https://example.org/b"),
        _make_entry(id="c", category="papers-preprints-reports", kind="paper", url="https://example.org/c"),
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

    # Stats output.
    rc = vc.main(["--catalog", str(catalog_path), "--stats"])
    assert rc == 0
    out = capsys.readouterr().out
    assert "Total resources: 3" in out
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
