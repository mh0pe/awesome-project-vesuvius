# Awesome Project Vesuvius [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

*Part of my **Vesuvius Challenge** open-source portfolio: [vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) · [fast-ink-maps](https://github.com/mh0pe/fast-ink-maps) · [vesuvius-accelerators](https://github.com/mh0pe/vesuvius-accelerators) · [vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill) · [marks-between-scans](https://github.com/mh0pe/marks-between-scans) · [cut-and-rejoin](https://github.com/mh0pe/cut-and-rejoin) · [faster-herculex](https://github.com/mh0pe/faster-herculex) · [**awesome-project-vesuvius**](https://github.com/mh0pe/awesome-project-vesuvius) · [Research Preprints](https://github.com/mh0pe/vesuvius-worklog/tree/main/papers)*

[![CI](https://github.com/mh0pe/awesome-project-vesuvius/actions/workflows/ci.yml/badge.svg)](https://github.com/mh0pe/awesome-project-vesuvius/actions/workflows/ci.yml)
[![Sync Ecosystem](https://github.com/mh0pe/awesome-project-vesuvius/actions/workflows/sync-ecosystem.yml/badge.svg)](https://github.com/mh0pe/awesome-project-vesuvius/actions/workflows/sync-ecosystem.yml)
[![Coverage](assets/coverage.svg)](https://github.com/mh0pe/awesome-project-vesuvius/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776AB.svg)](https://www.python.org/)
[![Commitizen: 2027.1.a](https://img.shields.io/badge/Commitizen-2027.1.a-purple.svg)](pyproject.toml)

A curated, machine-validated catalog of open-source software, viewers, models, Hugging Face datasets, formal verification proofs, research preprints, and competition write-ups for the [Vesuvius Challenge](https://scrollprize.org/) — reading the carbonized Herculaneum papyri from X-ray micro-CT.

This repository **complements** the official [`scrollprize.org/community_projects`](https://scrollprize.org/community_projects) directory (`ScrollPrize/villa`'s Awesome Scroll Tools page) by additionally indexing **Hugging Face models, weights, and surface datasets**, **arXiv papers and 18 research preprints** (`MD · PDF · TeX`), **cross-scan registration pipelines**, **formal verification & Lean 4 proof suites**, **late-2026 / January 2027 accelerators and repair tools**, and a structured, schema-checked JSON registry ([`catalog/resources.json`](catalog/resources.json)) verified on every commit by [`scripts/validate_catalog.py`](scripts/validate_catalog.py) and rendered deterministically by [`scripts/build_readme.py`](scripts/build_readme.py).

> **Hygiene & Scope:** Every entry links strictly to a verified public resource. No private paths, credentials, raw CT arrays, third-party model weights, sealed-scroll coordinates, or unpublished papyrus readings are included. Official releases carry the 📜 badge, and automated curation syncs daily from `ScrollPrize`, `educelab`, and Hugging Face `scrollprize`. Two malformed upstream GitHub links from the community catalog snapshot (`lcparker/synthetic-pages` and `lcparker/Mask3D`) are corrected here; broken empty rows and third-party OneDrive links are omitted.

> **Sorting, Metrics & Official 📜 Legend**
>
> - **Deterministic sort order** within every category: `last_release_date` DESC → `last_merge_date` DESC → avg PR stale days (`7d / 30d / 90d / 365d`) ASC → `stars` DESC → official → title → id (`—` sorts last).
> - **Window-bounded PR staleness:** For PRs open during `[T - W, T]`, each column reports the average days spent unresolved inside `[T - W, T]`, bounded in `[0, W]` (`—` when zero PRs overlapped window `W`).
> - **Official badge (📜):** Marks official organizational releases (`ScrollPrize`, `scrollprize.org`, `educelab`, `huggingface.co/scrollprize`, `dl.ash2txt.org/full-scrolls`, official Kaggle/Discord/YouTube, and the mandatory EduceLab citation `arXiv:2304.02084`).
> - **Metrics snapshot date:** `2027-01-01` (refreshed daily by [`scripts/sync_ecosystem.py`](scripts/sync_ecosystem.py)).

## Ecosystem Map

```mermaid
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
```

## Catalog Overview

The catalog currently tracks **249 verified public resources** (**59 official 📜**) across **12/12 categories** (metrics snapshot: `2027-01-01`). Every URL in [`catalog/resources.json`](catalog/resources.json) is rendered in canonical sorted order below and verified automatically in CI.

## Contents

- [Ecosystem Map](#ecosystem-map)
- [Catalog Overview](#catalog-overview)
  - [Official Portals, Open Data & Specifications](#official-portals-open-data--specifications) (11)
  - [Data Access, Streaming, Compression & Open-Data Audits](#data-access-streaming-compression--open-data-audits) (17)
  - [Interactive Viewers, Cartography GUIs & 3D Visualization](#interactive-viewers-cartography-guis--3d-visualization) (21)
  - [3D Segmentation, Surface Tracing & Winding Estimation](#3d-segmentation-surface-tracing--winding-estimation) (46)
  - [Mesh Repair, Layer-Switch Cutting, Joining & Flattening](#mesh-repair-layer-switch-cutting-joining--flattening) (15)
  - [Cross-Scan Registration & Volume Alignment](#cross-scan-registration--volume-alignment) (7)
  - [Ink Detection Models & Accelerated Inference](#ink-detection-models--accelerated-inference) (35)
  - [Hugging Face Models, Checkpoints & Surface Datasets](#hugging-face-models-checkpoints--surface-datasets) (39)
  - [Letter Recognition, Papyrology, Evidence Fusion & Controls](#letter-recognition-papyrology-evidence-fusion--controls) (4)
  - [Formal Verification, Numerical Reproducibility & Audit Suites](#formal-verification-numerical-reproducibility--audit-suites) (9)
  - [Research Papers, Preprints & Technical Reports](#research-papers-preprints--technical-reports) (28)
  - [Competitions, Milestones & Community](#competitions-milestones--community) (17)
- [Automated Official Curation](#automated-official-curation)
- [Catalog CLI & Validation](#catalog-cli--validation)
- [Docker](#docker)
- [Contributing](#contributing)
- [License & Attribution](#license--attribution)

## Official Portals, Open Data & Specifications

Primary Vesuvius Challenge portals, open-data archives, the core `villa` monorepo, and official volumetric annotation cubes.

| Resource | Last Release | Last Merge | Avg PR Stale (7 / 30 / 90 / 365d) | ★ Stars | Summary |
| --- | :---: | :---: | :---: | ---: | --- |
| 📜 **[ScrollPrize/villa](https://github.com/ScrollPrize/villa)** *(Vesuvius Challenge · MIT)* | `2026-12-29` | `2026-12-31` | 4.4d / 11.6d / 11.7d / 9.8d | 408 | Core Vesuvius Challenge monorepo housing the vesuvius Python library, Volume Cartographer (VC3D), foundation tooling, and volume registration. |
| 📜 **[ScrollPrize/open-data](https://github.com/ScrollPrize/open-data)** *(Vesuvius Challenge · CC BY-NC 4.0 (data))* | — | `2026-03-04` | 7.0d / 17.1d / 17.1d / 6.8d | 6 | Documentation and quick-start notebooks for the AWS Open Data Sponsored repository of Vesuvius Challenge micro-CT volumes and annotations. |
| 📜 **[educelab/EduceLab-Scrolls](https://github.com/educelab/EduceLab-Scrolls)** *(EduceLab · Unspecified)* | — | — | — | 9 | Official EduceLab repository accompanying the EduceLab-Scrolls dataset for verifiable recovery of text from Herculaneum papyri using X-ray CT. |
| 📜 **[ScrollPrize/open-data-registry](https://github.com/ScrollPrize/open-data-registry)** *(Vesuvius Challenge / AWS Open Data · Apache-2.0)* | — | — | — | 2 | ScrollPrize fork of the AWS Open Data Registry hosting dataset metadata entries for publicly available Vesuvius Challenge data. |
| 📜 **[Awesome Scroll Tools (Official Community Projects)](https://scrollprize.org/community_projects)** *(Vesuvius Challenge Community · MIT)* | — | — | — | — | Official Vesuvius Challenge directory of awarded open-source community tools, materials, reports, and visualizations. |
| 📜 **[Denoised and Contrast-Enhanced Scroll Volumes](https://dl.ash2txt.org/full-scrolls/Scroll1/PHercParis4.volpkg/volumes_denoised_ce/)** *(Vesuvius Challenge · CC BY-NC 4.0)* | — | — | — | — | Public denoised and contrast-enhanced volumetric CT data directory following the standard open-data volpkg layout. |
| 📜 **[Scroll 1 Volumetric Sheet Annotation Cubes (Finished)](https://dl.ash2txt.org/full-scrolls/Scroll1/PHercParis4.volpkg/seg-volumetric-labels/finished_cubes/)** *(Vesuvius Challenge · CC BY-NC 4.0)* | — | — | — | — | Official finished 3D sheet instance annotation cubes released for training volumetric segmentation models. |
| 📜 **[Scroll 1 Volumetric Sheet Annotation Cubes (Open)](https://dl.ash2txt.org/full-scrolls/Scroll1/PHercParis4.volpkg/seg-volumetric-labels/cubes/)** *(Vesuvius Challenge · CC BY-NC 4.0)* | — | — | — | — | Additional Scroll 1 sub-volumes published for community sheet instance annotation. |
| 📜 **[ScrollPrize Data Browser (PHerc0139 example)](https://scrollprize.org/data_browser/PHerc0139)** *(Vesuvius Challenge · CC BY-NC 4.0 (data))* | — | — | — | — | Interactive web browser for inspecting open-data scroll scans, pyramid levels, surface predictions, and metadata. |
| 📜 **[Vesuvius Challenge Official Portal](https://scrollprize.org/)** *(Vesuvius Challenge · CC BY-NC 4.0 (data))* | — | — | — | — | Official portal for prizes, news, documentation, tutorials, and open-science updates for reading the Herculaneum papyri. |
| 📜 **[Vesuvius Challenge Open Data](https://scrollprize.org/data)** *(Vesuvius Challenge / EduceLab · CC BY-NC 4.0)* | — | — | — | — | Official catalog and access instructions for micro-CT scans, fragment volumes, surface meshes, and volumetric annotations. |

## Data Access, Streaming, Compression & Open-Data Audits

Libraries, chunk loaders, Zarr/OME-Zarr tooling, compression utilities, shared native kernels, and open-data integrity audits.

| Resource | Last Release | Last Merge | Avg PR Stale (7 / 30 / 90 / 365d) | ★ Stars | Summary |
| --- | :---: | :---: | :---: | ---: | --- |
| **[vesuvius-accelerators](https://github.com/mh0pe/vesuvius-accelerators)** *(mh0pe · MIT)* | `2026-12-31` | `2026-12-31` | 0.0d / 0.0d / 0.0d / 0.0d | 0 | Shared vesuvius_core package, portable C/OpenMP CT kernels, refcounted segment reader, memory guard, and Stage-2 tile screening. |
| 📜 **[vesuvius-c](https://github.com/ScrollPrize/villa/tree/main/vesuvius-c)** *(Vesuvius Challenge · MIT)* | `2026-12-29` | `2026-12-31` | 4.4d / 11.6d / 11.7d / 9.8d | 408 | Legacy C library for accessing Vesuvius Challenge data (deprecated in favor of the vesuvius Python library and VC3D). |
| 📜 **[ScrollPrize/vc-delta3d](https://github.com/ScrollPrize/vc-delta3d)** *(Vesuvius Challenge · MIT)* | `2026-11-12` | `2026-11-13` | 6.7d / 16.4d / 6.2d / 6.2d | 0 | Native C volumetric codec combining NG prediction and Delta3D directional predictors with SIMD kernels, entropy coding, and Python nanobind bindings. |
| **[DarthCeltic/argus](https://github.com/DarthCeltic/argus)** *(DarthCeltic · Apache-2.0)* | — | `2026-12-08` | — / 0.0d / 0.0d / 0.0d | 0 | Provenance-aware local instrument for auditing and managing Herculaneum scroll micro-CT workflows. |
| 📜 **[vesuvius (Python Data Library)](https://github.com/scrollprize/vesuvius)** *(Vesuvius Challenge · MIT)* | — | `2024-11-17` | — | 18 | Official Python library for streaming and accessing Vesuvius Challenge scroll CT volumes without storing terabytes locally. |
| **[VesuviusDataDownload](https://github.com/JamesDarby345/VesuviusDataDownload)** *(James Darby · Unspecified)* | — | `2024-10-24` | — | 8 | rclone helper scripts for fast, reliable downloads of large Vesuvius Challenge scroll datasets. |
| **[vesuvius_image](https://github.com/caethan/vesuvius_image)** *(Brett Olsen · Unspecified)* | — | `2023-04-02` | — | 0 | Utility for storing, viewing, and efficiently loading TIFF stacks via Zarr (later integrated into Khartes). |
| 📜 **[ScrollPrize/scroll2zarr](https://github.com/ScrollPrize/scroll2zarr)** *(Vesuvius Challenge · GPL-3.0)* | — | — | 7.0d / 27.2d / 40.6d / 40.6d | 0 | Official ScrollPrize fork of tools for converting Herculaneum scroll TIFF stacks into OME-Zarr volumetric data stores. |
| **[vesuvius-build](https://github.com/spelufo/vesuvius-build/tree/main)** *(Santiago Pelufo · Unspecified)* | — | — | — | 2 | Scripts converting TIFF stacks into progressive grid cells or HDF5 volumes for Ilastik and large-scale loading. |
| **[vesuvius-phalanx](https://github.com/mvrcii/phalanx)** *(Marcel Roth · Unspecified)* | — | — | — | 2 | Python library and CLI providing flexible access to volume and fragment scroll data. |
| **[llfio-chunkloader](https://github.com/climbmax123/LLFIOCunkloadingTestingAndBenching)** *(climbmax123 · Unspecified)* | — | — | — | 1 | C++ LLFIO-based (x, y, z) chunk loader benchmarked for faster, lower-overhead volumetric access than Zarr. |
| **[vesuvius-catalog](https://github.com/Schurkai/vesuvius-catalog)** *(Schurkai · Unspecified)* | — | — | — | 1 | Scriptable catalog CLI/library resolving S3/HTTPS URLs, sample assets, and OME-Zarr v2 openers under zarr-python 3. |
| **[scroll-data-audit](https://github.com/Bullo27/scroll-data-audit)** *(Matteo Bulloni · Unspecified)* | — | — | — | 0 | Open-data integrity auditor reconciling catalog metadata.json against Zarr arrays, filenames, scan metadata, and pyramid consistency. |
| **[scroll-data-preprocessing](https://github.com/usc-caisplusplus/scroll-data-preprocessing)** *(USC CAIS++ · Unspecified)* | — | — | — | 0 | Data preprocessing pipeline converting scroll datasets into Zarr format for faster ink-detection training. |
| **[vesuvius_basic_compression](https://github.com/OliverDaubney/vesuvius_basic_compression)** *(Oliver Daubney · Unspecified)* | — | — | — | 0 | Scripts to compress and mask scroll CT volumes for substantially reduced local storage footprints. |
| **[ScrollPrize/villa#3246 — Chunk-Grouped Zarr Sampling & Exact uint8 Stats](https://github.com/ScrollPrize/villa/pull/3246)** *(mh0pe · MIT)* | — | — | — | — | Upstream PR introducing chunk-grouped Zarr intensity sampling and exact 256-bin uint8 histogram statistics. |
| **[ScrollPrize/villa#3249 — Safe mmap WSM Checkpoint Loading](https://github.com/ScrollPrize/villa/pull/3249)** *(mh0pe · MIT)* | — | — | — | — | Upstream PR loading WSM checkpoints with weights_only=True and mmap=True for 3.65x faster load and 3.68x lower peak RAM. |

## Interactive Viewers, Cartography GUIs & 3D Visualization

Desktop and browser viewers, manual annotation GUIs, slab browsers, and pipeline visualizers for scroll CT volumes and meshes.

| Resource | Last Release | Last Merge | Avg PR Stale (7 / 30 / 90 / 365d) | ★ Stars | Summary |
| --- | :---: | :---: | :---: | ---: | --- |
| **[TOMOS: Slices of Eight Closed Scrolls](https://andreashad04.github.io/tomos/)** *(Andreas Hadjinicolaou · CC-BY-NC-4.0)* | `2026-12-30` | — | — | 0 | Browser viewer for eight closed scrolls rebuilt from the public X-ray pictures, one full slice every half millimetre. |
| 📜 **[VC3D (Volume Cartographer in Villa)](https://github.com/ScrollPrize/villa/tree/main/volume-cartographer)** *(Vesuvius Challenge · MIT)* | `2026-12-29` | `2026-12-31` | 4.4d / 11.6d / 11.7d / 9.8d | 408 | Interactive 3D application for viewing, segmenting, editing, and virtually unwrapping Herculaneum scroll volumes. |
| **[vesuvius-gui](https://github.com/jrudolph/vesuvius-gui)** *(Johannes Rudolph · Unspecified)* | `2025-09-08` | `2025-09-08` | — | 9 | Single-binary desktop GUI for rendering scroll volumes and segments on the fly. |
| **[vesuvius-render](https://github.com/jrudolph/vesuvius-gui?tab=readme-ov-file#vesuvius-render)** *(Johannes Rudolph · Unspecified)* | `2025-09-08` | `2025-09-08` | — | 9 | Self-contained CPU segment renderer streaming CT data on the fly from OBJ meshes. |
| **[Segment Browser (vesuvius-browser)](https://github.com/jrudolph/vesuvius-browser)** *(Johannes Rudolph · Unspecified)* | `2025-02-28` | — | — | 5 | Web-based browser for inspecting layers and open-source ink-detection outputs across released scroll segments. |
| **[Crackle Viewer](https://github.com/schillij95/Crackle-Viewer)** *(Julian Schilliger · Unspecified)* | `2024-11-07` | `2024-04-08` | — | 11 | Viewer and annotation interface for browsing surface volumes of rendered segments. |
| **[Vesuvius Challenge Whiteboard](https://github.com/tomhsiao1260/vc-whiteboard/tree/dev)** *(Yao Hsiao & Dalufishe · Unspecified)* | `2023-08-04` | `2023-06-13` | — | 14 | Collaborative whiteboard web interface for reviewing volumetric scroll coverage. |
| **[Volume Viewer (vc-whiteboard demo-3)](https://github.com/tomhsiao1260/vc-whiteboard/tree/demo-3)** *(Yao Hsiao · Unspecified)* | `2023-08-04` | `2023-06-13` | — | 14 | Segmentation-team volume viewer tracking already-annotated scroll segments. |
| **[Khartes](https://github.com/KhartesViewer/khartes)** *(Chuck (KhartesViewer) · Unspecified)* | `2023-07-11` | `2025-05-30` | 7.0d / 30.0d / 90.0d / 365.0d | 20 | Interactive viewer and manual mesh-creation tool with live preview of rendered papyrus segments. |
| **[wj-wt-ftt](https://github.com/tomhsiao1260/wj-wt-ftt)** *(Yao Hsiao & Dalufishe · Unspecified)* | — | `2024-09-23` | — | 1 | Interactive tool for viewing and annotating volumetric scroll CT data. |
| 📜 **[ScrollPrize/vesuvius-gui](https://github.com/ScrollPrize/vesuvius-gui)** *(Vesuvius Challenge · MPL-2.0)* | — | — | 7.0d / 27.5d / 41.6d / 41.6d | 1 | Official ScrollPrize fork of the GUI viewer for interactively browsing Vesuvius Challenge volumetric project data. |
| **[ScrollSlabViewer](https://github.com/Paul-G2/ScrollSlabViewer)** *(Paul Geiger · Unspecified)* | — | — | — | 11 | 3D slab viewer tailored to the Kaggle Vesuvius Challenge Surface Detection benchmark. |
| **[vesuvius-blender](https://github.com/spelufo/vesuvius-blender)** *(Santiago Pelufo · Unspecified)* | — | — | — | 6 | Blender tooling for exploring Herculaneum X-ray CT scans and meshes in 3D. |
| **[segment-viewer](https://github.com/tomhsiao1260/segment-viewer)** *(Yao Hsiao & Dalufishe · Unspecified)* | — | — | — | 5 | Web viewer helping segmentation contributors inspect which segments have been processed. |
| **[ScrollSleuth](https://github.com/Paul-G2/ScrollSleuth)** *(Paul Geiger · Unspecified)* | — | — | — | 1 | Web application supporting visual ink searching across segment volumes with multiple display modes. |
| 📜 **[ScrollPrize/neuroglancer](https://github.com/ScrollPrize/neuroglancer)** *(Vesuvius Challenge · Apache-2.0)* | — | — | — | 0 | Official ScrollPrize fork of Google's WebGL-based Neuroglancer viewer for streaming and inspecting large volumetric CT scans. |
| 📜 **[ScrollPrize/vc3d-deps](https://github.com/ScrollPrize/vc3d-deps)** *(Vesuvius Challenge · Unspecified)* | — | — | — | 0 | Prebuilt cross-platform dependency containers and build recipes for compiling and running Volume Cartographer 3D (VC3D). |
| **[Neuroglancer Mini](https://github.com/tomhsiao1260/neuroglancer-mini)** *(Yao Hsiao · Unspecified)* | — | — | — | 0 | Trimmed-down distribution of Neuroglancer adapted for exploring scroll CT data. |
| **[pipeline-visualize](https://github.com/tomhsiao1260/pipeline-visualize)** *(Yao Hsiao · Unspecified)* | — | — | — | 0 | Interactive visualizer for the initial processing stages of the ThaumatoAnakalyptor pipeline. |
| **[vesuvius-compare](https://github.com/giorgioangel/vesuvius-compare/)** *(Giorgio Angelotti · Unspecified)* | — | — | — | 0 | Visualization tool for comparing different point-cloud extraction methods on scroll CT data. |
| **[Scroll Viewer](https://github.com/lukeboi/scroll-viewer)** *(Luke Farritor · Unspecified)* | — | — | — | — | Fast, lightweight, extensible browser-based viewer for volumetric scroll data. |

## 3D Segmentation, Surface Tracing & Winding Estimation

Virtual unrolling toolkits, automatic sheet tracers, winding-number solvers, GPU MLS ports, training augmentations, and surface-prediction materials.

| Resource | Last Release | Last Merge | Avg PR Stale (7 / 30 / 90 / 365d) | ★ Stars | Summary |
| --- | :---: | :---: | :---: | ---: | --- |
| **[MITOS: Papyrus Fibres of Six Scrolls](https://github.com/AndreasHad04/mitos)** *(Andreas Hadjinicolaou · MIT AND CC-BY-NC-4.0)* | `2026-12-31` | — | — | 0 | 244,123 papyrus fibres of six closed scrolls as lines in the CT volumes (3,120 m), the net that finds them, and a command that says which turn a segment lies on. |
| **[PHYLLO: Seven Flat Blocks, Sheet by Sheet](https://github.com/AndreasHad04/herculaneum-stacks)** *(Andreas Hadjinicolaou · CC-BY-NC-4.0)* | `2026-12-30` | — | — | 0 | Seven flat blocks of Herculaneum papyrus with 560 layers numbered and laid flat as tifxyz meshes, with transforms to the 2.4 and 1.7 µm scans for six of them. |
| **[winding-sync](https://github.com/abundantjoe/winding-sync)** *(Joseph Balmaceda · Unspecified)* | `2026-07-30` | — | 7.0d / 30.0d / 90.0d / 156.8d | 0 | Structure-tensor relative winding constraint generator reconciled globally via exact L1 integer synchronization LP. |
| 📜 **[Volume Cartographer (EduceLab)](https://github.com/educelab/volume-cartographer)** *(EduceLab · GPL-3.0)* | `2026-03-23` | `2026-12-22` | 7.0d / 1.6d / 4.3d / 13.1d | 74 | Original virtual unwrapping toolkit and graphical annotation interface created by EduceLab. |
| **[scrollreading](https://github.com/WillStevens/scrollreading)** *(Will Stevens · Unspecified)* | `2026-01-01` | — | 7.0d / 30.0d / 89.7d / 149.6d | 3 | Flood-fill experiments for extracting non-intersecting papyrus surfaces from CT volumes. |
| **[VC with OME-Zarr & FASP Extensions](https://github.com/hendrikschilling/volume-cartographer)** *(Hendrik Schilling · GPL-3.0)* | `2025-02-24` | `2025-01-10` | — | 1 | Volume Cartographer fork with OME-Zarr live slicing, tiled tifxyz rendering, patch-consensus tracing, and winding diffusion. |
| **[Volumetric Segmentation Model with Labels](https://github.com/tspersonalgithub/march_2024_progress_submission)** *(Tim Skinner · Unspecified)* | `2024-03-31` | — | 7.0d / 30.0d / 90.0d / 365.0d | 2 | 3D deep learning model separating papyrus sheets from air gaps with accompanying labels. |
| **[Volume Cartographer (spacegaier Fork)](https://github.com/spacegaier/volume-cartographer)** *(Philip Allgaier · GPL-3.0)* | `2023-12-21` | `2025-05-17` | 7.0d / 30.0d / 90.0d / 365.0d | 9 | Actively maintained community fork of Volume Cartographer widely used for scroll segmentation. |
| **[ScrollFiesta](https://github.com/Hob3rMallow/scrollfiesta_public)** *(HariSeldon & contributors · Unspecified)* | — | `2027-01-01` | 6.9d / 28.9d / 25.4d / 32.1d | 7 | Virtual meshing and unwrapping pipeline for Herculaneum papyri with parameterization and portable CubeCL GPU acceleration. |
| **[HerculeX](https://github.com/adambetka2/HerculeX)** *(Adam Betka · MIT)* | — | `2026-12-12` | 5.0d / 4.3d / 3.3d / 3.3d | 1 | 3D papyrus sheet tracer (unroll-trace) and min-cut turn-number solver for virtual unrolling. |
| **[Scroll-Specific GPU Training Augmentations (villa#997)](https://github.com/ScrollPrize/villa/pull/997)** *(pscamillo · MIT)* | — | `2026-06-03` | — | — | GPU-native Squeeze, Decohesion, Warp, Ring, and Streak CT distortion augmentations with ablation benchmarks. |
| **[synthetic-pages](https://github.com/lcparker/synthetic-pages)** *(lcparker · Unspecified)* | — | `2025-06-07` | — | 1 | Generator producing artificial 3D scroll volumes and instance labels for pretraining segmentation networks (corrected upstream URL). |
| **[VC-Surface-Models](https://github.com/bruniss/VC-Surface-Models)** *(Sean Johnson · Unspecified)* | — | `2025-01-14` | — | 2 | Repository and write-up for community fiber and papyrus surface prediction models. |
| **[CPU Segment Rendering Commit](https://github.com/schillij95/ThaumatoAnakalyptor/commit/bcd382a0ef59b2a8566ec62a474479ea9d1bb8c2)** *(Julian Schilliger & Giorgio Angelotti · Unspecified)* | — | `2024-11-20` | — | 86 | CPU fallback rendering implementation for ThaumatoAnakalyptor surface extraction. |
| **[Fast Segment Rendering (sheet_to_mesh.py)](https://github.com/schillij95/ThaumatoAnakalyptor/blob/main/ThaumatoAnakalyptor/sheet_to_mesh.py)** *(Julian Schilliger · Unspecified)* | — | `2024-11-20` | — | 86 | GPU-accelerated segment rendering utility exporting surface volumes in multiple formats. |
| **[ThaumatoAnakalyptor](https://github.com/schillij95/ThaumatoAnakalyptor/tree/main)** *(Julian Schilliger · Unspecified)* | — | `2024-11-20` | — | 86 | Automatic segmentation pipeline combining gradient edge detectors and 3D point-cloud instance segmentation (2023 Grand Prize team). |
| 📜 **[quick-segment](https://github.com/educelab/quick-segment)** *(EduceLab · Unspecified)* | — | `2024-10-02` | — | 14 | Tool projecting outward from annotated Scroll 1 air gaps to build the early Monster Segments. |
| **[Volumetric_Instance_to_Mesh](https://github.com/JamesDarby345/Volumetric_Instance_to_Mesh/tree/main)** *(James Darby · Unspecified)* | — | `2024-09-05` | — | 3 | Tools converting volumetric sheet instance labels into OBJ meshes. |
| **[Volumetric_Vesuvius_Labelling](https://github.com/JamesDarby345/Volumetric_Vesuvius_Labelling)** *(James Darby · Unspecified)* | — | `2024-08-02` | — | 6 | Custom napari tooling for manually annotating volumetric scroll masks used in 3D segmentation training. |
| **[VA-Sheet-Tracer](https://github.com/teeohem96/VA-Sheet-Tracer)** *(Trevor, Tom, Babak & Boaz · Unspecified)* | — | `2023-08-29` | — | 0 | Sheet-tracing companion plugin extending VolumeAnnotate. |
| **[VolumeAnnotate](https://github.com/MosheLevy20/VolumeAnnotate)** *(Moshe Levy · Unspecified)* | — | `2023-05-01` | 7.0d / 30.0d / 90.0d / 365.0d | 18 | Partial Python reimplementation of Volume Cartographer for volume annotation workflows. |
| **[FASP — vc_grow_seg_from_segments & Winding Assignment](https://github.com/hendrikschilling/FASP?tab=readme-ov-file#vc_grow_seg_from_segments)** *(Hendrik Schilling · Unspecified)* | — | — | — | 7 | Documentation of patch-consensus tracing (vc_grow_seg_from_segments), winding diffusion (vc_tifxyz_winding), and quadmesh fill. |
| **[vesuvius-segment2voxel](https://github.com/giorgioangel/vesuvius-segment2voxel)** *(Giorgio Angelotti · Unspecified)* | — | — | — | 2 | Utility generating 1-voxel-thick volumetric segment labels from OBJ surface meshes. |
| **[Vesuvius_3D_datasets](https://github.com/JamesDarby345/Vesuvius_3D_datasets)** *(James Darby · Unspecified)* | — | — | — | 2 | Instance segmentation label assets prepared for 3D papyrus sheet training. |
| **[vesuvius_autoseg_preprocess](https://github.com/giorgioangel/vesuvius_autoseg_preprocess)** *(Giorgio Angelotti · Unspecified)* | — | — | — | 1 | Collection of scripts for preprocessing CT scroll volumes prior to automated segmentation. |
| **[eligible-spiral-dataset](https://github.com/ttendoscopie-creator/eligible-spiral-dataset)** *(ttendoscopie-creator · MIT)* | — | — | — | 0 | Survey of published assets for the 13 Grand-Prize-eligible Herculaneum scrolls and tooling to assemble a fit_spiral dataset. |
| **[faster-herculex](https://github.com/mh0pe/faster-herculex)** *(mh0pe · MIT / CC BY-NC 4.0 (samples))* | — | — | — | 0 | 1.7–2.3x faster byte-identical CPU sheet tracing and 6.0x faster incremental min-cut turn-number solver for HerculeX. |
| **[Hraun](https://github.com/SuperOptimizer/Hraun)** *(Forrest McDonald · Unspecified)* | — | — | — | 0 | Collection of Python utilities for manipulating and processing volumetric scroll CT data. |
| **[Mask3D for Scroll Volumes](https://github.com/lcparker/Mask3D)** *(lcparker · Unspecified)* | — | — | — | 0 | Mask3D instance segmentation architecture adapted for 3D papyrus scroll volumes (corrected upstream URL). |
| **[ScrollFiesta GPU-Accelerated MLS Benchmarks](https://github.com/pscamillo/scrollfiesta_public/blob/cuda-mls/BENCHMARKS.md)** *(pscamillo · Unspecified)* | — | — | — | 0 | Byte-identical OpenMP + CUDA FP32 MLS projection delivering roughly 6x throughput on ScrollFiesta. |
| **[scrollfiesta-mls-cubecl](https://github.com/altommo/scrollfiesta-mls-cubecl)** *(Alan Thompson (altommo) · Unspecified)* | — | — | — | 0 | Portable Rust/CubeCL MLS kernel targeting AMD, NVIDIA, and WGPU with weld-safety and strict parity checks. |
| **[scrollfiesta-mls-hip](https://github.com/altommo/scrollfiesta-mls-hip)** *(Alan Thompson (altommo) · Unspecified)* | — | — | — | 0 | Clean-room HIP/ROCm port of ScrollFiesta's MLS-midpoint kernel validated on AMD RX 9070 (gfx1201). |
| **[segmata](https://github.com/sgoutteb/segmata)** *(Stephane Gouttebroze · Unspecified)* | — | — | — | 0 | Surface refinement tool sharpening layer-32 rendering to improve segmentation accuracy. |
| **[spiral-fit-consumer-gpu](https://github.com/7jycwjmbfn-eng/spiral-fit-consumer-gpu)** *(Shuhan Yang · Unspecified)* | — | — | — | 0 | Drop-in bitwise-identical sparse cache and linking replacements running the villa spiral fitter on 12 GB consumer GPUs. |
| **[spiral-winding-audit](https://github.com/TAUIL-Abd-Elilah/spiral-winding-audit)** *(TAUIL-Abd-Elilah · MIT)* | — | — | — | 0 | Per-node audit and repair toolkit for spiral-fit windings (tifxyz) evaluated against neighboring layers and surface predictions. |
| **[vesuvius-automesh](https://github.com/spencerdavis-tx/vesuvius-automesh)** *(spencerdavis-tx · Unspecified)* | — | — | — | 0 | CPU-only, QC-gated automated surface harvesting pipeline producing 279 cm2 of checked Scroll 3 surface with failure records. |
| **[VOLUTA: Seven Whole Scrolls Unrolled](https://github.com/AndreasHad04/voluta)** *(Andreas Hadjinicolaou · CC-BY-NC-4.0)* | — | — | — | 0 | Seven closed scrolls (PHerc. Paris 4, 139, 332, 842, 1451, 1667, MANB) as flat tifxyz meshes with a number for every turn, six of them with ink, each with a page in the browser. |
| **[winding-ruler](https://github.com/pscamillo/winding-ruler)** *(pscamillo · Unspecified)* | — | — | — | 0 | Winding-pitch atlas across 36 scrolls plus qa_holescan for detecting silent z-slice loss in predict3d outputs. |
| **[adambetka2/herculex#21 — Byte-Identical Fast CPU Tracing](https://github.com/adambetka2/herculex/pull/21)** *(mh0pe · MIT)* | — | — | — | — | Upstream PR accelerating HerculeX CPU unroll-trace (1.7–2.3x) and incremental kept-flow turn cuts (10,883 SHA-256 verified files). |
| **[Community Large Segments Archive](http://dl.ash2txt.org/bruniss-uploads/)** *(Sean Johnson · CC BY-NC 4.0)* | — | — | — | — | Public archive of large community-traced scroll segments. |
| **[Gabor Filter for Surface Prediction (Kaggle)](https://www.kaggle.com/code/bluetriad/scroll4-gaborfilters/notebook?scriptVersionId=265957590)** *(Ayush Mishra · Unspecified)* | — | — | — | — | Kaggle notebook exploring Gabor filter responses for papyrus surface prediction on Scroll 4. |
| **[Large Autosegmentation of Scroll 5](https://dl.ash2txt.org/community-uploads/bruniss/p2_submission/s5_initial_trace/)** *(Hendrik Schilling & Sean Johnson · CC BY-NC 4.0)* | — | — | — | — | Early unsupervised large-scale autosegmentation trace of Scroll 5 (contains layer switches; inspect readme). |
| **[pretraining-advantage](https://github.com/lcparker/pretraining-advantage)** *(lcparker · Unspecified)* | — | — | — | — | Study of synthetic pretraining effects for Mask3D on scroll data, with pretrained and finetuned weights. |
| **[Rescaled 7.91 um Fragment Surfaces and Labels](https://dl.ash2txt.org/community-uploads/jrudolph/rescaled-fragments/)** *(Johannes Rudolph · CC BY-NC 4.0)* | — | — | — | — | Fragment surfaces and ink labels rescaled to 7.91 um voxel resolution to match scroll scans. |
| **[Scroll 1 & 3 Surface Predictions](https://dl.ash2txt.org/community-uploads/bruniss/p2_submission/)** *(Sean Johnson · CC BY-NC 4.0)* | — | — | — | — | Published volumetric papyrus surface prediction outputs for Scroll 1 and Scroll 3. |
| **[Scroll 4 Surface Predictions](https://dl.ash2txt.org/community-uploads/bruniss/Fiber-and-Surface-Models/Predictions/s4/)** *(Sean Johnson · CC BY-NC 4.0)* | — | — | — | — | Published volumetric papyrus surface predictions for Scroll 4. |

## Mesh Repair, Layer-Switch Cutting, Joining & Flattening

Tools for detecting self-intersections, repairing `tifxyz` metadata, cutting layer switches, joining patches, unmerging welds, and UV flattening.

| Resource | Last Release | Last Merge | Avg PR Stale (7 / 30 / 90 / 365d) | ★ Stars | Summary |
| --- | :---: | :---: | :---: | ---: | --- |
| **[cut-and-rejoin](https://github.com/mh0pe/cut-and-rejoin)** *(mh0pe · MIT)* | `2027-01-01` | `2026-12-31` | 0.0d / 0.0d / 0.0d / 0.0d | 0 | Two-trace layer-switch cutter and joiner producing larger tifxyz sheets, evaluated at equal area against ATLAS-30K. |
| **[OneSheet](https://github.com/praysimanjuntak/onesheet)** *(Pray Apostel (praysimanjuntak) · Unspecified)* | `2026-12-29` | — | — | 0 | Trace-repair and sheet-joining tool for combining traced Herculaneum papyrus patches into continuous surfaces. |
| **[sheetvote](https://github.com/samvsnvsn/sheetvote)** *(samvsnvsn · Unspecified)* | `2026-12-27` | — | — | 0 | Consensus voting utility for reconciling overlapping traced papyrus sheets. |
| **[windcheck](https://github.com/joe-carr-data/windcheck)** *(Josep Carreras · Unspecified)* | `2026-09-18` | — | — | 0 | Geometry-only self-intersection detector emitting transverse-clean tifxyz outputs and VC3D overlays. |
| **[tifxyz-repair](https://github.com/Nieuwlaar/tifxyz-repair)** *(Nieuwlaar · Unspecified)* | `2026-07-30` | — | 7.0d / 30.0d / 36.7d / 36.7d | 0 | Validates and atomically repairs stale tifxyz bounding boxes matching VC3D loader semantics (companion to villa#1272/#1285). |
| **[TIFXYZ Doctor](https://github.com/aviad12g/tifxyz-doctor)** *(Aviad Cohen · Unspecified)* | `2026-07-29` | `2026-07-29` | 7.0d / 30.0d / 90.0d / 99.9d | 0 | Deterministic QA and triage for TIFXYZ surface grids with sparse overlays, null controls, and overlap-isolated benchmarks. |
| 📜 **[OpenABF](https://github.com/educelab/OpenABF)** *(EduceLab · Apache-2.0)* | `2026-06-15` | `2026-12-03` | 3.8d / 10.3d / 30.3d / 5.1d | 63 | Single-header C++ library implementing angle-based flattening algorithms for virtual unwrapping of damaged cultural materials. |
| **[fiberjoin](https://github.com/rotem4997/fiberjoin)** *(Rotem Ashkenazi · Unspecified)* | — | `2027-01-01` | 0.0d / 0.0d / 0.0d / 0.0d | 0 | Fiber-guided sheet joining utility for linking traced papyrus segments. |
| **[Mesh Merging (mesh_merger.py)](https://github.com/schillij95/ThaumatoAnakalyptor/blob/main/ThaumatoAnakalyptor/mesh_merger.py)** *(Julian Schilliger · Unspecified)* | — | `2024-11-20` | — | 86 | Merges overlapping ThaumatoAnakalyptor segment meshes into a single continuous mesh. |
| **[Segment Flattening (slim_uv.py)](https://github.com/schillij95/ThaumatoAnakalyptor/blob/main/ThaumatoAnakalyptor/slim_uv.py)** *(Julian Schilliger & Giorgio Angelotti · Unspecified)* | — | `2024-11-20` | — | 86 | SLIM-based isometric-distortion-minimizing UV flattening integrated into ThaumatoAnakalyptor. |
| **[slim-flatboi](https://github.com/giorgioangel/slim-flatboi)** *(Giorgio Angelotti · Unspecified)* | — | — | — | 3 | Standalone SLIM flattening implementation minimizing isometric distortion for scroll segment meshes. |
| **[layerslip](https://github.com/cwklurks/layerslip)** *(cwklurks · Unspecified)* | — | — | — | 0 | Layer-switch analysis and repair utility for traced Herculaneum papyrus surfaces. |
| **[vesuvius-unmerge (unmerge-cli)](https://github.com/Jinhojeong/vesuvius-unmerge)** *(Jinho Jeong · Unspecified)* | — | — | — | 0 | Anisotropic random-walk splitter separating fused sheet instances from surrounding labels while refusing unsupported raw welds. |
| **[2D Projection Mesh Merging Prototype](https://gist.github.com/giorgioangel/b4cc56a5514335a2947adb058af2982b)** *(Giorgio Angelotti · Unspecified)* | — | — | — | — | Prototype merging overlapping segment meshes via 2D projection and planar retriangulation. |
| **[ScrollPrize/villa#3250 — WSM Residue-Aware Phase Unwrapping & QA](https://github.com/ScrollPrize/villa/pull/3250)** *(mh0pe · MIT)* | — | — | — | — | Upstream PR adding Goldstein branch-cut residue-aware phase unwrapping and winding/UV geometry QA for WSM. |

## Cross-Scan Registration & Volume Alignment

Local and parametric registration pipelines aligning traced surfaces, labels, and point clouds across rebuilt or multi-energy CT scans.

| Resource | Last Release | Last Merge | Avg PR Stale (7 / 30 / 90 / 365d) | ★ Stars | Summary |
| --- | :---: | :---: | :---: | ---: | --- |
| **[marks-between-scans](https://github.com/mh0pe/marks-between-scans)** *(mh0pe · MIT)* | `2027-01-01` | `2026-12-31` | 0.0d / 0.0d / 0.0d / 0.0d | 0 | Local sub-voxel registration transferring traced tifxyz sheets to rebuilt vctomo-pag1000 scans (0.19 vox pooled p90 across 1,047 sites). |
| 📜 **[ScrollPrize/villa Volume Registration](https://github.com/ScrollPrize/villa/tree/main/foundation/volume-registration)** *(Vesuvius Challenge · MIT)* | `2026-12-29` | `2026-12-31` | 4.4d / 11.6d / 11.7d / 9.8d | 408 | Official volume-registration foundation module inside ScrollPrize/villa for aligning multi-scan CT reconstructions. |
| **[HARMOS (vctomo-align)](https://github.com/AndreasHad04/vctomo-align)** *(Andreas Hadjinicolaou · MIT)* | `2026-12-25` | — | — | 0 | Parametric whole-volume registration transferring surfaces, labels, and points to rebuilt scans of 19 scrolls with helical view-phase models. |
| 📜 **[educelab/herc-pipeline](https://github.com/educelab/herc-pipeline)** *(EduceLab · All Rights Reserved)* | `2026-12-17` | — | 7.0d / 10.3d / 10.3d / 10.3d | 0 | EduceLab Herculaneum processing pipeline for photogrammetry, spectral imaging, registration, and web dataset generation on Slurm clusters (proprietary LICENSE). |
| 📜 **[educelab/registration-toolkit](https://github.com/educelab/registration-toolkit)** *(EduceLab · GPL-3.0)* | `2026-09-02` | `2026-12-22` | — / 0.0d / 0.0d / 2.9d | 2 | EduceLab toolkit for registering multipage, diachronic cultural-heritage imaging datasets. |
| **[VesuviusScrollAlignment](https://github.com/Paul-G2/VesuviusScrollAlignment)** *(Paul Geiger · Unspecified)* | — | — | — | 2 | Scripts and report demonstrating image registration across scroll volumes scanned at different energies and resolutions. |
| **[s2slabmap](https://github.com/OliverDaubney/s2slabmap)** *(Oliver Daubney · Unspecified)* | — | — | — | 0 | Segment-to-segment label mapping utility transferring ink annotations between overlapping renderings. |

## Ink Detection Models & Accelerated Inference

3D volumetric, segment-based, and fragment-based ink detectors, fast Rust/CUDA/single-fetch inference engines, and public prediction archives.

| Resource | Last Release | Last Merge | Avg PR Stale (7 / 30 / 90 / 365d) | ★ Stars | Summary |
| --- | :---: | :---: | :---: | ---: | --- |
| **[fast-ink-maps](https://github.com/mh0pe/fast-ink-maps)** *(mh0pe · MIT)* | `2027-01-01` | `2026-12-31` | 0.0d / 0.0d / 0.0d / 0.0d | 0 | Blackwell B200/B300 CUDA Reader V5 + V3 ink-map renderer and on-card cutter (7.2–7.7x faster at 5 depths). |
| **[KALAMOS: Ink Reader for Flattened Sheets](https://github.com/AndreasHad04/kalamos)** *(Andreas Hadjinicolaou · MIT)* | `2026-12-25` | — | — | 0 | One command that reads ink on flattened surface volumes with two nets (KALAMOS S: MIT weights, no reserved top third in its training), 105 test pages and an exam for other ink readers. |
| **[inkrs](https://github.com/praveenperera/inkrs)** *(praveenperera · Unspecified)* | `2026-11-25` | `2026-11-25` | 7.0d / 8.3d / 0.7d / 0.7d | 1 | Fast native Rust multi-GPU inference engine supporting Vesuvius Challenge Reader V3 ink-detection models. |
| 📜 **[ink-id](https://github.com/educelab/ink-id)** *(Stephen Parsons (EduceLab) · Unspecified)* | `2021-09-07` | — | — | 66 | EduceLab's foundational fragment ink-detection codebase for X-ray CT papyri. |
| **[vesuvius-autoresearch](https://github.com/mojomast/vesuvius-autoresearch)** *(mojomast · Unspecified)* | — | `2026-05-29` | — / — / — / 0.0d | 8 | Autonomous evidence-gated experiment harness for ink-detection research with metric contracts and promotion checks. |
| **[ScrollMAE](https://github.com/jgcarrasco/ScrollMAE)** *(Jorge García · Unspecified)* | — | `2024-11-12` | — | 1 | Masked-autoencoder pretraining and finetuning pipeline for 3D ResNet ink detection on unlabeled scroll data. |
| **[dino-ink-detection](https://github.com/jgcarrasco/dino-ink-detection)** *(Jorge García · Unspecified)* | — | `2024-08-28` | — | 2 | Unsupervised DINO experiments for label-free ink feature discovery in Herculaneum surface volumes. |
| **[Vesuvius-Grandprize-Winner](https://github.com/younader/Vesuvius-Grandprize-Winner)** *(Youssef Nader, Luke Farritor & Julian Schilliger · Unspecified)* | — | `2024-08-14` | 7.0d / 30.0d / 90.0d / 365.0d | 629 | 2023 Vesuvius Challenge Grand Prize winning ink-detection architecture and training code. |
| **[Vesuvius-Grandprize-Winner-Plus](https://github.com/jaredlandau/Vesuvius-Grandprize-Winner-Plus)** *(Jared Landau · Unspecified)* | — | `2024-07-19` | — | 2 | Extended version of the 2023 Grand Prize ink-detection script adding usability and experimentation features. |
| **[vesuvius-kintsugi](https://github.com/giorgioangel/vesuvius-kintsugi)** *(Giorgio Angelotti · Unspecified)* | — | `2023-11-29` | 7.0d / 30.0d / 90.0d / 365.0d | 4 | Floodfill surface-volume labeling utility for rendered papyrus segments. |
| **[Vesuvius-First-Letters](https://github.com/younader/Vesuvius-First-Letters)** *(Youssef Nader · Unspecified)* | — | `2023-11-03` | — | 138 | October 2023 First Letters Prize runner-up ink-detection model noted for sharp letter clarity. |
| **[reader-v5](https://github.com/DomRusso2/reader-v5)** *(Domenico Russo · MIT (code) / CC BY-NC 4.0 (weights))* | — | — | 3.9d / 4.4d / 4.4d / 4.4d | 0 | Reader V5 3D/2D ensemble ink-detection network and CLI combining plain, refocused, and 2D branches. |
| **[Grand Prize 2023 Runner-Up (Schlessinger & Sherafati)](https://github.com/lschlessinger1/vesuvius-grand-prize-submission)** *(Lou Schlessinger & Arefeh Sherafati · Unspecified)* | — | — | 7.0d / 30.0d / 90.0d / 277.6d | 16 | December 2023 Grand Prize runner-up ink-detection pipeline. |
| **[Inkalyzer](https://github.com/younader/Inkalyzer)** *(Youssef Nader · Unspecified)* | — | — | 7.0d / 30.0d / 90.0d / 365.0d | 3 | Explainability package for ink-detection networks supporting prediction inspection and volumetric label generation. |
| **[Grand Prize 2023 Runner-Up (Dal Prá et al.)](https://github.com/erdpx/vesuvius-grand-prize)** *(Elian Rafael Dal Prá, Sean Johnson et al. · Unspecified)* | — | — | — | 35 | December 2023 Grand Prize runner-up ink-detection submission. |
| **[Grand Prize 2023 Runner-Up (SQMah)](https://github.com/SQMah/Vesuvius-Grand-Prize-Submission/)** *(SQ Mah · Unspecified)* | — | — | — | 21 | December 2023 Grand Prize runner-up ink-detection submission repository. |
| **[VesuviusPretraining](https://github.com/younader/VesuviusPretraining)** *(Youssef Nader · Unspecified)* | — | — | — | 14 | Scroll-pretraining and fragment-finetuning recipe leading to the First Letters Prize. |
| **[3d-ink-detection](https://github.com/ryanchesler/3d-ink-detection)** *(Ryan Chesler · Unspecified)* | — | — | — | 8 | Volumetric 3D ink-detection model operating directly on full scroll CT volumes without prior segmentation or flattening. |
| **[Scroll 5 Early Ink Labels](https://github.com/Bodillium/Herculaneum-Scroll-Labels)** *(Nicola Bodill · Unspecified)* | — | — | — | 6 | Early community-contributed ink label masks for Scroll 5. |
| **[VesuviusInkGenerator](https://github.com/StewartSethA/VesuviusInkGenerator)** *(Seth Stewart · Unspecified)* | — | — | — | 4 | Gradient-ascent generator synthesizing ink-volume patch exemplars from trained detectors. |
| **[dinov2-vesuvius](https://github.com/SergeyPnev/dinov2-vesuvius)** *(Sergei Pnev · Unspecified)* | — | — | — | 0 | Self-supervised DINOv2 models pretrained on Scrolls 1–5 with accompanying ink predictions. |
| **[first-letters-survey](https://github.com/Bullo27/first-letters-survey)** *(Bullo27 · MIT)* | — | — | — | 0 | End-to-end pipeline and survey running 9 µm ink maps on freshly grown patches across First-Letters-eligible Vesuvius Challenge scrolls. |
| **[ink-seer](https://github.com/StewartSethA/ink-seer)** *(Seth Stewart · Unspecified)* | — | — | — | 0 | t-SNE feature-vector clustering and visualization toolkit separating ink from non-ink features. |
| **[LSM (Large Scroll Model)](https://github.com/ryanchesler/LSM/blob/main/README.md)** *(Ryan Chesler · Unspecified)* | — | — | — | 0 | Self-supervised 3D UNet foundation model pretrained directly on volumetric scroll CT data. |
| **[reader-v5-fast](https://github.com/Ammar-S-Malik/reader-v5-fast)** *(Ammar S. Malik · Unspecified)* | — | — | — | 0 | Accelerated Reader V5 variant optimizing normalization and tile blending throughput. |
| **[scroll-fourth-second](https://github.com/lukeboi/scroll-fourth-second/blob/master/README.md)** *(Luke Farritor · Unspecified)* | — | — | — | 0 | Finetuning of the fourth-place Kaggle fragment model onto rolled scroll surface volumes. |
| **[sheetstream](https://github.com/ricardokraft11/sheetstream)** *(Ricardo Macêdo · Unspecified)* | — | — | — | 0 | Single-fetch Zarr block streamer reducing Reader V5 network transfers while preserving sampled layers byte-for-byte. |
| **[2.5D Fragment Ink Detection Baseline (Kaggle)](https://www.kaggle.com/code/tanakar/2-5d-segmentaion-baseline-inference)** *(Ryosuke Tanaka · Apache-2.0)* | — | — | — | — | Widely adopted 2.5D segmentation baseline inference notebook for fragment ink detection. |
| **[3D Ink Predictions Zarr Archive](https://dl.ash2txt.org/community-uploads/ryan/)** *(Ryan Chesler · CC BY-NC 4.0)* | — | — | — | — | Full-scroll 3D volumetric ink-detection predictions stored in Zarr format. |
| **[Crackle Labels on Scroll 1](https://dl.ash2txt.org/community-uploads/bruniss/)** *(Sean Johnson · CC BY-NC 4.0)* | — | — | — | — | Public community upload archive including Scroll 1 crackle labels. |
| **[DomRusso2/reader-v5#4 — Exact uint8 Histogram/LUT normalise()](https://github.com/DomRusso2/reader-v5/pull/4)** *(mh0pe · MIT)* | — | — | — | — | Upstream PR accelerating Reader V5 normalise() by 13.8–14.5x with bit-identical uint8 histogram and cv2.LUT execution. |
| **[Scroll 4 Grand Prize Model Predictions](https://dl.ash2txt.org/community-uploads/luke/youssef_uploads/scroll_4/)** *(Youssef Nader · CC BY-NC 4.0)* | — | — | — | — | Published Scroll 4 inference outputs from the 2023 Grand Prize model. |
| **[scroll-first-letters](https://github.com/lukeboi/scroll-first-letters)** *(Luke Farritor · Unspecified)* | — | — | — | — | Winning October 2023 First Letters Prize ink-detection model. |
| **[UV 3D Ink Predictions Visualizer](https://gist.github.com/giorgioangel/6ae26b126f364dda751a10be0b90b36d)** *(Giorgio Angelotti · Unspecified)* | — | — | — | — | Script projecting volumetric 3D ink prediction Zarrs onto unwrapped segment UV coordinates. |
| **[Volumetric 3D Ink Predictions (Scrolls 1–4)](https://dl.ash2txt.org/community-uploads/bruniss/3d%20Ink%20/)** *(Sean Johnson · CC BY-NC 4.0)* | — | — | — | — | Public volumetric 3D ink-detection outputs across Scrolls 1 through 4. |

## Hugging Face Models, Checkpoints & Surface Datasets

Open model weights, Greek letter classifiers, surface-patch benchmarks, crosswalk tables, and traced-sheet atlases hosted on Hugging Face.

| Resource | Last Release | Last Merge | Avg PR Stale (7 / 30 / 90 / 365d) | ★ Stars | Summary |
| --- | :---: | :---: | :---: | ---: | --- |
| **[mh0pe/vesuvius-b2-greek-letter-reader](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader)** *(mh0pe · CC BY-NC 4.0)* | `2027-01-01` | — | — | — | Frozen 4-fold Greek letter recognition model (24 letters + blank, 4.82M params/checkpoint, ONNX/Safetensors). |
| **[mh0pe/vesuvius-b2-greek-letter-reader-finetuned](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader-finetuned)** *(mh0pe · CC BY-NC 4.0)* | `2027-01-01` | — | — | — | B2 finetuned on 2,575 rolled-scroll letters and blank papyrus (blank false positives 62% -> 2%; left-out scroll accuracy 81% -> 89%). |
| **[mh0pe/vesuvius-b2-greek-letter-reader-paired](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader-paired)** *(mh0pe · CC BY-NC 4.0)* | `2027-01-01` | — | — | — | Paired and single-view research adapters on frozen B2 features for damaged Greek letter crops. |
| **[KOLLEMA: Crops with Numbered Sheets](https://huggingface.co/datasets/andreashad/kollema-windings)** *(Andreas Hadjinicolaou · MIT)* | `2026-12-31` | — | — | 0 | Training crops of Herculaneum scrolls in which every papyrus sheet carries its winding number, a further trained winding model v4, and a command that joins the crops of a winding net sheet by sheet. |
| 📜 **[scrollprize/winding_surface_model_v4](https://huggingface.co/scrollprize/winding_surface_model_v4)** *(Vesuvius Challenge · See HF model card)* | `2026-12-31` | — | — | — | Version 4 winding surface model (WSM) checkpoint released by Vesuvius Challenge for spiral-sheet segmentation. |
| **[Dreamskid/herculabels](https://huggingface.co/datasets/Dreamskid/herculabels)** *(Dreamskid · CC BY-NC 4.0)* | `2026-12-31` | — | — | — | Community-curated Herculaneum label dataset (version 2026.12.27.1). |
| **[mh0pe/vesuvius-atlas-30k-crosswalk](https://huggingface.co/datasets/mh0pe/vesuvius-atlas-30k-crosswalk)** *(mh0pe · MIT)* | `2026-12-31` | — | — | — | Crosswalk table linking Qualzz20's ATLAS-30K layouts to 29,359 public prediction canvases across 36 specimens. |
| **[mh0pe/vesuvius-megasheet-geometry](https://huggingface.co/datasets/mh0pe/vesuvius-megasheet-geometry)** *(mh0pe · CC BY-NC 4.0)* | `2026-12-31` | — | — | — | Geometry-only flattened papyrus surface atlas across 23 Herculaneum specimens (38 archives, 3D mappings and support masks). |
| 📜 **[scrollprize/fiber_winding_distance_classifier](https://huggingface.co/scrollprize/fiber_winding_distance_classifier)** *(Vesuvius Challenge · See HF model card)* | `2026-12-28` | — | — | — | Classifier predicting how many scroll windings separate two traced papyrus fibers at a crossing (classes 0, 1, 2, 3, and 4+) for the fiber winding solve. |
| 📜 **[scrollprize/fold_probe](https://huggingface.co/scrollprize/fold_probe)** *(Vesuvius Challenge · See HF model card)* | `2026-12-28` | — | — | — | Fold detector operating on frozen CT scan embeddings to predict fold probability, axial plane normal, and limb plane normals. |
| 📜 **[scrollprize/lasagna-fiber](https://huggingface.co/scrollprize/lasagna-fiber)** *(Vesuvius Challenge · See HF model card)* | `2026-12-28` | — | — | — | Historical S1A single-branch 3D fiber-tracing checkpoints (SD1 and SD2) predicting fiber direction and presence from cubic CT patches. |
| **[RDS777/reader-v5-layer-order](https://huggingface.co/RDS777/reader-v5-layer-order)** *(RDS777 · CC BY-NC 4.0)* | `2026-12-28` | — | — | — | Layer-order variant and artifacts related to Reader V5 surface orientation experiments. |
| **[ROSSAAT/herculaneum-traced-sheets](https://huggingface.co/datasets/ROSSAAT/herculaneum-traced-sheets)** *(ROSSAAT · CC BY-NC 4.0)* | `2026-12-28` | — | — | — | Public dataset of traced papyrus sheets spanning 26 Herculaneum scrolls. |
| **[Qualzz20/ATLAS-30K](https://huggingface.co/datasets/Qualzz20/ATLAS-30K)** *(Qualzz20 · MIT)* | `2026-12-22` | — | — | — | Independently traced papyrus surface-patch reference dataset used for equal-area cut-and-rejoin and turn-number evaluation. |
| 📜 **[scrollprize/winding_surface_model_v3](https://huggingface.co/scrollprize/winding_surface_model_v3)** *(Vesuvius Challenge · See HF model card)* | `2026-12-18` | — | — | — | Version 3 winding surface model (WSM) checkpoint released by Vesuvius Challenge for spiral-sheet segmentation. |
| **[broekzak/herculex_sheets](https://huggingface.co/datasets/broekzak/herculex_sheets)** *(broekzak · CC BY-NC 4.0)* | `2026-12-13` | — | — | — | Public whole-scroll HerculeX m7 sheet traces providing uncut baseline comparisons. |
| **[Qualzz20/ATLAS-15k](https://huggingface.co/datasets/Qualzz20/ATLAS-15k)** *(Qualzz20 · MIT)* | `2026-12-07` | — | — | — | Earlier 15k-patch release of the ATLAS Herculaneum papyrus surface dataset. |
| 📜 **[scrollprize/stos](https://huggingface.co/scrollprize/stos)** *(Vesuvius Challenge · MIT)* | `2026-12-05` | — | — | — | Official 25.57M-parameter EMA teacher 3D ink-detection checkpoint for the vesuvius.ink_detection.stos pipeline. |
| **[ruiconte/argus-v3](https://huggingface.co/ruiconte/argus-v3)** *(ruiconte · CC BY-NC 4.0)* | `2026-11-18` | — | — | — | Public Argus V3 ink-detection model weights published on Hugging Face. |
| 📜 **[scrollprize/dinovol_eval_surfaces](https://huggingface.co/scrollprize/dinovol_eval_surfaces)** *(Vesuvius Challenge · See HF model card)* | `2026-10-22` | — | — | — | Official DinoVol volumetric representation checkpoint for surface evaluation on Herculaneum micro-CT volumes. |
| 📜 **[scrollprize/ink_paris4_3d_4.8um_gambiarra](https://huggingface.co/scrollprize/ink_paris4_3d_4.8um_gambiarra)** *(Vesuvius Challenge · MIT)* | `2026-10-20` | — | — | — | Residual 3D U-Net (~24.5M parameters) for voxel-level ink detection in PHerc. Paris 4, pooling normalized 2.4 µm CT crops to 4.8 µm. |
| 📜 **[scrollprize/fiber_tracer_large](https://huggingface.co/scrollprize/fiber_tracer_large)** *(Vesuvius Challenge · See HF model card)* | `2026-10-16` | — | — | — | Official large volumetric fiber-tracing checkpoint hosted by Vesuvius Challenge on Hugging Face. |
| 📜 **[scrollprize/sheet_tracer_7pt_gap60](https://huggingface.co/scrollprize/sheet_tracer_7pt_gap60)** *(Vesuvius Challenge · See HF model card)* | `2026-10-12` | — | — | — | Official 7-point papyrus sheet-tracer checkpoint (gap60) hosted by Vesuvius Challenge on Hugging Face. |
| **[domenicor046/reader-v2-labels](https://huggingface.co/datasets/domenicor046/reader-v2-labels)** *(Domenico Russo · CC BY-NC 4.0)* | `2026-09-27` | — | — | — | Training and evaluation ink labels published alongside the Reader family of ink-detection models. |
| 📜 **[scrollprize/hecate](https://huggingface.co/scrollprize/hecate)** *(Vesuvius Challenge · CC BY-NC 4.0)* | `2026-09-15` | — | — | — | Official Vesuvius Challenge model card hosted on Hugging Face. |
| 📜 **[scrollprize/profilometer](https://huggingface.co/datasets/scrollprize/profilometer)** *(Vesuvius Challenge · CC BY-NC 4.0)* | `2026-09-03` | — | — | — | Official Vesuvius Challenge profilometer dataset hosted on Hugging Face for surface geometry and physical papyrus modeling. |
| 📜 **[scrollprize/ink_9um](https://huggingface.co/scrollprize/ink_9um)** *(Vesuvius Challenge · CC BY-NC 4.0)* | `2026-08-14` | — | — | — | Official compact 9 um ink-detection model pair released by Vesuvius Challenge. |
| 📜 **[scrollprize/winding_model_9um](https://huggingface.co/scrollprize/winding_model_9um)** *(Vesuvius Challenge · See HF model card)* | `2026-08-14` | — | — | — | Official 9 µm winding-field prediction checkpoint hosted by Vesuvius Challenge on Hugging Face. |
| 📜 **[scrollprize/ink_3d_dino_guided](https://huggingface.co/scrollprize/ink_3d_dino_guided)** *(Vesuvius Challenge · MIT)* | `2026-08-05` | — | — | — | DINO-guided, self-distilled volumetric 3D ink segmentation model trained directly in 3D micro-CT of PHerc. Paris 4. |
| 📜 **[scrollprize/lasagna](https://huggingface.co/scrollprize/lasagna)** *(Vesuvius Challenge · MIT)* | `2026-07-19` | — | — | — | Official Lasagna volumetric model checkpoint released by Vesuvius Challenge on Hugging Face. |
| 📜 **[scrollprize/ink-coverage-32um](https://huggingface.co/scrollprize/ink-coverage-32um)** *(Vesuvius Challenge · See HF model card)* | `2026-07-13` | — | — | — | Official 32 µm ink-coverage prediction checkpoint hosted by Vesuvius Challenge on Hugging Face. |
| 📜 **[scrollprize/ink_canonical_2um](https://huggingface.co/scrollprize/ink_canonical_2um)** *(Vesuvius Challenge · MIT)* | `2026-07-07` | — | — | — | Canonical production 3D ResNet-152 ink-detection checkpoint at 2 µm resolution from the Vesuvius Challenge model registry. |
| 📜 **[scrollprize/surface_m7_nnunet](https://huggingface.co/scrollprize/surface_m7_nnunet)** *(Vesuvius Challenge · Apache-2.0)* | `2026-07-01` | — | — | — | nnU-Net v2 surface segmentation model (component m7) from the 1st-place Vesuvius surface detection solution. |
| 📜 **[scrollprize/PHerc.1667-iteration-5](https://huggingface.co/scrollprize/PHerc.1667-iteration-5)** *(Vesuvius Challenge · MIT)* | `2026-06-30` | — | — | — | Final 5/5 ablation ink-detection checkpoint trained on PHerc. 1667 segment l_2 with 33,061 labeled tiles. |
| 📜 **[scrollprize/dinovol_v2_ps8_with_paris4_352500](https://huggingface.co/scrollprize/dinovol_v2_ps8_with_paris4_352500)** *(Vesuvius Challenge · MIT)* | `2026-06-04` | — | — | — | DinoVol v2 3D self-supervised DINO-style backbone (patch size 8, step 352500) pretrained on Herculaneum micro-CT scans including PHerc. Paris 4. |
| 📜 **[scrollprize/ink_detection_pipeline](https://huggingface.co/scrollprize/ink_detection_pipeline)** *(Vesuvius Challenge · See HF model card)* | `2024-12-30` | — | — | — | Official Hugging Face repository packaging the Grand Prize winning ink-detection inference pipeline with the vesuvius library. |
| 📜 **[scrollprize/resnet50_3um_01122024](https://huggingface.co/scrollprize/resnet50_3um_01122024)** *(Vesuvius Challenge · See HF model card)* | `2024-12-17` | — | — | — | 3D ResNet-50 weights pretrained on PHerc. Paris 4 fragments and fragment hidden layers at ~3 µm resolution. |
| 📜 **[scrollprize/resnet50_7.9um_scroll1_frags](https://huggingface.co/scrollprize/resnet50_7.9um_scroll1_frags)** *(Vesuvius Challenge · See HF model card)* | `2024-12-17` | — | — | — | 3D ResNet-50 weights pretrained on Scroll 1 and fragments at 7.9 µm resolution for ink-detection transfer learning. |
| 📜 **[scrollprize/timesformer_GP_scroll1](https://huggingface.co/scrollprize/timesformer_GP_scroll1)** *(Vesuvius Challenge · See HF model card)* | `2024-12-17` | — | — | — | Official Hugging Face weights for the 2023 Vesuvius Challenge Grand Prize winning TimeSformer ink-detection model. |

## Letter Recognition, Papyrology, Evidence Fusion & Controls

Review workflows, log-odds fusion, control-gated hypothesis testing, validation harnesses, and topological-repair companion datasets.

| Resource | Last Release | Last Merge | Avg PR Stale (7 / 30 / 90 / 365d) | ★ Stars | Summary |
| --- | :---: | :---: | :---: | ---: | --- |
| **[vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill)** *(mh0pe · MIT)* | `2027-01-01` | `2026-12-31` | 0.0d / 0.0d / 0.0d / 0.0d | 0 | Agent skill for reviewing Herculaneum ink maps, log-odds evidence fusion, layered 3D export, and Greek hypotheses against controls. |
| **[vesuvius-sheet-tools](https://github.com/IyanDopico/vesuvius-sheet-tools)** *(Iyan Dopico · Unspecified)* | `2026-07-31` | `2026-07-28` | — / — / — / 0.5d | 2 | Intensity-based sheet splitter and matched spatial-control cross-check companion to pherc1218-topological-repair. |
| **[Ink Detection Validation Harness](https://github.com/khj1222/vesuvius-challenge)** *(khj1222 · Unspecified)* | — | — | — | 1 | Whole-region holdout validation mask generator, DRD/pseudo-F-measure scoring, checkpoint sweeps, and k-fold harness. |
| **[pherc1218-topological-repair (Kaggle Dataset)](https://www.kaggle.com/datasets/jhjeong0815/pherc1218-topological-repair)** *(Jinho Jeong · Unspecified)* | — | — | — | — | Three-tier dataset documenting 54,377 repaired sheet-fusion sites in published PHerc1218 instance labels. |

## Formal Verification, Numerical Reproducibility & Audit Suites

Lean 4 equivalence proofs, cross-device reproducibility audits, phantom contamination checks, compiler precision fixes, and validation suites.

| Resource | Last Release | Last Merge | Avg PR Stale (7 / 30 / 90 / 365d) | ★ Stars | Summary |
| --- | :---: | :---: | :---: | ---: | --- |
| **[Formal Equivalence Proof Receipts (Lean 4.37.1, 7/7 Suites)](https://github.com/mh0pe/vesuvius-worklog/blob/main/data/equivalence_proofs_summary.json)** *(mh0pe · MIT)* | `2027-01-01` | `2027-01-01` | 0.0d / 0.0d / 0.0d / 0.0d | 0 | Machine-readable proof summary covering TurboLean, PastaLean, ClangIR, and zword formal equivalence suites. |
| **[vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog)** *(mh0pe · MIT)* | `2027-01-01` | `2027-01-01` | 0.0d / 0.0d / 0.0d / 0.0d | 0 | Rolling 3-month public changelog, owned asset catalog, 18 research preprints, formal proof receipts, and benchmark CSVs. |
| **[vesuvius-repro](https://github.com/TAUIL-Abd-Elilah/vesuvius-repro)** *(TAUIL Abd Elilah · Unspecified)* | `2026-08-19` | — | 7.0d / 30.0d / 90.0d / 142.8d | 0 | Regional reproducibility spot-checks across 41 m7 artifacts on 36 scrolls verifying TTA provenance and Dice agreement. |
| **[vesuvius-surface-geometry-diagnostic](https://github.com/Jinhojeong/vesuvius-surface-geometry-diagnostic)** *(Jinho Jeong · Unspecified)* | `2026-07-25` | `2026-08-19` | — / — / — / 1.3d | 0 | Geometry-stratified failure diagnostic in compressed regions with a 200-patch pool and topometrics oracle analysis. |
| **[awesome-project-vesuvius](https://github.com/mh0pe/awesome-project-vesuvius)** *(mh0pe · MIT)* | — | — | — | 0 | Machine-validated JSON catalog and curated Awesome list covering the open-source Vesuvius Challenge ecosystem. |
| **[spiralcheck](https://github.com/Nicodol/spiralcheck)** *(Nicolas Dolegieviez · Unspecified)* | — | — | — | 0 | CPU-only held-out spiral-fit evaluator quantifying spatial leakage, winding-order checks, and synthetic planted-defect demos. |
| **[vesuvius-phantom-audit](https://github.com/Schurkai/vesuvius-phantom-audit)** *(Schurkai · Unspecified)* | — | — | — | 0 | Chunk-listing phantom contamination audit across 36 published m7 surface predictions with voxel-exact cleanup tool. |
| **[Herculaneum Scroll Tools](https://github.com/axiosdevs/herculaneum-scroll-tools)** *(axiosdevs · Unspecified)* | — | — | — | — | CT-consistency QA (audit_ct_support) measuring phantom fractions across 36 samples, plus registration and dual-energy rendering. |
| **[pytorch/xla#9779 — Propagate mat_mul_precision() to Transposed/Backward Convs](https://github.com/pytorch/xla/pull/9779)** *(mh0pe · BSD-3-Clause)* | — | — | — | — | Upstream compiler fix stopping silent precision loss in Cloud TPU transposed and backward convolutions. |

## Research Papers, Preprints & Technical Reports

Foundational papers, dissertation, technical reports, historical notes, and all 18 publication-cleared research preprints (Markdown, PDF, and LaTeX).

| Resource | Last Release | Last Merge | Avg PR Stale (7 / 30 / 90 / 365d) | ★ Stars | Summary |
| --- | :---: | :---: | :---: | ---: | --- |
| 📜 **[EduceLab-Scrolls: Verifiable Recovery of Text from Herculaneum Papyri Using X-ray CT](https://arxiv.org/abs/2304.02084)** *(Stephen Parsons, C. Seth Parker, Christy Chapman, Mami Hayashida & W. Brent Seales · arXiv)* | — | — | — | — | Foundational 2023 EduceLab paper introducing the Herculaneum scroll dataset and verifiable text-recovery methodology. |
| **[Creating Segments from Intersecting Horizontal and Vertical Fibers](https://gist.github.com/jrudolph/3e0ebbd6e731f794733c236a86ff39fb)** *(Johannes Rudolph · Unspecified)* | — | — | — | — | Technical note on reconstructing papyrus sheets from orthogonal fiber intersections. |
| **[CT Scanning Campfire Scrolls](https://dl.ash2txt.org/community-uploads/waynewaynehello/)** *(Ahron Wayne · CC BY-NC 4.0)* | — | — | — | — | DIY replicated carbonized papyrus phantom scans acquired with a personal CT scanner. |
| **[First Ink on Scroll 1](https://caseyhandmer.wordpress.com/2023/08/05/reading-ancient-scrolls/)** *(Casey Handmer · All rights reserved)* | — | — | — | — | Historical 2023 blog report documenting early visual crackle and ink-detection discoveries on Scroll 1. |
| **[Hard-Hearted Scrolls (PhD Dissertation)](https://uknowledge.uky.edu/cs_etds/138/)** *(Stephen Parsons · All rights reserved (ETD))* | — | — | — | — | University of Kentucky PhD dissertation establishing volumetric CT ink detection and virtual unwrapping foundations. |
| **[Ink Detection Model Resolution Analysis](https://github.com/MIC-DKFZ/OverthINKingSegmenter/blob/master/vesuvius_followup_writeup.pdf)** *(Yannick Kirchhoff, Maximilian Rokuss & Benjamin Hamm · Unspecified)* | — | — | — | — | Follow-up study examining spatial resolution effects in fragment ink-detection networks. |
| **[Introduction to Ink Detection (Medium)](https://medium.com/@jaredlandau/vesuvius-challenge-ink-detection-part-1-introduction-1cb125a56b21)** *(Jared Landau · All rights reserved)* | — | — | — | — | Accessible introductory guide to neural ink detection in Herculaneum papyrus surface volumes. |
| **[Kaggle Challenge Top Ink Detection Model Analysis](https://github.com/ainatersol/Vesuvius-InkDetection/blob/main/additional_findings.md)** *(Ryan Chesler · Unspecified)* | — | — | — | — | Ablation and error analysis following up on the top Kaggle fragment ink-detection solutions. |
| **[Physical Equalization of Scrolls' Brightness (Scroll_Equalizer)](https://github.com/giorgioangel/vesuvius_autoseg_preprocess/blob/main/equalize/Scroll_Equalizer.pdf)** *(Giorgio Angelotti · Unspecified)* | — | — | — | — | Technical note on physics-informed brightness equalization for Herculaneum CT scroll volumes. |
| **[Preprint 00 — Reassessment of 1,109 methods set aside in a program for virtual unrolling and ink detection](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/00-reassessment-of-methods-set-aside.md)** *(mh0pe · MIT)* | — | — | — | — | Audits 1,109 historical dismissals (946 cleared reported; only 97/540 tested failures carry strong negative evidence). ([MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/00-reassessment-of-methods-set-aside.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/00-reassessment-of-methods-set-aside.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/00-reassessment-of-methods-set-aside.tex)) |
| **[Preprint 01 — Sheet-switch frequency and surface size after cutting and rejoining traces of carbonized papyrus](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/01-sheet-switch-frequency-and-surface-size-cut-and-rejoin.md)** *(mh0pe · MIT)* | — | — | — | — | Four-arm equal-area cut-and-rejoin evaluation across PHerc. 1299, 1451, 1545, and 332. ([MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/01-sheet-switch-frequency-and-surface-size-cut-and-rejoin.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/01-sheet-switch-frequency-and-surface-size-cut-and-rejoin.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/01-sheet-switch-frequency-and-surface-size-cut-and-rejoin.tex)) |
| **[Preprint 02 — Negative controls for cross-resolution confirmation of ink in Herculaneum papyrus scans](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/02-negative-controls-cross-resolution-ink.md)** *(mh0pe · MIT)* | — | — | — | — | Quantifies false confirmation when re-checking coarse ink candidates on sharper scans against blank-back controls. ([MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/02-negative-controls-cross-resolution-ink.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/02-negative-controls-cross-resolution-ink.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/02-negative-controls-cross-resolution-ink.tex)) |
| **[Preprint 04 — Transfer of simulated-stroke and photograph-supervised ink detectors to opened Herculaneum papyri](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/04-simulated-stroke-and-photo-supervision-transfer.md)** *(mh0pe · MIT)* | — | — | — | — | 24 matched fits comparing simulated-stroke vs. photograph-supervised ink detectors on opened papyri. ([MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/04-simulated-stroke-and-photo-supervision-transfer.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/04-simulated-stroke-and-photo-supervision-transfer.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/04-simulated-stroke-and-photo-supervision-transfer.tex)) |
| **[Preprint 05 — Correlated turn-number errors in repeated tracing of carbonized papyrus](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/05-correlated-turn-number-errors-in-repeated-tracing.md)** *(mh0pe · MIT)* | — | — | — | — | Measures repeated identical wrong turn assignments on 3,522 hand-labelled PHerc. 332 points. ([MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/05-correlated-turn-number-errors-in-repeated-tracing.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/05-correlated-turn-number-errors-in-repeated-tracing.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/05-correlated-turn-number-errors-in-repeated-tracing.tex)) |
| **[Preprint 06 — Identifying the written face of Herculaneum papyrus from fibre orientation and air gaps in computed tomography](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/06-identifying-written-face-from-ct-fibres-and-gaps.md)** *(mh0pe · MIT)* | — | — | — | — | Label-free recto/verso orientation from raw CT fiber direction and air gaps across 200 pieces. ([MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/06-identifying-written-face-from-ct-fibres-and-gaps.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/06-identifying-written-face-from-ct-fibres-and-gaps.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/06-identifying-written-face-from-ct-fibres-and-gaps.tex)) |
| **[Preprint 07 — Executable research protocols and fault detection in scientific software written by artificial intelligence agents](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/07-executable-research-protocols-and-fault-detection.md)** *(mh0pe · MIT)* | — | — | — | — | Measures protocol computability (171/415 rules) and complementary fault detection across 36 matched code changes. ([MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/07-executable-research-protocols-and-fault-detection.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/07-executable-research-protocols-and-fault-detection.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/07-executable-research-protocols-and-fault-detection.tex)) |
| **[Preprint 08 — Repeatability of candidate letter identifications after retracing Herculaneum papyrus in the same scan](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/08-repeatability-of-letter-identifications-after-retracing.md)** *(mh0pe · MIT)* | — | — | — | — | Tests letter repeatability after same-scan retracing across 22 scrolls vs. controlled reference recuts. ([MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/08-repeatability-of-letter-identifications-after-retracing.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/08-repeatability-of-letter-identifications-after-retracing.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/08-repeatability-of-letter-identifications-after-retracing.tex)) |
| **[Preprint 09 — A mirror-asymmetry test for writing on ink maps of Herculaneum papyri](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/09-mirror-asymmetry-test-for-writing-on-ink-maps.md)** *(mh0pe · MIT)* | — | — | — | — | Evaluates asymmetric Greek capital preference across 115 sharp maps from 5 Herculaneum scrolls. ([MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/09-mirror-asymmetry-test-for-writing-on-ink-maps.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/09-mirror-asymmetry-test-for-writing-on-ink-maps.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/09-mirror-asymmetry-test-for-writing-on-ink-maps.tex)) |
| **[Preprint 11 — Physical signs and blank-face controls for distinguishing ink from fibre in Herculaneum papyri](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/11-physical-signs-and-blank-face-controls-ink-vs-fibre.md)** *(mh0pe · MIT)* | — | — | — | — | Evaluates surface roughness, sub-layer brightness, and back-face calibration against blank controls. ([MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/11-physical-signs-and-blank-face-controls-ink-vs-fibre.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/11-physical-signs-and-blank-face-controls-ink-vs-fibre.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/11-physical-signs-and-blank-face-controls-ink-vs-fibre.tex)) |
| **[Preprint 13 — Numerical reproducibility of papyrus ink maps across arithmetic formats, tile grids and accelerators](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/13-numerical-reproducibility-of-papyrus-ink-maps.md)** *(mh0pe · MIT)* | — | — | — | — | Quantifies tile-grid flips vs. FP16/FP32-sum drift and demonstrates exact T4-to-TPU v5e-1 SHA-256 parity. ([MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/13-numerical-reproducibility-of-papyrus-ink-maps.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/13-numerical-reproducibility-of-papyrus-ink-maps.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/13-numerical-reproducibility-of-papyrus-ink-maps.tex)) |
| **[Preprint 14 — Non-uniqueness and near-optimality in exact turn assignments for papyrus surface patches](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/14-non-uniqueness-in-exact-turn-assignments.md)** *(mh0pe · MIT)* | — | — | — | — | Quantifies exact objective-value ties in HerculeX turn-assignment graphs with min-cost flow certificates. ([MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/14-non-uniqueness-in-exact-turn-assignments.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/14-non-uniqueness-in-exact-turn-assignments.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/14-non-uniqueness-in-exact-turn-assignments.tex)) |
| **[Preprint 16 — Repeatability of blinded vision-model judgments of papyrus sheet continuity in computed tomography](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/16-repeatability-of-blinded-vision-model-sheet-continuity.md)** *(mh0pe · MIT)* | — | — | — | — | Benchmarks planted-switch recall vs. real-trace repeatability for blinded readers and open VLMs. ([MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/16-repeatability-of-blinded-vision-model-sheet-continuity.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/16-repeatability-of-blinded-vision-model-sheet-continuity.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/16-repeatability-of-blinded-vision-model-sheet-continuity.tex)) |
| **[Preprint 18 — When the published Vesuvius surface-scoring formula rewards merged sheets in synthetic masks](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/18-when-vesuvius-surface-score-rewards-merged-sheets.md)** *(mh0pe · MIT)* | — | — | — | — | Maps 132 synthetic recall/noise/merge cells showing regimes where composite surface scoring rewards merges. ([MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/18-when-vesuvius-surface-score-rewards-merged-sheets.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/18-when-vesuvius-surface-score-rewards-merged-sheets.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/18-when-vesuvius-surface-score-rewards-merged-sheets.tex)) |
| **[Preprint 19 — Estimating one-sided papyrus surface area in 34 Herculaneum scans and evaluating denominators for mapping coverage](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/19-papyrus-surface-area-census-34-scans.md)** *(mh0pe · MIT)* | — | — | — | — | Estimates ~311,500 cm2 one-sided papyrus surface area across 34 Herculaneum CT scans. ([MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/19-papyrus-surface-area-census-34-scans.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/19-papyrus-surface-area-census-34-scans.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/19-papyrus-surface-area-census-34-scans.tex)) |
| **[Preprint 20 — Silent loss of precision in transposed convolutions on a tensor processing unit during papyrus surface segmentation](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/20-tpu-transposed-convolution-precision-loss.md)** *(mh0pe · MIT)* | — | — | — | — | Documents torch_xla dropping mat_mul_precision() on transposed and backward convolutions and validates the fix. ([MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/20-tpu-transposed-convolution-precision-loss.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/20-tpu-transposed-convolution-precision-loss.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/20-tpu-transposed-convolution-precision-loss.tex)) |
| **[Preprint 21 — Local sub-voxel surface transfer and downstream contrast evaluation across reconstructed Herculaneum micro-CT volumes](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/21-local-sheet-registration-across-rebuilt-ct-scans.md)** *(mh0pe · MIT)* | — | — | — | — | 1,047 matched sites across 18 paired vctomo-pag1000 scrolls achieving 0.192 vox pooled LOO p90 registration error. ([MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/21-local-sheet-registration-across-rebuilt-ct-scans.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/21-local-sheet-registration-across-rebuilt-ct-scans.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/21-local-sheet-registration-across-rebuilt-ct-scans.tex)) |
| **[Preprint 22 — Machine-checked formal equivalence and bit-exact algorithmic acceleration in virtual unrolling pipelines](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/22-formal-equivalence-and-exact-acceleration-in-virtual-unrolling.md)** *(mh0pe · MIT)* | — | — | — | — | Summarizes 379 Lean 4.37.1 theorems, 7/7 equivalence suites, and verified upstream kernel speedups. ([MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/22-formal-equivalence-and-exact-acceleration-in-virtual-unrolling.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/22-formal-equivalence-and-exact-acceleration-in-virtual-unrolling.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/22-formal-equivalence-and-exact-acceleration-in-virtual-unrolling.tex)) |
| **[ThaumatoAnakalyptor Technical Report and Roadmap](https://github.com/schillij95/ThaumatoAnakalyptor/blob/main/documentation/ThaumatoAnakalyptor___Technical_Report_and_Roadmap.pdf)** *(Julian Schilliger · Unspecified)* | — | — | — | — | Technical report detailing the ThaumatoAnakalyptor automatic segmentation pipeline and roadmap. |

## Competitions, Milestones & Community

Kaggle competitions, top-10 solution write-ups, official prize tracks, open-problems roadmaps, talks, and the community Discord.

| Resource | Last Release | Last Merge | Avg PR Stale (7 / 30 / 90 / 365d) | ★ Stars | Summary |
| --- | :---: | :---: | :---: | ---: | --- |
| 📜 **[2023 Grand Prize Technical Presentation (YouTube)](https://www.youtube.com/watch?v=F5ak1pRaqVo&ab_channel=VesuviusChallenge)** *(Youssef Nader & Julian Schilliger · YouTube)* | — | — | — | — | Official presentation walking through the 2023 Grand Prize segmentation and ink-detection pipeline. |
| 📜 **[Kaggle: Vesuvius Challenge — Ink Detection](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/overview)** *(Vesuvius Challenge / Kaggle · Competition Rules)* | — | — | — | — | 2023 fragment-based ink detection machine learning competition that launched community ink modeling. |
| 📜 **[Kaggle: Vesuvius Challenge — Surface Detection](https://www.kaggle.com/competitions/vesuvius-challenge-surface-detection)** *(Vesuvius Challenge / Kaggle · Competition Rules)* | — | — | — | — | Kaggle competition targeting 3D papyrus sheet surface detection inside rolled Herculaneum CT volumes. |
| 📜 **[Vesuvius Challenge Discord Community](https://discord.com/invite/uTfNwwecCQ)** *(Vesuvius Challenge · Community)* | — | — | — | — | Primary real-time community hub for segmentation, ink detection, data access, and prize updates. |
| 📜 **[Vesuvius Challenge — 2026 Open Problems](https://scrollprize.org/2026_open_problems)** *(Vesuvius Challenge · Public)* | — | — | — | — | Official overview of open technical problems across virtual unrolling, turn assignment, and ink recovery. |
| 📜 **[Vesuvius Challenge — 2027 First Letters Prize](https://scrollprize.org/2027_first_letters)** *(Vesuvius Challenge · Competition Rules)* | — | — | — | — | Official prize track targeting verifiable first-letter recovery in newly scanned scrolls. |
| 📜 **[Vesuvius Challenge — Master Plan](https://scrollprize.org/master_plan)** *(Vesuvius Challenge · Public)* | — | — | — | — | Official strategic roadmap for scaling virtual unwrapping and reading the Herculaneum library. |
| **[Kaggle Ink Detection — 10th Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417363)** *(Feng Qilong · Public write-up)* | — | — | — | — | Tenth-place write-up from the 2023 Kaggle fragment ink detection competition. |
| **[Kaggle Ink Detection — 1st Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417496)** *(Ryan Chesler · Public write-up)* | — | — | — | — | First-place winning write-up from the 2023 Kaggle fragment ink detection competition. |
| **[Kaggle Ink Detection — 2nd Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417255)** *(RTX2309 · Public write-up)* | — | — | — | — | Second-place write-up from the 2023 Kaggle fragment ink detection competition. |
| **[Kaggle Ink Detection — 3rd Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417536)** *(wuyu · Public write-up)* | — | — | — | — | Third-place write-up from the 2023 Kaggle fragment ink detection competition. |
| **[Kaggle Ink Detection — 4th Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417779)** *(POSCO DX (Heeyoung Ahn) · Public write-up)* | — | — | — | — | Fourth-place write-up from the 2023 Kaggle fragment ink detection competition. |
| **[Kaggle Ink Detection — 5th Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417642)** *(Aksell · Public write-up)* | — | — | — | — | Fifth-place write-up from the 2023 Kaggle fragment ink detection competition. |
| **[Kaggle Ink Detection — 6th Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417274)** *(chumajin · Public write-up)* | — | — | — | — | Sixth-place write-up from the 2023 Kaggle fragment ink detection competition. |
| **[Kaggle Ink Detection — 7th Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417430)** *(OverthINKingSegmenter · Public write-up)* | — | — | — | — | Seventh-place write-up from the 2023 Kaggle fragment ink detection competition. |
| **[Kaggle Ink Detection — 8th Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417383)** *(Luck is all you need · Public write-up)* | — | — | — | — | Eighth-place write-up from the 2023 Kaggle fragment ink detection competition. |
| **[Kaggle Ink Detection — 9th Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417361)** *(still 1 fold, 2 net · Public write-up)* | — | — | — | — | Ninth-place write-up from the 2023 Kaggle fragment ink detection competition. |

## Automated Official Curation

[`scripts/sync_ecosystem.py`](scripts/sync_ecosystem.py) runs daily at `06:17 UTC` (and on `workflow_dispatch`) via [`.github/workflows/sync-ecosystem.yml`](.github/workflows/sync-ecosystem.yml) to refresh repository metrics and discover new official releases from four upstream sources:

1. **`ScrollPrize` GitHub org** — official repositories, releases, merges, PR staleness, and stars.
2. **`educelab` GitHub org** — foundational EduceLab virtual unwrapping and ink-detection tooling.
3. **Hugging Face `scrollprize`** — official model cards and open surface datasets.
4. **`ScrollPrize/villa:scrollprize.org/docs/20_community_projects.md`** — newly awarded community directory entries.

Denylists, category pins, and explicit overrides live in [`catalog/curation_config.json`](catalog/curation_config.json). Filtering out scratch checkpoints, adding arXiv preprints, indexing Discord discoveries, and verifying non-official community entries remain human-curated via pull requests.

## Catalog CLI & Validation

[`scripts/validate_catalog.py`](scripts/validate_catalog.py) is a zero-dependency Python 3.12+ validator and query CLI. It checks the exact 17-key schema, canonical sort order, official 📜 lookalike guardrails, slug and URL uniqueness, dotted `http(s)` URL syntax, `README.md` header and crosslink bar rules, tagged and closed Markdown code fences, GitHub-compatible `#anchor` and relative links, exact table-row ordering and badge consistency, and deterministic rendering against [`scripts/build_readme.py`](scripts/build_readme.py).

```bash
# Run full validation suite (schema, sort order, links, badges, render)
python3 scripts/validate_catalog.py --check

# Check or regenerate README.md deterministically
python3 scripts/build_readme.py --check
python3 scripts/build_readme.py --write

# Refresh official sources and repo metrics
python3 scripts/sync_ecosystem.py --write

# Print deterministic catalog statistics
python3 scripts/validate_catalog.py --stats

# Query by category, resource kind, or official badge (outputs JSON)
python3 scripts/validate_catalog.py --category huggingface-models-datasets
python3 scripts/validate_catalog.py --kind proof
python3 scripts/validate_catalog.py --official-only
python3 scripts/validate_catalog.py --category ink-detection-inference --kind tool
```

Exact verbatim output of `python3 scripts/validate_catalog.py --stats` (verified automatically by CI):

```text
Total resources: 249
Official resources (📜): 59
Categories: 12/12
By category:
  official-portals-open-data: 11
  data-access-streaming-audits: 17
  interactive-viewers-visualization: 21
  segmentation-surface-tracing: 46
  mesh-repair-cutting-flattening: 15
  cross-scan-registration: 7
  ink-detection-inference: 35
  huggingface-models-datasets: 39
  papyrology-fusion-controls: 4
  formal-verification-reproducibility: 9
  papers-preprints-reports: 28
  competitions-milestones-community: 17
By kind:
  portal: 6
  tool: 87
  viewer: 19
  model: 49
  dataset: 19
  benchmark: 7
  proof: 3
  paper: 20
  report: 9
  competition: 13
  community: 2
  material: 15
```

## Docker

Run the self-contained Python 3.12 test and validation container via [`Dockerfile`](Dockerfile):

```bash
docker build -t awesome-project-vesuvius:ci .
docker run --rm awesome-project-vesuvius:ci
```

## Contributing

Contributions are welcome! Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) before opening a pull request. Every resource belongs in [`catalog/resources.json`](catalog/resources.json) in canonical sort order, after which `python3 scripts/build_readme.py --write` regenerates `README.md`. All PRs must pass `validate_catalog.py --check`, `build_readme.py --check`, `pytest` (`>= 95%` coverage), Commitizen checks, and Docker verification.

## License & Attribution

This catalog, validator CLI, builder, tests, and documentation are released under the **MIT License** ([`LICENSE`](LICENSE)). Individual linked repositories, datasets, and model weights carry their respective upstream licenses.

Scroll-derived datasets and references follow [Vesuvius Challenge Open Data](https://scrollprize.org/data) (**CC BY-NC 4.0**). Mandatory foundational citation:

> Stephen Parsons, C. Seth Parker, Christy Chapman, Mami Hayashida, and W. Brent Seales. 2023. *EduceLab-Scrolls: Verifiable Recovery of Text from Herculaneum Papyri Using X-ray CT.* arXiv:2304.02084. https://arxiv.org/abs/2304.02084
