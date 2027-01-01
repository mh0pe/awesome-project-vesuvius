"""100% offline unit and CLI tests for scripts.build_readme and scripts.sync_ecosystem."""
from __future__ import annotations

import base64
from datetime import datetime, timezone
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
from typing import Any
import urllib.error
import urllib.request

import pytest

from scripts import build_readme as br
from scripts import sync_ecosystem as se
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


class _FakeResponse:
    """Minimal context-manager HTTP response stub for urllib.request.urlopen."""

    def __init__(self, payload: Any) -> None:
        self._raw = json.dumps(payload).encode("utf-8")

    def read(self) -> bytes:
        return self._raw

    def __enter__(self) -> _FakeResponse:
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        return None


# ---------------------------------------------------------------------------
# scripts/build_readme.py
# ---------------------------------------------------------------------------


def test_build_readme_formatting_helpers():
    assert br._escape_cell("a | b\nc\r\nd  ") == r"a \| b c d"
    assert br._format_optional_date("2026-12-01") == "`2026-12-01`"
    assert br._format_optional_date(None) == "—"
    assert br._format_optional_date("") == "—"

    assert br._format_stale_days(0) == "0.0d"
    assert br._format_stale_days(12.34) == "12.3d"
    assert br._format_stale_days(True) == "—"
    assert br._format_stale_days(None) == "—"

    assert br._format_stale_column(_make_entry()) == "—"
    assert (
        br._format_stale_column(
            _make_entry(
                pr_stale_days_7d=1.0,
                pr_stale_days_30d=None,
                pr_stale_days_90d=15.2,
                pr_stale_days_365d=40,
            )
        )
        == "1.0d / — / 15.2d / 40.0d"
    )

    assert br._format_stars(12345) == "12,345"
    assert br._format_stars(0) == "0"
    assert br._format_stars(True) == "—"
    assert br._format_stars(None) == "—"


def test_build_readme_row_official_and_preprint_links():
    official_row = br._render_entry_row(
        _make_entry(
            title="Villa | Core\nRepo",
            url="https://github.com/ScrollPrize/villa",
            author="ScrollPrize",
            license="MIT",
            summary="Main\nmonorepo | toolkit",
            official=True,
            last_release_date="2026-12-10",
            last_merge_date="2026-12-20",
            pr_stale_days_7d=2.5,
            pr_stale_days_30d=6.0,
            pr_stale_days_90d=12.0,
            pr_stale_days_365d=30.0,
            stars=1234,
        )
    )
    assert f"| {vc.OFFICIAL_BADGE} **[Villa \\| Core Repo](https://github.com/ScrollPrize/villa)**" in official_row
    assert "| `2026-12-10` | `2026-12-20` | 2.5d / 6.0d / 12.0d / 30.0d | 1,234 |" in official_row
    assert "Main monorepo \\| toolkit |" in official_row

    preprint_url = "https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/sample-paper.md"
    preprint_row = br._render_entry_row(
        _make_entry(
            title="Sample Paper",
            category="papers-preprints-reports",
            kind="paper",
            url=preprint_url,
            official=False,
            summary="Findings.",
        )
    )
    assert vc.OFFICIAL_BADGE not in preprint_row
    assert (
        f"([MD]({preprint_url}) · "
        "[PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/sample-paper.pdf) · "
        "[TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/sample-paper.tex))"
    ) in preprint_row


def test_build_readme_render_and_cli(tmp_path: Path, capsys: pytest.CaptureFixture[str]):
    with pytest.raises(ValueError, match="empty catalog"):
        br.render_readme([])

    entries = [
        _make_entry(id="b", title="Beta", url="https://example.org/b", stars=5),
        _make_entry(
            id="a",
            title="Alpha",
            url="https://github.com/ScrollPrize/alpha",
            official=True,
            stars=50,
            last_release_date="2026-12-15",
        ),
    ]
    catalog_path = tmp_path / "catalog.json"
    readme_path = tmp_path / "README.md"
    catalog_path.write_text(json.dumps(entries), encoding="utf-8")

    # --write creates deterministic README.
    assert br.main(["--catalog", str(catalog_path), "--readme", str(readme_path), "--write"]) == 0
    assert "Wrote " in capsys.readouterr().out

    # --check succeeds when clean.
    assert br.main(["--catalog", str(catalog_path), "--readme", str(readme_path), "--check"]) == 0
    assert "OK:" in capsys.readouterr().out

    # --check fails with exit 1 on drift (both short and >30-line diff).
    readme_path.write_text("stale\n", encoding="utf-8")
    assert br.main(["--catalog", str(catalog_path), "--readme", str(readme_path), "--check"]) == 1
    err_out = capsys.readouterr().err
    assert "FAIL:" in err_out
    assert "more diff lines" in err_out

    # Missing README returns 1.
    assert (
        br.main(
            ["--catalog", str(catalog_path), "--readme", str(tmp_path / "missing.md"), "--check"]
        )
        == 1
    )

    # Missing catalog returns 1.
    assert br.main(["--catalog", str(tmp_path / "missing.json"), "--readme", str(readme_path)]) == 1


def test_build_readme_direct_script_fallback(monkeypatch: pytest.MonkeyPatch):
    scripts_dir = str(REPO_ROOT / "scripts")
    monkeypatch.syspath_prepend(scripts_dir)
    # Temporarily block scripts.validate_catalog import to exercise direct-script ImportError branch.
    monkeypatch.setitem(sys.modules, "scripts.validate_catalog", None)  # type: ignore[arg-type]
    spec = importlib.util.spec_from_file_location(
        "build_readme_standalone", REPO_ROOT / "scripts" / "build_readme.py"
    )
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert callable(mod.render_readme)

    # Also verify subprocess direct invocation works.
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "build_readme.py"), "--check"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0
    assert "OK:" in proc.stdout


def test_validate_catalog_render_import_fallback(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    scripts_dir = str(REPO_ROOT / "scripts")
    monkeypatch.syspath_prepend(scripts_dir)
    monkeypatch.setitem(sys.modules, "scripts.build_readme", None)  # type: ignore[arg-type]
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
        target = tmp_path / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("", encoding="utf-8")
    entries = [_make_entry()]
    readme_path = tmp_path / "README.md"
    readme_path.write_text(br.render_readme(entries), encoding="utf-8")
    assert vc.validate_readme(readme_path, entries, check_render=True) == []


# ---------------------------------------------------------------------------
# scripts/sync_ecosystem.py — pure helpers
# ---------------------------------------------------------------------------


def test_normalize_url_and_repo_keys():
    assert (
        se.normalize_url_key("https://www.github.com/ScrollPrize/Villa.git/")
        == "https://github.com/scrollprize/villa"
    )
    assert (
        se.normalize_url_key("https://www.huggingface.co/datasets/ScrollPrize/Ink/")
        == "https://huggingface.co/datasets/scrollprize/ink"
    )
    assert (
        se.normalize_url_key("https://Example.ORG:8443/path/?a=1#frag")
        == "https://example.org:8443/path?a=1"
    )
    assert se.normalize_repo_key(" ScrollPrize/Villa.git ") == "scrollprize/villa"


def test_classify_official_all_prefixes_and_lookalikes():
    # Official exact IDs.
    for eid in se.OFFICIAL_EXACT_IDS:
        assert se.classify_official("https://example.org/x", eid) is True

    # Official prefixes.
    for url in (
        "https://scrollprize.org/data",
        "https://docs.scrollprize.org/guide",
        "https://github.com/ScrollPrize/villa",
        "https://www.github.com/educelab/volume-cartographer",
        "https://huggingface.co/datasets/scrollprize/surface-data",
        "https://www.huggingface.co/scrollprize/ink-model",
        "https://dl.ash2txt.org/full-scrolls/PHerc0332/",
    ):
        assert se.classify_official(url) is True, f"Expected official: {url}"

    # Lookalikes and non-official URLs.
    for url in (
        "https://github.com/ScrollPrize/villa/pull/12",
        "https://github.com/educelab/vc/issues/3",
        "https://github.com/mh0pe/vesuvius-worklog",
        "https://huggingface.co/mh0pe/my-model",
        "https://huggingface.co/datasets/other/ds",
        "https://huggingface.co/datasets",
        "https://dl.ash2txt.org/full-scrolls/PHerc0332/community-uploads/a",
        "https://dl.ash2txt.org/full-scrolls/PHerc0332/bruniss-uploads/b",
        "https://dl.ash2txt.org/other-dir/",
        "https://www.kaggle.com/code/user/nb",
        "https://www.kaggle.com/datasets/user/ds",
        "https://www.kaggle.com/competitions/vesuvius/discussion/9",
        "https://example.org/tool",
    ):
        assert se.classify_official(url) is False, f"Expected non-official: {url}"


def test_parse_url_target_all_variants():
    assert se.parse_url_target("https://github.com/ScrollPrize/villa/pull/42", "tool") == (
        "github_pr",
        "ScrollPrize/villa#42",
    )
    assert se.parse_url_target(
        "https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/x.md", "paper"
    ) == ("none", None)
    assert se.parse_url_target(
        "https://github.com/mh0pe/vesuvius-worklog/blob/main/reports/r.md", "report"
    ) == ("none", None)
    assert se.parse_url_target("https://www.github.com/ScrollPrize/villa.git", "tool") == (
        "github_repo",
        "ScrollPrize/villa",
    )
    assert se.parse_url_target("https://gist.github.com/user/123456", "tool") == ("none", None)
    assert se.parse_url_target("https://huggingface.co/datasets/scrollprize/ink", "dataset") == (
        "hf_dataset",
        "scrollprize/ink",
    )
    assert se.parse_url_target("https://huggingface.co/scrollprize/model-v1", "model") == (
        "hf_model",
        "scrollprize/model-v1",
    )
    assert se.parse_url_target("https://huggingface.co/spaces/org/demo", "viewer") == ("none", None)
    assert se.parse_url_target("https://scrollprize.org", "portal") == ("none", None)


def test_parse_now_arg():
    now_default = se.parse_now_arg(None)
    assert now_default.tzinfo == timezone.utc
    assert se.parse_now_arg("2027-01-01T12:00:00Z") == datetime(
        2027, 1, 1, 12, 0, tzinfo=timezone.utc
    )
    assert se.parse_now_arg("2027-01-01T12:00:00") == datetime(
        2027, 1, 1, 12, 0, tzinfo=timezone.utc
    )
    assert se.parse_now_arg("2027-01-01T14:00:00+02:00") == datetime(
        2027, 1, 1, 12, 0, tzinfo=timezone.utc
    )
    with pytest.raises(ValueError, match="Invalid --now"):
        se.parse_now_arg("")


def test_compute_pr_staleness_windows():
    now = datetime(2027, 1, 1, 0, 0, tzinfo=timezone.utc)
    assert se.compute_pr_staleness_windows([], now) == {
        "pr_stale_days_7d": None,
        "pr_stale_days_30d": None,
        "pr_stale_days_90d": None,
        "pr_stale_days_365d": None,
    }

    prs = [
        # Ancient open PR: clamped to full window [0, W].
        {"number": 1, "createdAt": "2020-01-01T00:00:00Z", "mergedAt": None, "closedAt": None},
        # Duplicate of PR #1 (newer entry overwrites by number).
        {"number": 1, "createdAt": "2020-01-01T00:00:00Z", "mergedAt": None, "closedAt": None},
        # PR merged inside 7d window (open 2 days before now, merged 1 day before now -> 1.0d).
        {
            "number": 2,
            "createdAt": "2026-12-30T00:00:00Z",
            "mergedAt": "2026-12-31T00:00:00Z",
            "closedAt": "2026-12-31T00:00:00Z",
        },
        # PR closed before 7d window (ended 20 days ago, created 40 days ago).
        {
            "number": 3,
            "createdAt": "2026-11-22T00:00:00Z",
            "mergedAt": None,
            "closedAt": "2026-12-12T00:00:00Z",
        },
        # Future PR ignored.
        {"number": 4, "createdAt": "2027-02-01T00:00:00Z", "mergedAt": None, "closedAt": None},
        # Missing createdAt ignored.
        {"number": 5, "createdAt": None, "mergedAt": None, "closedAt": None},
        # No PR number (fallback key), open 4 days.
        {"createdAt": "2026-12-28T00:00:00Z", "mergedAt": None, "closedAt": None},
    ]
    naive_now = now.replace(tzinfo=None)
    res = se.compute_pr_staleness_windows(prs, naive_now)
    # 7d window includes #1 (7.0), #2 (1.0), no-num (4.0) -> mean 4.0
    assert res["pr_stale_days_7d"] == 4.0
    # 30d window includes #1 (30.0), #2 (1.0), #3 (10.0), no-num (4.0) -> mean 11.25 -> 11.2
    assert res["pr_stale_days_30d"] == 11.2
    # 90d window includes #1 (90.0), #2 (1.0), #3 (20.0), no-num (4.0) -> mean 28.75 -> 28.8
    assert res["pr_stale_days_90d"] == 28.8
    # 365d window includes #1 (365.0), #2 (1.0), #3 (20.0), no-num (4.0) -> mean 97.5
    assert res["pr_stale_days_365d"] == 97.5

    # Ancient open PR alone is bounded exactly at [0, W].
    ancient_only = se.compute_pr_staleness_windows(
        [{"number": 10, "createdAt": "2019-01-01T00:00:00Z"}], now
    )
    assert ancient_only == {
        "pr_stale_days_7d": 7.0,
        "pr_stale_days_30d": 30.0,
        "pr_stale_days_90d": 90.0,
        "pr_stale_days_365d": 365.0,
    }


def test_token_resolution(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("GITHUB_TOKEN", "gh_env_tok")
    monkeypatch.setenv("GH_TOKEN", "gh_alt_tok")
    assert se.resolve_github_token() == "gh_env_tok"

    monkeypatch.delenv("GITHUB_TOKEN")
    assert se.resolve_github_token() == "gh_alt_tok"

    monkeypatch.delenv("GH_TOKEN")
    monkeypatch.setattr(
        subprocess,
        "run",
        lambda *a, **kw: subprocess.CompletedProcess(a[0], 0, stdout="cli_tok\n", stderr=""),
    )
    assert se.resolve_github_token() == "cli_tok"

    monkeypatch.setattr(
        subprocess,
        "run",
        lambda *a, **kw: subprocess.CompletedProcess(a[0], 0, stdout="  \n", stderr=""),
    )
    assert se.resolve_github_token() is None

    def _raise_oserror(*a: Any, **kw: Any) -> Any:
        raise OSError("gh missing")

    monkeypatch.setattr(subprocess, "run", _raise_oserror)
    assert se.resolve_github_token() is None

    monkeypatch.setenv("HF_TOKEN", "  hf_secret  ")
    assert se.resolve_hf_token() == "hf_secret"
    monkeypatch.delenv("HF_TOKEN")
    assert se.resolve_hf_token() is None


def test_http_and_graphql_wrappers(monkeypatch: pytest.MonkeyPatch):
    seen_reqs: list[urllib.request.Request] = []

    def _fake_urlopen(req: urllib.request.Request, timeout: int = 0) -> _FakeResponse:
        seen_reqs.append(req)
        return _FakeResponse({"ok": True})

    monkeypatch.setattr(urllib.request, "urlopen", _fake_urlopen)

    assert se._http_get_json("https://example.org/api", headers={"User-Agent": "t"}) == {"ok": True}
    assert seen_reqs[-1].full_url == "https://example.org/api"

    with pytest.raises(RuntimeError, match="GitHub token is required"):
        se._github_graphql("query { viewer { login } }", None, None)

    assert se._github_graphql("query { viewer { login } }", {"x": 1}, "tok123") == {"ok": True}
    assert seen_reqs[-1].headers["Authorization"] == "Bearer tok123"
    assert json.loads(seen_reqs[-1].data.decode("utf-8")) == {  # type: ignore[union-attr]
        "query": "query { viewer { login } }",
        "variables": {"x": 1},
    }


def test_extract_last_release_date():
    assert (
        se._extract_last_release_date(
            {
                "releases": {
                    "nodes": [
                        {"isDraft": True, "publishedAt": "2026-12-30T00:00:00Z"},
                        {"isDraft": False, "publishedAt": "2026-11-05T00:00:00Z"},
                        {"isDraft": False, "publishedAt": "2026-12-01T00:00:00Z"},
                    ]
                }
            }
        )
        == "2026-12-01"
    )
    # Tagger date fallback on annotated Tag.
    assert (
        se._extract_last_release_date(
            {
                "releases": {"nodes": []},
                "latestTag": {
                    "nodes": [
                        None,
                        {"target": {"tagger": {"date": "2026-10-12T01:02:03Z"}}},
                    ]
                },
            }
        )
        == "2026-10-12"
    )
    # Nested commit date fallback on annotated Tag without tagger date.
    assert (
        se._extract_last_release_date(
            {
                "releases": {"nodes": []},
                "latestTag": {
                    "nodes": [
                        {"target": {"target": {"committedDate": "2026-09-09T00:00:00Z"}}},
                    ]
                },
            }
        )
        == "2026-09-09"
    )
    # Lightweight tag pointing directly to Commit.
    assert (
        se._extract_last_release_date(
            {
                "releases": {"nodes": []},
                "latestTag": {"nodes": [{"target": {"committedDate": "2026-08-08T00:00:00Z"}}]},
            }
        )
        == "2026-08-08"
    )
    assert se._extract_last_release_date({}) is None


def test_fetch_github_repo_metrics_batched_and_paginated(monkeypatch: pytest.MonkeyPatch):
    now = datetime(2027, 1, 1, 0, 0, tzinfo=timezone.utc)

    # Empty repos or missing token return empty metrics.
    assert se.fetch_github_repo_metrics([], "tok", now) == {}
    no_tok = se.fetch_github_repo_metrics(["Org/Repo"], None, now)
    assert no_tok["org/repo"]["stars"] is None

    calls: list[tuple[str, dict[str, Any] | None]] = []

    def _fake_gql(query: str, variables: dict[str, Any] | None, token: str | None) -> dict[str, Any]:
        calls.append((query, variables))
        if variables is not None:
            cursor = variables.get("cursor")
            if cursor == "open-c1":
                return {
                    "data": {
                        "repository": {
                            "pullRequests": {
                                "nodes": [
                                    {
                                        "number": 201,
                                        "createdAt": "2026-12-25T00:00:00Z",
                                        "mergedAt": None,
                                        "closedAt": None,
                                        "updatedAt": "2026-12-25T00:00:00Z",
                                    }
                                ],
                                "pageInfo": {"hasNextPage": False, "endCursor": None},
                            }
                        }
                    }
                }
            if cursor == "merged-c1":
                return {
                    "data": {
                        "repository": {
                            "pullRequests": {
                                "nodes": [
                                    {
                                        "number": 202,
                                        "createdAt": "2025-01-01T00:00:00Z",
                                        "mergedAt": "2025-06-01T00:00:00Z",
                                        "closedAt": "2025-06-01T00:00:00Z",
                                        "updatedAt": "2025-06-01T00:00:00Z",
                                    }
                                ],
                                "pageInfo": {"hasNextPage": True, "endCursor": "merged-c2"},
                            }
                        }
                    }
                }
            if cursor == "closed-c1":
                return {
                    "data": {
                        "repository": {
                            "pullRequests": {
                                "nodes": [],
                                "pageInfo": {"hasNextPage": False, "endCursor": None},
                            }
                        }
                    }
                }
            return {"data": {}}

        # First batch contains r0..r14 (sorted keys).
        data: dict[str, Any] = {}
        if 'r0: repository(owner: "Org", name: "a-repo")' in query:
            data["r0"] = {
                "stargazerCount": 42,
                "releases": {
                    "nodes": [{"isDraft": False, "publishedAt": "2026-12-10T00:00:00Z"}]
                },
                "latestTag": {"nodes": []},
                "mergedByUpdate": {
                    "nodes": [
                        {
                            "number": 10,
                            "createdAt": "2026-12-01T00:00:00Z",
                            "mergedAt": "2026-12-05T00:00:00Z",
                            "closedAt": "2026-12-05T00:00:00Z",
                            "updatedAt": "2026-12-20T00:00:00Z",
                        }
                    ],
                    "pageInfo": {"hasNextPage": True, "endCursor": "merged-c1"},
                },
                "mergedByCreate": {
                    "nodes": [
                        {
                            "number": 11,
                            "createdAt": "2026-12-28T00:00:00Z",
                            "mergedAt": "2026-12-29T00:00:00Z",
                            "closedAt": "2026-12-29T00:00:00Z",
                            "updatedAt": "2026-12-29T00:00:00Z",
                        }
                    ]
                },
                "openPrs": {
                    "nodes": [
                        {
                            "number": 12,
                            "createdAt": "2026-12-27T00:00:00Z",
                            "mergedAt": None,
                            "closedAt": None,
                            "updatedAt": "2026-12-27T00:00:00Z",
                        }
                    ],
                    "pageInfo": {"hasNextPage": True, "endCursor": "open-c1"},
                },
                "closedPrs": {
                    "nodes": [
                        {
                            "number": 13,
                            "createdAt": "2026-12-10T00:00:00Z",
                            "mergedAt": None,
                            "closedAt": "2026-12-15T00:00:00Z",
                            "updatedAt": "2026-12-15T00:00:00Z",
                        }
                    ],
                    "pageInfo": {"hasNextPage": True, "endCursor": "closed-c1"},
                },
            }
            data["r1"] = None  # missing/404 repo
            data["r2"] = {
                "stargazerCount": True,  # invalid bool stars -> None
                "releases": {"nodes": []},
                "latestTag": {
                    "nodes": [{"target": {"committedDate": "2026-10-01T00:00:00Z"}}]
                },
                "mergedByUpdate": {"nodes": [], "pageInfo": {"hasNextPage": False}},
                "mergedByCreate": {"nodes": []},
                "openPrs": {"nodes": [], "pageInfo": {"hasNextPage": False}},
                "closedPrs": {"nodes": [], "pageInfo": {"hasNextPage": False}},
            }
        else:
            # Second batch (r0 is Org/r15).
            data["r0"] = {
                "stargazerCount": 7,
                "releases": {"nodes": []},
                "latestTag": {
                    "nodes": [{"target": {"tagger": {"date": "2026-09-15T00:00:00Z"}}}]
                },
                "mergedByUpdate": {"nodes": [], "pageInfo": {"hasNextPage": False}},
                "mergedByCreate": {"nodes": []},
                "openPrs": {"nodes": [], "pageInfo": {"hasNextPage": False}},
                "closedPrs": {"nodes": [], "pageInfo": {"hasNextPage": False}},
            }
        return {"data": data}

    monkeypatch.setattr(se, "_github_graphql", _fake_gql)

    # 16 repos forces 2 GraphQL batches (batch size is 15).
    repos = ["Org/a-repo", "Org/b-missing", "Org/c-commit-tag"] + [
        f"Org/r{i:02d}" for i in range(3, 16)
    ]
    res = se.fetch_github_repo_metrics(repos, "tok", now)
    assert res["org/a-repo"]["stars"] == 42
    assert res["org/a-repo"]["last_release_date"] == "2026-12-10"
    assert res["org/a-repo"]["last_merge_date"] == "2026-12-29"
    assert res["org/a-repo"]["pr_stale_days_7d"] is not None
    assert res["org/b-missing"]["stars"] is None
    assert res["org/c-commit-tag"]["stars"] is None
    assert res["org/c-commit-tag"]["last_release_date"] == "2026-10-01"
    assert res["org/r15"]["stars"] == 7
    assert res["org/r15"]["last_release_date"] == "2026-09-15"

    # Also test _paginate_repo_prs early break on empty cursor & continuation with cursor.
    assert se._paginate_repo_prs("Org", "a", "OPEN", "", None, "tok") == []
    pag_calls = 0

    def _pag_two_pages(q: str, v: dict[str, Any] | None, t: str | None) -> dict[str, Any]:
        nonlocal pag_calls
        pag_calls += 1
        return {
            "data": {
                "repository": {
                    "pullRequests": {
                        "nodes": [
                            {
                                "number": pag_calls,
                                "createdAt": "2026-12-01T00:00:00Z",
                                "mergedAt": None,
                                "closedAt": None,
                                "updatedAt": "2026-12-20T00:00:00Z",
                            }
                        ],
                        "pageInfo": {
                            "hasNextPage": pag_calls < 2,
                            "endCursor": f"c{pag_calls}",
                        },
                    }
                }
            }
        }

    monkeypatch.setattr(se, "_github_graphql", _pag_two_pages)
    rows = se._paginate_repo_prs("Org", "a", "OPEN", "c0", now - timedelta_days(365), "tok")
    assert [r["number"] for r in rows] == [1, 2]


def timedelta_days(days: int):
    from datetime import timedelta

    return timedelta(days=days)


def test_fetch_github_pr_and_hf_metrics(monkeypatch: pytest.MonkeyPatch):
    assert se.fetch_github_pr_metrics([], "tok", "2027-01-01") == {}
    assert se.fetch_github_pr_metrics(["Org/Repo#1"], None, "2027-01-01")["org/repo#1"][
        "last_merge_date"
    ] is None

    monkeypatch.setattr(
        se,
        "_github_graphql",
        lambda q, v, t: {
            "data": {
                "p0": {"pullRequest": {"merged": True, "mergedAt": "2026-11-11T10:00:00Z"}},
                "p1": {"pullRequest": {"merged": False, "mergedAt": None}},
                "p2": {"pullRequest": None},
            }
        },
    )
    pr_res = se.fetch_github_pr_metrics(
        ["Org/Repo#1", "Org/Repo#2", "Org/Repo#3"], "tok", "2027-01-01"
    )
    assert pr_res["org/repo#1"]["last_merge_date"] == "2026-11-11"
    assert pr_res["org/repo#2"]["last_merge_date"] is None
    assert pr_res["org/repo#3"]["last_merge_date"] is None

    seen_headers: list[dict[str, str]] = []

    def _fake_get(url: str, headers: dict[str, str], timeout: int = 20) -> Any:
        seen_headers.append(dict(headers))
        if "datasets/scrollprize/good" in url:
            return {"lastModified": "2026-12-03T12:34:56.000Z"}
        if "models/scrollprize/err" in url:
            raise urllib.error.URLError("offline")
        return {"lastModified": "bad"}

    monkeypatch.setattr(se, "_http_get_json", _fake_get)
    hf_res = se.fetch_hf_metrics(
        [
            ("hf_dataset", "scrollprize/good"),
            ("hf_model", "scrollprize/err"),
            ("hf_model", "scrollprize/short"),
        ],
        "hf_tok",
        "2027-01-01",
    )
    assert hf_res[("hf_dataset", "scrollprize/good")]["last_release_date"] == "2026-12-03"
    assert hf_res[("hf_model", "scrollprize/err")]["last_release_date"] is None
    assert hf_res[("hf_model", "scrollprize/short")]["last_release_date"] is None
    assert all(h["Authorization"] == "Bearer hf_tok" for h in seen_headers)

    seen_headers.clear()
    se.fetch_hf_metrics([("hf_dataset", "scrollprize/good")], None, "2027-01-01")
    assert "Authorization" not in seen_headers[0]


# ---------------------------------------------------------------------------
# scripts/sync_ecosystem.py — discovery
# ---------------------------------------------------------------------------


def test_slug_license_and_org_repo_helpers(monkeypatch: pytest.MonkeyPatch):
    assert se._slugify("  My Cool/Repo!!  ") == "my-cool-repo"
    assert se._slugify("!!!") == "resource"

    seen: set[str] = set()
    assert se._unique_id("Foo", seen) == "foo"
    assert se._unique_id("Foo", seen) == "foo-2"
    assert se._unique_id("Foo", seen) == "foo-3"

    assert se._format_spdx_license({"license": {"spdx_id": "Apache-2.0"}}) == "Apache-2.0"
    assert se._format_spdx_license({"license": {"spdx_id": "NOASSERTION"}}) == "Unspecified"
    assert se._format_spdx_license({}) == "Unspecified"

    assert se._format_hf_license({"cardData": {"license": "mit"}}) == "mit"
    assert se._format_hf_license({"tags": ["task:seg", "license:apache-2.0"]}) == "apache-2.0"
    assert se._format_hf_license({}) == "See HF model card"

    # Paginated _fetch_org_repos (100 items on page 1 -> fetches page 2 -> stops).
    pages = {
        "page=1": [{"name": f"r{i}"} for i in range(100)],
        "page=2": [{"name": "last"}],
    }
    monkeypatch.setattr(
        se,
        "_http_get_json",
        lambda url, headers, timeout=25: pages["page=1"] if url.endswith("&page=1") else pages["page=2"],
    )
    assert len(se._fetch_org_repos("ScrollPrize", "tok")) == 101

    monkeypatch.setattr(se, "_http_get_json", lambda url, headers, timeout=25: [])
    assert se._fetch_org_repos("ScrollPrize", "tok") == []


def test_discover_official_github_repos(monkeypatch: pytest.MonkeyPatch):
    fake_repos = [
        {"name": "", "full_name": "ScrollPrize/"},
        {"name": "priv", "full_name": "ScrollPrize/priv", "private": True},
        {"name": "old", "full_name": "ScrollPrize/old", "archived": True},
        {"name": "excluded", "full_name": "ScrollPrize/excluded"},
        {"name": "Existing", "full_name": "ScrollPrize/Existing"},
        {
            "name": "new-tool",
            "full_name": "ScrollPrize/new-tool",
            "html_url": "https://github.com/ScrollPrize/new-tool",
            "description": "Brand new tool",
            "license": {"spdx_id": "MIT"},
        },
        {
            "name": "override-tool",
            "full_name": "ScrollPrize/override-tool",
            "description": "",
            "license": {"spdx_id": "NOASSERTION"},
        },
    ]
    monkeypatch.setattr(se, "_fetch_org_repos", lambda org, token: fake_repos)

    config = {
        "github_orgs": {
            "ScrollPrize": {
                "include_archived": False,
                "exclude_repos": ["excluded"],
                "default_category": "official-portals-open-data",
                "default_kind": "tool",
                "default_author": "ScrollPrize",
                "overrides": {
                    "ScrollPrize/override-tool": {
                        "id": "custom-ov",
                        "title": "Override Tool",
                        "category": "not-a-valid-category",
                        "kind": "viewer",
                        "author": "SP Team",
                        "license": "Apache-2.0",
                        "summary": "Explicit summary.",
                    }
                },
            }
        }
    }
    existing_repos = {"scrollprize/existing"}
    existing_ids: set[str] = set()
    discovered = se.discover_official_github_repos(config, existing_repos, existing_ids, "tok")
    assert [d["id"] for d in discovered] == ["scrollprize-new-tool", "custom-ov"]
    assert discovered[0]["official"] is True
    assert discovered[0]["license"] == "MIT"
    assert discovered[0]["summary"] == "Brand new tool"
    assert discovered[1]["category"] == "official-portals-open-data"
    assert discovered[1]["kind"] == "viewer"
    assert discovered[1]["license"] == "Apache-2.0"

    # allow_repos filtering.
    config_allow = {
        "github_orgs": {
            "ScrollPrize": {
                "allow_repos": ["new-tool"],
            }
        }
    }
    allow_res = se.discover_official_github_repos(config_allow, set(), set(), "tok")
    assert [d["title"] for d in allow_res] == ["ScrollPrize/new-tool"]


def test_discover_hf_resources(monkeypatch: pytest.MonkeyPatch):
    def _fake_get(url: str, headers: dict[str, str], timeout: int = 25) -> Any:
        if "/datasets?" in url:
            return [
                {"id": "scrollprize/priv-ds", "private": True},
                {"id": "scrollprize/gated-ds", "gated": True},
                {"id": "scrollprize/skip-ds"},
                {"id": "scrollprize/existing-ds"},
                {"id": "scrollprize/new-ds", "tags": ["license:cc-by-nc-4.0"]},
            ]
        return [
            {"id": "", "private": False},
            {"id": "scrollprize/priv-m", "private": True},
            {"id": "scrollprize/exp-ckpt-001"},
            {"id": "scrollprize/existing-m"},
            {"id": "scrollprize/new-m", "cardData": {"license": "mit"}},
        ]

    monkeypatch.setattr(se, "_http_get_json", _fake_get)
    config = {
        "huggingface_authors": ["scrollprize"],
        "huggingface": {
            "exclude_datasets": ["scrollprize/skip-ds"],
            "exclude_model_patterns": [r"ckpt-\d+$"],
            "overrides": {
                "datasets/scrollprize/new-ds": {"title": "New Official Dataset"},
                "scrollprize/new-m": {"summary": "Official model summary."},
            },
        },
    }
    existing_urls = {
        se.normalize_url_key("https://huggingface.co/datasets/scrollprize/existing-ds"),
        se.normalize_url_key("https://huggingface.co/scrollprize/existing-m"),
    }
    discovered = se.discover_hf_resources(config, existing_urls, set(), "hf_tok")
    assert len(discovered) == 2
    assert discovered[0]["kind"] == "dataset"
    assert discovered[0]["title"] == "New Official Dataset"
    assert discovered[0]["license"] == "cc-by-nc-4.0"
    assert discovered[0]["official"] is True
    assert discovered[1]["kind"] == "model"
    assert discovered[1]["summary"] == "Official model summary."
    assert discovered[1]["license"] == "mit"
    assert discovered[1]["official"] is True


def test_discover_community_projects(monkeypatch: pytest.MonkeyPatch):
    assert se.discover_community_projects({}, set(), set(), set(), "tok") == []

    md_doc = "\n".join(
        [
            "# Community Projects",
            "## Viewers",
            "- [Good Viewer](https://github.com/alice/good-viewer)",
            "- [Archived Repo](https://github.com/alice/archived-repo)",
            "- [Broken Repo](https://github.com/alice/broken-repo)",
            "- [Ignored Exact](https://example.org/ignored)",
            "- [Ignored Sub](https://onedrive.live.com/bad)",
            "- [Existing Repo](https://github.com/bob/existing)",
            "- [Override Entry](https://example.org/override)",
            "### Unknown Subsection",
            "- [Plain Site](https://example.org/plain)",
        ]
    )
    encoded_md = base64.b64encode(md_doc.encode("utf-8")).decode("ascii")

    def _fake_get(url: str, headers: dict[str, str], timeout: int = 25) -> Any:
        if "/contents/" in url:
            return {"content": encoded_md}
        if url.endswith("/repos/alice/good-viewer"):
            return {"archived": False, "description": "Fast scroll viewer", "license": {"spdx_id": "MIT"}}
        if url.endswith("/repos/alice/archived-repo"):
            return {"archived": True}
        if url.endswith("/repos/alice/broken-repo"):
            raise urllib.error.URLError("404")
        raise AssertionError(f"Unexpected URL: {url}")

    monkeypatch.setattr(se, "_http_get_json", _fake_get)
    config = {
        "community_projects_source": {
            "repo": "ScrollPrize/villa",
            "path": "scrollprize.org/docs/20_community_projects.md",
            "ignored_community_urls": ["https://example.org/ignored"],
            "ignored_url_substrings": ["onedrive.live.com"],
            "section_category_map": {"viewers": "interactive-viewers-visualization"},
            "overrides": {
                "https://example.org/override": {
                    "id": "custom-community",
                    "title": "Custom Community",
                    "category": "invalid-cat",
                    "kind": "portal",
                    "author": "Community Team",
                    "license": "CC-BY-4.0",
                    "summary": "Custom summary.",
                }
            },
        }
    }
    discovered = se.discover_community_projects(
        config,
        existing_url_keys=set(),
        existing_repo_keys={"bob/existing"},
        existing_ids=set(),
        token="tok",
    )
    assert [d["id"] for d in discovered] == ["good-viewer", "custom-community", "plain-site"]
    assert discovered[0]["category"] == "interactive-viewers-visualization"
    assert discovered[0]["author"] == "alice"
    assert discovered[0]["summary"] == "Fast scroll viewer"
    assert discovered[0]["license"] == "MIT"
    assert discovered[1]["category"] == "competitions-milestones-community"
    assert discovered[1]["kind"] == "portal"
    assert discovered[2]["category"] == "interactive-viewers-visualization"


# ---------------------------------------------------------------------------
# scripts/sync_ecosystem.py — end-to-end sync_catalog & CLI
# ---------------------------------------------------------------------------


def test_sync_catalog_and_cli_end_to_end(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    now = datetime(2027, 1, 1, 12, 0, tzinfo=timezone.utc)
    entries = [
        _make_entry(
            id="sp-villa",
            title="Villa",
            url="https://github.com/ScrollPrize/villa",
            official=False,  # should be reclassified True
        ),
        _make_entry(
            id="missing-repo",
            title="Missing",
            url="https://github.com/someone/missing",
        ),
        _make_entry(
            id="some-pr",
            title="Some PR",
            url="https://github.com/ScrollPrize/villa/pull/10",
            official=True,  # should be reclassified False
        ),
        _make_entry(
            id="hf-ds",
            title="HF DS",
            category="huggingface-models-datasets",
            kind="dataset",
            url="https://huggingface.co/datasets/scrollprize/ds",
        ),
        _make_entry(
            id="plain-portal",
            title="Portal",
            url="https://scrollprize.org",
            kind="portal",
        ),
    ]
    config = {"github_orgs": {}, "huggingface_authors": []}

    monkeypatch.setattr(
        se,
        "discover_official_github_repos",
        lambda cfg, repos, ids, tok: [
            {
                "id": "new-gh",
                "title": "New GH",
                "category": "official-portals-open-data",
                "kind": "tool",
                "url": "https://github.com/ScrollPrize/new-gh",
                "author": "ScrollPrize",
                "license": "MIT",
                "summary": "New repo.",
                "official": True,
            }
        ],
    )
    monkeypatch.setattr(se, "discover_hf_resources", lambda cfg, urls, ids, tok: [])
    monkeypatch.setattr(
        se, "discover_community_projects", lambda cfg, urls, repos, ids, tok: []
    )
    monkeypatch.setattr(
        se,
        "fetch_github_repo_metrics",
        lambda repos, tok, now_dt: {
            "scrollprize/villa": {
                **se.empty_metrics("2027-01-01"),
                "stars": 999,
                "last_release_date": "2026-12-20",
            },
            "scrollprize/new-gh": {
                **se.empty_metrics("2027-01-01"),
                "stars": 5,
            },
            "someone/missing": se.empty_metrics("2027-01-01"),
        },
    )
    monkeypatch.setattr(
        se,
        "fetch_github_pr_metrics",
        lambda prs, tok, md: {
            "scrollprize/villa#10": {
                **se.empty_metrics(md),
                "last_merge_date": "2026-11-30",
            }
        },
    )
    monkeypatch.setattr(
        se,
        "fetch_hf_metrics",
        lambda targets, tok, md: {
            ("hf_dataset", "scrollprize/ds"): {
                **se.empty_metrics(md),
                "last_release_date": "2026-12-01",
            }
        },
    )

    updated, report = se.sync_catalog(
        entries,
        config,
        now=now.replace(tzinfo=None),
        github_token="tok",
        hf_token="hf",
        skip_discovery=False,
    )
    assert report["total"] == 6
    assert report["added_ids"] == ["new-gh"]
    assert report["missing_github_repos"] == ["someone/missing"]
    by_id = {e["id"]: e for e in updated}
    assert by_id["sp-villa"]["official"] is True
    assert by_id["sp-villa"]["stars"] == 999
    assert by_id["some-pr"]["official"] is False
    assert by_id["some-pr"]["last_merge_date"] == "2026-11-30"
    assert by_id["hf-ds"]["last_release_date"] == "2026-12-01"
    assert by_id["plain-portal"]["official"] is True
    assert tuple(by_id["sp-villa"].keys()) == se.ENTRY_KEY_ORDER

    # CLI tests: --check returns 1 on drift, --write updates file, subsequent --check returns 0.
    catalog_path = tmp_path / "resources.json"
    config_path = tmp_path / "config.json"
    catalog_path.write_text(se.render_catalog_json(entries), encoding="utf-8")
    config_path.write_text(json.dumps(config), encoding="utf-8")
    monkeypatch.setattr(se, "resolve_github_token", lambda: "tok")
    monkeypatch.setattr(se, "resolve_hf_token", lambda: "hf")

    assert (
        se.main(
            [
                "--catalog",
                str(catalog_path),
                "--config",
                str(config_path),
                "--now",
                "2027-01-01T12:00:00Z",
                "--check",
            ]
        )
        == 1
    )
    out_and_err = capsys.readouterr()
    assert "SYNC REPORT:" in out_and_err.out
    assert "Added IDs: new-gh" in out_and_err.out
    assert "Missing/null GitHub repos: someone/missing" in out_and_err.out
    assert "DRIFT:" in out_and_err.err

    assert (
        se.main(
            [
                "--catalog",
                str(catalog_path),
                "--config",
                str(config_path),
                "--now",
                "2027-01-01T12:00:00Z",
                "--skip-discovery",
                "--write",
            ]
        )
        == 0
    )
    assert "WROTE " in capsys.readouterr().out

    assert (
        se.main(
            [
                "--catalog",
                str(catalog_path),
                "--config",
                str(config_path),
                "--now",
                "2027-01-01T12:00:00Z",
                "--skip-discovery",
                "--check",
            ]
        )
        == 0
    )
    assert "SYNC REPORT:" in capsys.readouterr().out
