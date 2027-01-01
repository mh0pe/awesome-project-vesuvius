# Contributing to Awesome Project Vesuvius

Thank you for helping keep this curated [Vesuvius Challenge](https://scrollprize.org/) catalog accurate, reproducible, and machine-validated.

## What Belongs Here

- **Verified public resources only:** Open-source GitHub repositories, Hugging Face models/weights/datasets, official portals, open-data archives, technical reports, formal proof suites, peer-reviewed papers, preprints, benchmarks, and public competition write-ups.
- **Complementary scope:** This catalog complements the official [`scrollprize.org/community_projects`](https://scrollprize.org/community_projects) directory by indexing Hugging Face releases, research preprints, cross-scan registration, formal verification, late-2026/2027 tools, and structured JSON metadata.
- **No private, sealed, or unapproved material:** Never add private filesystem paths, raw email addresses, credentials, unpublished papyrus readings, sealed-scroll coordinates, raw CT volume arrays, or third-party model weights.

## Adding or Updating a Resource

1. Add or update the entry in `catalog/resources.json`. Every entry must include all 8 non-empty string fields:
   - `id`: unique lowercase slug (`[a-z0-9][a-z0-9._-]*`)
   - `title`: concise human-readable title
   - `category`: one of the 12 canonical category slugs in [`scripts/validate_catalog.py`](scripts/validate_catalog.py)
   - `kind`: one of `portal`, `tool`, `viewer`, `model`, `dataset`, `benchmark`, `proof`, `paper`, `report`, `competition`, `community`, `material`
   - `url`: unique valid `http(s)` URL with a dot in the hostname
   - `author`: maintainer or organization
   - `license`: SPDX identifier or declared license (use `Unspecified` / `Open Data` / `Public` if upstream does not specify one)
   - `summary`: concise factual description grounded in the upstream resource
2. Add the matching curated bullet (with the exact same `url`) under the corresponding heading in [`README.md`](README.md).
3. If catalog counts changed, refresh the verbatim `python3 scripts/validate_catalog.py --stats` output block in [`README.md`](README.md).
4. Keep line 1 (`# Awesome Project Vesuvius ...`) and line 3 (the canonical 8-repo portfolio crosslink bar) intact.

## Local Verification

Before opening a pull request, run the full validation suite:

```bash
python3 scripts/validate_catalog.py --check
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
