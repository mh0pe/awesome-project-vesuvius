# Contributing to Awesome Project Vesuvius

Thank you for helping keep this curated [Vesuvius Challenge](https://scrollprize.org/) catalog accurate, reproducible, and machine-validated.

## What Belongs Here

- **Verified public resources only:** Open-source GitHub repositories, Hugging Face models/weights/datasets, official portals, open-data archives, technical reports, formal proof suites, peer-reviewed papers, preprints, benchmarks, and public competition write-ups.
- **Complementary scope:** This catalog complements the official [`scrollprize.org/community_projects`](https://scrollprize.org/community_projects) directory by indexing Hugging Face releases, research preprints, cross-scan registration, formal verification, late-2026/2027 tools, and structured JSON metadata.
- **No private, sealed, or unapproved material:** Never add private filesystem paths, raw email addresses, credentials, unpublished papyrus readings, sealed-scroll coordinates, raw CT volume arrays, or third-party model weights.

## Catalog Schema (Exact 17 Keys)

Every entry in [`catalog/resources.json`](catalog/resources.json) must contain **exact** keys (no missing or extra keys):

- **8 non-empty strings:**
  - `id`: unique lowercase slug (`[a-z0-9][a-z0-9._-]*`)
  - `title`: concise human-readable title (must not contain `📜`)
  - `category`: one of the 12 canonical category slugs in [`scripts/validate_catalog.py`](scripts/validate_catalog.py)
  - `kind`: one of `portal`, `tool`, `viewer`, `model`, `dataset`, `benchmark`, `proof`, `paper`, `report`, `competition`, `community`, `material`
  - `url`: unique valid `http(s)` URL with a dot in the hostname
  - `author`: maintainer or organization
  - `license`: SPDX identifier or declared license (use `Unspecified` / `Open Data` / `Public` if upstream does not specify one)
  - `summary`: concise factual description grounded in the upstream resource
- **Official badge flag (1 boolean):**
  - `official`: `true` or `false` (strict JSON boolean, never `0`/`1`). Official releases display the `📜` badge automatically in `README.md`. The validator rejects `official: true` on non-official lookalike URLs (`/pull/`, `/issues/`, `/community-uploads/`, `/bruniss-uploads/`, `/discussion/`, `kaggle.com/code/`, `kaggle.com/datasets/`, `github.com/mh0pe/`, `huggingface.co/mh0pe/`).
- **Metric dates (2 nullable `YYYY-MM-DD` strings):**
  - `last_release_date`: latest release date or `null`
  - `last_merge_date`: latest merged PR / default-branch merge date or `null`
- **Window-bounded PR staleness (4 nullable floats):**
  - `pr_stale_days_7d` (in `[0, 7]`), `pr_stale_days_30d` (in `[0, 30]`), `pr_stale_days_90d` (in `[0, 90]`), `pr_stale_days_365d` (in `[0, 365]`), or `null` when unavailable / zero overlapping PRs.
- **Popularity & freshness (2 fields):**
  - `stars`: non-negative integer or `null`
  - `metrics_updated_at`: required `YYYY-MM-DD` snapshot date

## Deterministic Sorting & README Generation

Entries in `catalog/resources.json` must be sorted in exact `entry_sort_key` order (defined in [`scripts/validate_catalog.py`](scripts/validate_catalog.py)):

1. Canonical category order (12 categories)
2. `last_release_date` DESC (`null` last)
3. `last_merge_date` DESC (`null` last)
4. `pr_stale_days_7d` → `30d` → `90d` → `365d` ASC (`null` last)
5. `stars` DESC (`null` last)
6. `official` (`true` before `false`)
7. `title` case-insensitive ASC
8. `id` ASC

Do **not** hand-edit the generated tables or stats block in [`README.md`](README.md). After updating `catalog/resources.json`, regenerate `README.md` deterministically:

```bash
python3 scripts/build_readme.py --write
```

This preserves line 1 (`# Awesome Project Vesuvius ...`), line 3 (the canonical 8-repo portfolio crosslink bar), category headings, badges, preprint `[MD · PDF · TeX]` links, and the verbatim `--stats` block.

## Automated Official Curation

[`scripts/sync_ecosystem.py`](scripts/sync_ecosystem.py) runs daily via [`.github/workflows/sync-ecosystem.yml`](.github/workflows/sync-ecosystem.yml) (`06:17 UTC` + `workflow_dispatch`) to refresh repository metrics and discover official releases from:

1. `ScrollPrize` GitHub organization
2. `educelab` GitHub organization
3. Hugging Face `scrollprize` models & datasets
4. `ScrollPrize/villa:scrollprize.org/docs/20_community_projects.md`

Denylists, category pins, and explicit overrides are configured in [`catalog/curation_config.json`](catalog/curation_config.json). Filtering out scratch checkpoints and adding arXiv/Discord/community entries remain human-curated via pull requests.

## Local Verification

Before opening a pull request, run the full validation suite:

```bash
python3 scripts/validate_catalog.py --check
python3 scripts/build_readme.py --check
python3 -m pytest --cov=scripts --cov=tools --cov-config=.coveragerc --cov-fail-under=95 tests
```

If you change `scripts/` or `tools/` significantly, update `assets/coverage.svg` so the badge stays within `1.0` percentage point of measured coverage.

## Commit Conventions & Versioning

This repository uses [Conventional Commits](https://www.conventionalcommits.org/) enforced by [Commitizen](https://commitizen-tools.github.io/commitizen/) with a custom `year.month.revisionLetter` calendar scheme (`2027.1.a`, `2027.1.b`, ..., `2027.2.a`) defined in [`tools/cz_year_month_letter.py`](tools/cz_year_month_letter.py).

```bash
cz check --message "feat: add new surface tracing tool"
```

## Docker Check

```bash
docker build -t awesome-project-vesuvius:ci .
docker run --rm awesome-project-vesuvius:ci
```
