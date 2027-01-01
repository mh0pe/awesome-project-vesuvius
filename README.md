# Awesome Project Vesuvius [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

*Part of my **Vesuvius Challenge** open-source portfolio: [vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) · [fast-ink-maps](https://github.com/mh0pe/fast-ink-maps) · [vesuvius-accelerators](https://github.com/mh0pe/vesuvius-accelerators) · [vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill) · [marks-between-scans](https://github.com/mh0pe/marks-between-scans) · [cut-and-rejoin](https://github.com/mh0pe/cut-and-rejoin) · [faster-herculex](https://github.com/mh0pe/faster-herculex) · [**awesome-project-vesuvius**](https://github.com/mh0pe/awesome-project-vesuvius) · [Research Preprints](https://github.com/mh0pe/vesuvius-worklog/tree/main/papers)*

[![CI](https://github.com/mh0pe/awesome-project-vesuvius/actions/workflows/ci.yml/badge.svg)](https://github.com/mh0pe/awesome-project-vesuvius/actions/workflows/ci.yml)
[![Coverage](assets/coverage.svg)](https://github.com/mh0pe/awesome-project-vesuvius/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776AB.svg)](https://www.python.org/)
[![Commitizen: 2027.1.a](https://img.shields.io/badge/Commitizen-2027.1.a-purple.svg)](pyproject.toml)

A curated, machine-validated catalog of open-source software, viewers, models, Hugging Face datasets, formal verification proofs, research preprints, and competition write-ups for the [Vesuvius Challenge](https://scrollprize.org/) — reading the carbonized Herculaneum papyri from X-ray micro-CT.

This repository **complements** the official [`scrollprize.org/community_projects`](https://scrollprize.org/community_projects) directory (`ScrollPrize/villa`'s Awesome Scroll Tools page) by additionally indexing **Hugging Face models, weights, and surface datasets**, **arXiv papers and 18 research preprints** (`MD · PDF · TeX`), **cross-scan registration pipelines**, **formal verification & Lean 4 proof suites**, **late-2026 / January 2027 accelerators and repair tools**, and a structured, schema-checked JSON registry ([`catalog/resources.json`](catalog/resources.json)) verified on every commit by [`scripts/validate_catalog.py`](scripts/validate_catalog.py).

> **Hygiene & Scope:** Every entry links strictly to a verified public resource. No private paths, credentials, raw CT arrays, third-party model weights, sealed-scroll coordinates, or unpublished papyrus readings are included. Two malformed upstream GitHub links from the community catalog snapshot (`lcparker/synthetic-pages` and `lcparker/Mask3D`) are corrected here; broken empty rows and third-party OneDrive links are omitted.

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

The catalog currently tracks **205 verified public resources** across **12 categories**. Every URL in [`catalog/resources.json`](catalog/resources.json) is linked below and checked automatically in CI.

## Contents

- [Ecosystem Map](#ecosystem-map)
- [Catalog Overview](#catalog-overview)
  - [Official Portals, Open Data & Specifications](#official-portals-open-data--specifications) (8)
  - [Data Access, Streaming, Compression & Open-Data Audits](#data-access-streaming-compression--open-data-audits) (14)
  - [Interactive Viewers, Cartography GUIs & 3D Visualization](#interactive-viewers-cartography-guis--3d-visualization) (17)
  - [3D Segmentation, Surface Tracing & Winding Estimation](#3d-segmentation-surface-tracing--winding-estimation) (41)
  - [Mesh Repair, Layer-Switch Cutting, Joining & Flattening](#mesh-repair-layer-switch-cutting-joining--flattening) (14)
  - [Cross-Scan Registration & Volume Alignment](#cross-scan-registration--volume-alignment) (5)
  - [Ink Detection Models & Accelerated Inference](#ink-detection-models--accelerated-inference) (33)
  - [Hugging Face Models, Checkpoints & Surface Datasets](#hugging-face-models-checkpoints--surface-datasets) (15)
  - [Letter Recognition, Papyrology, Evidence Fusion & Controls](#letter-recognition-papyrology-evidence-fusion--controls) (4)
  - [Formal Verification, Numerical Reproducibility & Audit Suites](#formal-verification-numerical-reproducibility--audit-suites) (9)
  - [Research Papers, Preprints & Technical Reports](#research-papers-preprints--technical-reports) (28)
  - [Competitions, Milestones & Community](#competitions-milestones--community) (17)
- [Catalog CLI & Validation](#catalog-cli--validation)
- [Docker](#docker)
- [Contributing](#contributing)
- [License & Attribution](#license--attribution)

## Official Portals, Open Data & Specifications

Primary Vesuvius Challenge portals, open-data archives, the core `villa` monorepo, and official volumetric annotation cubes.

- [Vesuvius Challenge Official Portal](https://scrollprize.org/) — Official portal for prizes, news, documentation, tutorials, and open-science updates for reading the Herculaneum papyri. *(Vesuvius Challenge · CC BY-NC 4.0 (data))*
- [Vesuvius Challenge Open Data](https://scrollprize.org/data) — Official catalog and access instructions for micro-CT scans, fragment volumes, surface meshes, and volumetric annotations. *(Vesuvius Challenge / EduceLab · CC BY-NC 4.0)*
- [Awesome Scroll Tools (Official Community Projects)](https://scrollprize.org/community_projects) — Official Vesuvius Challenge directory of awarded open-source community tools, materials, reports, and visualizations. *(Vesuvius Challenge Community · MIT)*
- [ScrollPrize/villa](https://github.com/ScrollPrize/villa) — Core Vesuvius Challenge monorepo housing the vesuvius Python library, Volume Cartographer (VC3D), foundation tooling, and volume registration. *(Vesuvius Challenge · MIT)*
- [ScrollPrize Data Browser (PHerc0139 example)](https://scrollprize.org/data_browser/PHerc0139) — Interactive web browser for inspecting open-data scroll scans, pyramid levels, surface predictions, and metadata. *(Vesuvius Challenge · CC BY-NC 4.0 (data))*
- [Scroll 1 Volumetric Sheet Annotation Cubes (Finished)](https://dl.ash2txt.org/full-scrolls/Scroll1/PHercParis4.volpkg/seg-volumetric-labels/finished_cubes/) — Official finished 3D sheet instance annotation cubes released for training volumetric segmentation models. *(Vesuvius Challenge · CC BY-NC 4.0)*
- [Scroll 1 Volumetric Sheet Annotation Cubes (Open)](https://dl.ash2txt.org/full-scrolls/Scroll1/PHercParis4.volpkg/seg-volumetric-labels/cubes/) — Additional Scroll 1 sub-volumes published for community sheet instance annotation. *(Vesuvius Challenge · CC BY-NC 4.0)*
- [Denoised and Contrast-Enhanced Scroll Volumes](https://dl.ash2txt.org/full-scrolls/Scroll1/PHercParis4.volpkg/volumes_denoised_ce/) — Public denoised and contrast-enhanced volumetric CT data directory following the standard open-data volpkg layout. *(Vesuvius Challenge · CC BY-NC 4.0)*

## Data Access, Streaming, Compression & Open-Data Audits

Libraries, chunk loaders, Zarr/OME-Zarr tooling, compression utilities, shared native kernels, and open-data integrity audits.

- [vesuvius (Python Data Library)](https://github.com/scrollprize/vesuvius) — Official Python library for streaming and accessing Vesuvius Challenge scroll CT volumes without storing terabytes locally. *(Vesuvius Challenge · MIT)*
- [vesuvius-c](https://github.com/ScrollPrize/villa/tree/main/vesuvius-c) — Legacy C library for accessing Vesuvius Challenge data (deprecated in favor of the vesuvius Python library and VC3D). *(Vesuvius Challenge · MIT)*
- [vesuvius-phalanx](https://github.com/mvrcii/phalanx) — Python library and CLI providing flexible access to volume and fragment scroll data. *(Marcel Roth · Unspecified)*
- [llfio-chunkloader](https://github.com/climbmax123/LLFIOCunkloadingTestingAndBenching) — C++ LLFIO-based (x, y, z) chunk loader benchmarked for faster, lower-overhead volumetric access than Zarr. *(climbmax123 · Unspecified)*
- [scroll-data-preprocessing](https://github.com/usc-caisplusplus/scroll-data-preprocessing) — Data preprocessing pipeline converting scroll datasets into Zarr format for faster ink-detection training. *(USC CAIS++ · Unspecified)*
- [scroll-data-audit](https://github.com/Bullo27/scroll-data-audit) — Open-data integrity auditor reconciling catalog metadata.json against Zarr arrays, filenames, scan metadata, and pyramid consistency. *(Matteo Bulloni · Unspecified)*
- [vesuvius-catalog](https://github.com/Schurkai/vesuvius-catalog) — Scriptable catalog CLI/library resolving S3/HTTPS URLs, sample assets, and OME-Zarr v2 openers under zarr-python 3. *(Schurkai · Unspecified)*
- [vesuvius_basic_compression](https://github.com/OliverDaubney/vesuvius_basic_compression) — Scripts to compress and mask scroll CT volumes for substantially reduced local storage footprints. *(Oliver Daubney · Unspecified)*
- [vesuvius-build](https://github.com/spelufo/vesuvius-build/tree/main) — Scripts converting TIFF stacks into progressive grid cells or HDF5 volumes for Ilastik and large-scale loading. *(Santiago Pelufo · Unspecified)*
- [vesuvius_image](https://github.com/caethan/vesuvius_image) — Utility for storing, viewing, and efficiently loading TIFF stacks via Zarr (later integrated into Khartes). *(Brett Olsen · Unspecified)*
- [VesuviusDataDownload](https://github.com/JamesDarby345/VesuviusDataDownload) — rclone helper scripts for fast, reliable downloads of large Vesuvius Challenge scroll datasets. *(James Darby · Unspecified)*
- [vesuvius-accelerators](https://github.com/mh0pe/vesuvius-accelerators) — Shared vesuvius_core package, portable C/OpenMP CT kernels, refcounted segment reader, memory guard, and Stage-2 tile screening. *(mh0pe · MIT)*
- [ScrollPrize/villa#3246 — Chunk-Grouped Zarr Sampling & Exact uint8 Stats](https://github.com/ScrollPrize/villa/pull/3246) — Upstream PR introducing chunk-grouped Zarr intensity sampling and exact 256-bin uint8 histogram statistics. *(mh0pe · MIT)*
- [ScrollPrize/villa#3249 — Safe mmap WSM Checkpoint Loading](https://github.com/ScrollPrize/villa/pull/3249) — Upstream PR loading WSM checkpoints with weights_only=True and mmap=True for 3.65x faster load and 3.68x lower peak RAM. *(mh0pe · MIT)*

## Interactive Viewers, Cartography GUIs & 3D Visualization

Desktop and browser viewers, manual annotation GUIs, slab browsers, and pipeline visualizers for scroll CT volumes and meshes.

- [VC3D (Volume Cartographer in Villa)](https://github.com/ScrollPrize/villa/tree/main/volume-cartographer) — Interactive 3D application for viewing, segmenting, editing, and virtually unwrapping Herculaneum scroll volumes. *(Vesuvius Challenge · MIT)*
- [Segment Browser (vesuvius-browser)](https://github.com/jrudolph/vesuvius-browser) — Web-based browser for inspecting layers and open-source ink-detection outputs across released scroll segments. *(Johannes Rudolph · Unspecified)*
- [vesuvius-gui](https://github.com/jrudolph/vesuvius-gui) — Single-binary desktop GUI for rendering scroll volumes and segments on the fly. *(Johannes Rudolph · Unspecified)*
- [vesuvius-render](https://github.com/jrudolph/vesuvius-gui?tab=readme-ov-file#vesuvius-render) — Self-contained CPU segment renderer streaming CT data on the fly from OBJ meshes. *(Johannes Rudolph · Unspecified)*
- [Khartes](https://github.com/KhartesViewer/khartes) — Interactive viewer and manual mesh-creation tool with live preview of rendered papyrus segments. *(Chuck (KhartesViewer) · Unspecified)*
- [vesuvius-blender](https://github.com/spelufo/vesuvius-blender) — Blender tooling for exploring Herculaneum X-ray CT scans and meshes in 3D. *(Santiago Pelufo · Unspecified)*
- [wj-wt-ftt](https://github.com/tomhsiao1260/wj-wt-ftt) — Interactive tool for viewing and annotating volumetric scroll CT data. *(Yao Hsiao & Dalufishe · Unspecified)*
- [Crackle Viewer](https://github.com/schillij95/Crackle-Viewer) — Viewer and annotation interface for browsing surface volumes of rendered segments. *(Julian Schilliger · Unspecified)*
- [vesuvius-compare](https://github.com/giorgioangel/vesuvius-compare/) — Visualization tool for comparing different point-cloud extraction methods on scroll CT data. *(Giorgio Angelotti · Unspecified)*
- [pipeline-visualize](https://github.com/tomhsiao1260/pipeline-visualize) — Interactive visualizer for the initial processing stages of the ThaumatoAnakalyptor pipeline. *(Yao Hsiao · Unspecified)*
- [Volume Viewer (vc-whiteboard demo-3)](https://github.com/tomhsiao1260/vc-whiteboard/tree/demo-3) — Segmentation-team volume viewer tracking already-annotated scroll segments. *(Yao Hsiao · Unspecified)*
- [Vesuvius Challenge Whiteboard](https://github.com/tomhsiao1260/vc-whiteboard/tree/dev) — Collaborative whiteboard web interface for reviewing volumetric scroll coverage. *(Yao Hsiao & Dalufishe · Unspecified)*
- [Neuroglancer Mini](https://github.com/tomhsiao1260/neuroglancer-mini) — Trimmed-down distribution of Neuroglancer adapted for exploring scroll CT data. *(Yao Hsiao · Unspecified)*
- [Scroll Viewer](https://github.com/lukeboi/scroll-viewer) — Fast, lightweight, extensible browser-based viewer for volumetric scroll data. *(Luke Farritor · Unspecified)*
- [ScrollSleuth](https://github.com/Paul-G2/ScrollSleuth) — Web application supporting visual ink searching across segment volumes with multiple display modes. *(Paul Geiger · Unspecified)*
- [ScrollSlabViewer](https://github.com/Paul-G2/ScrollSlabViewer) — 3D slab viewer tailored to the Kaggle Vesuvius Challenge Surface Detection benchmark. *(Paul Geiger · Unspecified)*
- [segment-viewer](https://github.com/tomhsiao1260/segment-viewer) — Web viewer helping segmentation contributors inspect which segments have been processed. *(Yao Hsiao & Dalufishe · Unspecified)*

## 3D Segmentation, Surface Tracing & Winding Estimation

Virtual unrolling toolkits, automatic sheet tracers, winding-number solvers, GPU MLS ports, training augmentations, and surface-prediction materials.

- [Volume Cartographer (EduceLab)](https://github.com/educelab/volume-cartographer) — Original virtual unwrapping toolkit and graphical annotation interface created by EduceLab. *(EduceLab · GPL-3.0)*
- [Volume Cartographer (spacegaier Fork)](https://github.com/spacegaier/volume-cartographer) — Actively maintained community fork of Volume Cartographer widely used for scroll segmentation. *(Philip Allgaier · GPL-3.0)*
- [VC with OME-Zarr & FASP Extensions](https://github.com/hendrikschilling/volume-cartographer) — Volume Cartographer fork with OME-Zarr live slicing, tiled tifxyz rendering, patch-consensus tracing, and winding diffusion. *(Hendrik Schilling · GPL-3.0)*
- [FASP — vc_grow_seg_from_segments & Winding Assignment](https://github.com/hendrikschilling/FASP?tab=readme-ov-file#vc_grow_seg_from_segments) — Documentation of patch-consensus tracing (vc_grow_seg_from_segments), winding diffusion (vc_tifxyz_winding), and quadmesh fill. *(Hendrik Schilling · Unspecified)*
- [ThaumatoAnakalyptor](https://github.com/schillij95/ThaumatoAnakalyptor/tree/main) — Automatic segmentation pipeline combining gradient edge detectors and 3D point-cloud instance segmentation (2023 Grand Prize team). *(Julian Schilliger · Unspecified)*
- [Fast Segment Rendering (sheet_to_mesh.py)](https://github.com/schillij95/ThaumatoAnakalyptor/blob/main/ThaumatoAnakalyptor/sheet_to_mesh.py) — GPU-accelerated segment rendering utility exporting surface volumes in multiple formats. *(Julian Schilliger · Unspecified)*
- [CPU Segment Rendering Commit](https://github.com/schillij95/ThaumatoAnakalyptor/commit/bcd382a0ef59b2a8566ec62a474479ea9d1bb8c2) — CPU fallback rendering implementation for ThaumatoAnakalyptor surface extraction. *(Julian Schilliger & Giorgio Angelotti · Unspecified)*
- [Volumetric_Vesuvius_Labelling](https://github.com/JamesDarby345/Volumetric_Vesuvius_Labelling) — Custom napari tooling for manually annotating volumetric scroll masks used in 3D segmentation training. *(James Darby · Unspecified)*
- [vesuvius_autoseg_preprocess](https://github.com/giorgioangel/vesuvius_autoseg_preprocess) — Collection of scripts for preprocessing CT scroll volumes prior to automated segmentation. *(Giorgio Angelotti · Unspecified)*
- [vesuvius-segment2voxel](https://github.com/giorgioangel/vesuvius-segment2voxel) — Utility generating 1-voxel-thick volumetric segment labels from OBJ surface meshes. *(Giorgio Angelotti · Unspecified)*
- [Volumetric_Instance_to_Mesh](https://github.com/JamesDarby345/Volumetric_Instance_to_Mesh/tree/main) — Tools converting volumetric sheet instance labels into OBJ meshes. *(James Darby · Unspecified)*
- [Hraun](https://github.com/SuperOptimizer/Hraun) — Collection of Python utilities for manipulating and processing volumetric scroll CT data. *(Forrest McDonald · Unspecified)*
- [Volumetric Segmentation Model with Labels](https://github.com/tspersonalgithub/march_2024_progress_submission) — 3D deep learning model separating papyrus sheets from air gaps with accompanying labels. *(Tim Skinner · Unspecified)*
- [VolumeAnnotate](https://github.com/MosheLevy20/VolumeAnnotate) — Partial Python reimplementation of Volume Cartographer for volume annotation workflows. *(Moshe Levy · Unspecified)*
- [VA-Sheet-Tracer](https://github.com/teeohem96/VA-Sheet-Tracer) — Sheet-tracing companion plugin extending VolumeAnnotate. *(Trevor, Tom, Babak & Boaz · Unspecified)*
- [quick-segment](https://github.com/educelab/quick-segment) — Tool projecting outward from annotated Scroll 1 air gaps to build the early Monster Segments. *(EduceLab · Unspecified)*
- [scrollreading](https://github.com/WillStevens/scrollreading) — Flood-fill experiments for extracting non-intersecting papyrus surfaces from CT volumes. *(Will Stevens · Unspecified)*
- [segmata](https://github.com/sgoutteb/segmata) — Surface refinement tool sharpening layer-32 rendering to improve segmentation accuracy. *(Stephane Gouttebroze · Unspecified)*
- [synthetic-pages](https://github.com/lcparker/synthetic-pages) — Generator producing artificial 3D scroll volumes and instance labels for pretraining segmentation networks (corrected upstream URL). *(lcparker · Unspecified)*
- [Mask3D for Scroll Volumes](https://github.com/lcparker/Mask3D) — Mask3D instance segmentation architecture adapted for 3D papyrus scroll volumes (corrected upstream URL). *(lcparker · Unspecified)*
- [pretraining-advantage](https://github.com/lcparker/pretraining-advantage) — Study of synthetic pretraining effects for Mask3D on scroll data, with pretrained and finetuned weights. *(lcparker · Unspecified)*
- [Gabor Filter for Surface Prediction (Kaggle)](https://www.kaggle.com/code/bluetriad/scroll4-gaborfilters/notebook?scriptVersionId=265957590) — Kaggle notebook exploring Gabor filter responses for papyrus surface prediction on Scroll 4. *(Ayush Mishra · Unspecified)*
- [ScrollFiesta](https://github.com/Hob3rMallow/scrollfiesta_public) — Virtual meshing and unwrapping pipeline for Herculaneum papyri with parameterization and portable CubeCL GPU acceleration. *(HariSeldon & contributors · Unspecified)*
- [ScrollFiesta GPU-Accelerated MLS Benchmarks](https://github.com/pscamillo/scrollfiesta_public/blob/cuda-mls/BENCHMARKS.md) — Byte-identical OpenMP + CUDA FP32 MLS projection delivering roughly 6x throughput on ScrollFiesta. *(pscamillo · Unspecified)*
- [scrollfiesta-mls-hip](https://github.com/altommo/scrollfiesta-mls-hip) — Clean-room HIP/ROCm port of ScrollFiesta's MLS-midpoint kernel validated on AMD RX 9070 (gfx1201). *(Alan Thompson (altommo) · Unspecified)*
- [scrollfiesta-mls-cubecl](https://github.com/altommo/scrollfiesta-mls-cubecl) — Portable Rust/CubeCL MLS kernel targeting AMD, NVIDIA, and WGPU with weld-safety and strict parity checks. *(Alan Thompson (altommo) · Unspecified)*
- [Scroll-Specific GPU Training Augmentations (villa#997)](https://github.com/ScrollPrize/villa/pull/997) — GPU-native Squeeze, Decohesion, Warp, Ring, and Streak CT distortion augmentations with ablation benchmarks. *(pscamillo · MIT)*
- [winding-ruler](https://github.com/pscamillo/winding-ruler) — Winding-pitch atlas across 36 scrolls plus qa_holescan for detecting silent z-slice loss in predict3d outputs. *(pscamillo · Unspecified)*
- [vesuvius-automesh](https://github.com/spencerdavis-tx/vesuvius-automesh) — CPU-only, QC-gated automated surface harvesting pipeline producing 279 cm2 of checked Scroll 3 surface with failure records. *(spencerdavis-tx · Unspecified)*
- [winding-sync](https://github.com/abundantjoe/winding-sync) — Structure-tensor relative winding constraint generator reconciled globally via exact L1 integer synchronization LP. *(Joseph Balmaceda · Unspecified)*
- [spiral-fit-consumer-gpu](https://github.com/7jycwjmbfn-eng/spiral-fit-consumer-gpu) — Drop-in bitwise-identical sparse cache and linking replacements running the villa spiral fitter on 12 GB consumer GPUs. *(Shuhan Yang · Unspecified)*
- [HerculeX](https://github.com/adambetka2/HerculeX) — 3D papyrus sheet tracer (unroll-trace) and min-cut turn-number solver for virtual unrolling. *(Adam Betka · MIT)*
- [faster-herculex](https://github.com/mh0pe/faster-herculex) — 1.7–2.3x faster byte-identical CPU sheet tracing and 6.0x faster incremental min-cut turn-number solver for HerculeX. *(mh0pe · MIT / CC BY-NC 4.0 (samples))*
- [adambetka2/herculex#21 — Byte-Identical Fast CPU Tracing](https://github.com/adambetka2/herculex/pull/21) — Upstream PR accelerating HerculeX CPU unroll-trace (1.7–2.3x) and incremental kept-flow turn cuts (10,883 SHA-256 verified files). *(mh0pe · MIT)*
- [VC-Surface-Models](https://github.com/bruniss/VC-Surface-Models) — Repository and write-up for community fiber and papyrus surface prediction models. *(Sean Johnson · Unspecified)*
- [Vesuvius_3D_datasets](https://github.com/JamesDarby345/Vesuvius_3D_datasets) — Instance segmentation label assets prepared for 3D papyrus sheet training. *(James Darby · Unspecified)*
- [Scroll 1 & 3 Surface Predictions](https://dl.ash2txt.org/community-uploads/bruniss/p2_submission/) — Published volumetric papyrus surface prediction outputs for Scroll 1 and Scroll 3. *(Sean Johnson · CC BY-NC 4.0)*
- [Scroll 4 Surface Predictions](https://dl.ash2txt.org/community-uploads/bruniss/Fiber-and-Surface-Models/Predictions/s4/) — Published volumetric papyrus surface predictions for Scroll 4. *(Sean Johnson · CC BY-NC 4.0)*
- [Large Autosegmentation of Scroll 5](https://dl.ash2txt.org/community-uploads/bruniss/p2_submission/s5_initial_trace/) — Early unsupervised large-scale autosegmentation trace of Scroll 5 (contains layer switches; inspect readme). *(Hendrik Schilling & Sean Johnson · CC BY-NC 4.0)*
- [Community Large Segments Archive](http://dl.ash2txt.org/bruniss-uploads/) — Public archive of large community-traced scroll segments. *(Sean Johnson · CC BY-NC 4.0)*
- [Rescaled 7.91 um Fragment Surfaces and Labels](https://dl.ash2txt.org/community-uploads/jrudolph/rescaled-fragments/) — Fragment surfaces and ink labels rescaled to 7.91 um voxel resolution to match scroll scans. *(Johannes Rudolph · CC BY-NC 4.0)*

## Mesh Repair, Layer-Switch Cutting, Joining & Flattening

Tools for detecting self-intersections, repairing `tifxyz` metadata, cutting layer switches, joining patches, unmerging welds, and UV flattening.

- [cut-and-rejoin](https://github.com/mh0pe/cut-and-rejoin) — Two-trace layer-switch cutter and joiner producing larger tifxyz sheets, evaluated at equal area against ATLAS-30K. *(mh0pe · MIT)*
- [windcheck](https://github.com/joe-carr-data/windcheck) — Geometry-only self-intersection detector emitting transverse-clean tifxyz outputs and VC3D overlays. *(Josep Carreras · Unspecified)*
- [Mesh Merging (mesh_merger.py)](https://github.com/schillij95/ThaumatoAnakalyptor/blob/main/ThaumatoAnakalyptor/mesh_merger.py) — Merges overlapping ThaumatoAnakalyptor segment meshes into a single continuous mesh. *(Julian Schilliger · Unspecified)*
- [2D Projection Mesh Merging Prototype](https://gist.github.com/giorgioangel/b4cc56a5514335a2947adb058af2982b) — Prototype merging overlapping segment meshes via 2D projection and planar retriangulation. *(Giorgio Angelotti · Unspecified)*
- [Segment Flattening (slim_uv.py)](https://github.com/schillij95/ThaumatoAnakalyptor/blob/main/ThaumatoAnakalyptor/slim_uv.py) — SLIM-based isometric-distortion-minimizing UV flattening integrated into ThaumatoAnakalyptor. *(Julian Schilliger & Giorgio Angelotti · Unspecified)*
- [slim-flatboi](https://github.com/giorgioangel/slim-flatboi) — Standalone SLIM flattening implementation minimizing isometric distortion for scroll segment meshes. *(Giorgio Angelotti · Unspecified)*
- [tifxyz-repair](https://github.com/Nieuwlaar/tifxyz-repair) — Validates and atomically repairs stale tifxyz bounding boxes matching VC3D loader semantics (companion to villa#1272/#1285). *(Nieuwlaar · Unspecified)*
- [TIFXYZ Doctor](https://github.com/aviad12g/tifxyz-doctor) — Deterministic QA and triage for TIFXYZ surface grids with sparse overlays, null controls, and overlap-isolated benchmarks. *(Aviad Cohen · Unspecified)*
- [vesuvius-unmerge (unmerge-cli)](https://github.com/Jinhojeong/vesuvius-unmerge) — Anisotropic random-walk splitter separating fused sheet instances from surrounding labels while refusing unsupported raw welds. *(Jinho Jeong · Unspecified)*
- [OneSheet](https://github.com/praysimanjuntak/onesheet) — Trace-repair and sheet-joining tool for combining traced Herculaneum papyrus patches into continuous surfaces. *(Pray Apostel (praysimanjuntak) · Unspecified)*
- [fiberjoin](https://github.com/rotem4997/fiberjoin) — Fiber-guided sheet joining utility for linking traced papyrus segments. *(Rotem Ashkenazi · Unspecified)*
- [sheetvote](https://github.com/samvsnvsn/sheetvote) — Consensus voting utility for reconciling overlapping traced papyrus sheets. *(samvsnvsn · Unspecified)*
- [layerslip](https://github.com/cwklurks/layerslip) — Layer-switch analysis and repair utility for traced Herculaneum papyrus surfaces. *(cwklurks · Unspecified)*
- [ScrollPrize/villa#3250 — WSM Residue-Aware Phase Unwrapping & QA](https://github.com/ScrollPrize/villa/pull/3250) — Upstream PR adding Goldstein branch-cut residue-aware phase unwrapping and winding/UV geometry QA for WSM. *(mh0pe · MIT)*

## Cross-Scan Registration & Volume Alignment

Local and parametric registration pipelines aligning traced surfaces, labels, and point clouds across rebuilt or multi-energy CT scans.

- [marks-between-scans](https://github.com/mh0pe/marks-between-scans) — Local sub-voxel registration transferring traced tifxyz sheets to rebuilt vctomo-pag1000 scans (0.19 vox pooled p90 across 1,047 sites). *(mh0pe · MIT)*
- [HARMOS (vctomo-align)](https://github.com/AndreasHad04/vctomo-align) — Parametric whole-volume registration transferring surfaces, labels, and points to rebuilt scans of 19 scrolls with helical view-phase models. *(Andreas Hadjinicolaou · MIT)*
- [VesuviusScrollAlignment](https://github.com/Paul-G2/VesuviusScrollAlignment) — Scripts and report demonstrating image registration across scroll volumes scanned at different energies and resolutions. *(Paul Geiger · Unspecified)*
- [ScrollPrize/villa Volume Registration](https://github.com/ScrollPrize/villa/tree/main/foundation/volume-registration) — Official volume-registration foundation module inside ScrollPrize/villa for aligning multi-scan CT reconstructions. *(Vesuvius Challenge · MIT)*
- [s2slabmap](https://github.com/OliverDaubney/s2slabmap) — Segment-to-segment label mapping utility transferring ink annotations between overlapping renderings. *(Oliver Daubney · Unspecified)*

## Ink Detection Models & Accelerated Inference

3D volumetric, segment-based, and fragment-based ink detectors, fast Rust/CUDA/single-fetch inference engines, and public prediction archives.

- [reader-v5](https://github.com/DomRusso2/reader-v5) — Reader V5 3D/2D ensemble ink-detection network and CLI combining plain, refocused, and 2D branches. *(Domenico Russo · MIT (code) / CC BY-NC 4.0 (weights))*
- [DomRusso2/reader-v5#4 — Exact uint8 Histogram/LUT normalise()](https://github.com/DomRusso2/reader-v5/pull/4) — Upstream PR accelerating Reader V5 normalise() by 13.8–14.5x with bit-identical uint8 histogram and cv2.LUT execution. *(mh0pe · MIT)*
- [fast-ink-maps](https://github.com/mh0pe/fast-ink-maps) — Blackwell B200/B300 CUDA Reader V5 + V3 ink-map renderer and on-card cutter (7.2–7.7x faster at 5 depths). *(mh0pe · MIT)*
- [inkrs](https://github.com/praveenperera/inkrs) — Fast native Rust multi-GPU inference engine supporting Vesuvius Challenge Reader V3 ink-detection models. *(praveenperera · Unspecified)*
- [sheetstream](https://github.com/ricardokraft11/sheetstream) — Single-fetch Zarr block streamer reducing Reader V5 network transfers while preserving sampled layers byte-for-byte. *(Ricardo Macêdo · Unspecified)*
- [reader-v5-fast](https://github.com/Ammar-S-Malik/reader-v5-fast) — Accelerated Reader V5 variant optimizing normalization and tile blending throughput. *(Ammar S. Malik · Unspecified)*
- [3d-ink-detection](https://github.com/ryanchesler/3d-ink-detection) — Volumetric 3D ink-detection model operating directly on full scroll CT volumes without prior segmentation or flattening. *(Ryan Chesler · Unspecified)*
- [LSM (Large Scroll Model)](https://github.com/ryanchesler/LSM/blob/main/README.md) — Self-supervised 3D UNet foundation model pretrained directly on volumetric scroll CT data. *(Ryan Chesler · Unspecified)*
- [UV 3D Ink Predictions Visualizer](https://gist.github.com/giorgioangel/6ae26b126f364dda751a10be0b90b36d) — Script projecting volumetric 3D ink prediction Zarrs onto unwrapped segment UV coordinates. *(Giorgio Angelotti · Unspecified)*
- [Inkalyzer](https://github.com/younader/Inkalyzer) — Explainability package for ink-detection networks supporting prediction inspection and volumetric label generation. *(Youssef Nader · Unspecified)*
- [Vesuvius-Grandprize-Winner](https://github.com/younader/Vesuvius-Grandprize-Winner) — 2023 Vesuvius Challenge Grand Prize winning ink-detection architecture and training code. *(Youssef Nader, Luke Farritor & Julian Schilliger · Unspecified)*
- [ScrollMAE](https://github.com/jgcarrasco/ScrollMAE) — Masked-autoencoder pretraining and finetuning pipeline for 3D ResNet ink detection on unlabeled scroll data. *(Jorge García · Unspecified)*
- [dino-ink-detection](https://github.com/jgcarrasco/dino-ink-detection) — Unsupervised DINO experiments for label-free ink feature discovery in Herculaneum surface volumes. *(Jorge García · Unspecified)*
- [vesuvius-autoresearch](https://github.com/mojomast/vesuvius-autoresearch) — Autonomous evidence-gated experiment harness for ink-detection research with metric contracts and promotion checks. *(mojomast · Unspecified)*
- [Vesuvius-Grandprize-Winner-Plus](https://github.com/jaredlandau/Vesuvius-Grandprize-Winner-Plus) — Extended version of the 2023 Grand Prize ink-detection script adding usability and experimentation features. *(Jared Landau · Unspecified)*
- [Grand Prize 2023 Runner-Up (SQMah)](https://github.com/SQMah/Vesuvius-Grand-Prize-Submission/) — December 2023 Grand Prize runner-up ink-detection submission repository. *(SQ Mah · Unspecified)*
- [Grand Prize 2023 Runner-Up (Schlessinger & Sherafati)](https://github.com/lschlessinger1/vesuvius-grand-prize-submission) — December 2023 Grand Prize runner-up ink-detection pipeline. *(Lou Schlessinger & Arefeh Sherafati · Unspecified)*
- [Grand Prize 2023 Runner-Up (Dal Prá et al.)](https://github.com/erdpx/vesuvius-grand-prize) — December 2023 Grand Prize runner-up ink-detection submission. *(Elian Rafael Dal Prá, Sean Johnson et al. · Unspecified)*
- [vesuvius-kintsugi](https://github.com/giorgioangel/vesuvius-kintsugi) — Floodfill surface-volume labeling utility for rendered papyrus segments. *(Giorgio Angelotti · Unspecified)*
- [scroll-first-letters](https://github.com/lukeboi/scroll-first-letters) — Winning October 2023 First Letters Prize ink-detection model. *(Luke Farritor · Unspecified)*
- [Vesuvius-First-Letters](https://github.com/younader/Vesuvius-First-Letters) — October 2023 First Letters Prize runner-up ink-detection model noted for sharp letter clarity. *(Youssef Nader · Unspecified)*
- [scroll-fourth-second](https://github.com/lukeboi/scroll-fourth-second/blob/master/README.md) — Finetuning of the fourth-place Kaggle fragment model onto rolled scroll surface volumes. *(Luke Farritor · Unspecified)*
- [VesuviusPretraining](https://github.com/younader/VesuviusPretraining) — Scroll-pretraining and fragment-finetuning recipe leading to the First Letters Prize. *(Youssef Nader · Unspecified)*
- [dinov2-vesuvius](https://github.com/SergeyPnev/dinov2-vesuvius) — Self-supervised DINOv2 models pretrained on Scrolls 1–5 with accompanying ink predictions. *(Sergei Pnev · Unspecified)*
- [ink-id](https://github.com/educelab/ink-id) — EduceLab's foundational fragment ink-detection codebase for X-ray CT papyri. *(Stephen Parsons (EduceLab) · Unspecified)*
- [2.5D Fragment Ink Detection Baseline (Kaggle)](https://www.kaggle.com/code/tanakar/2-5d-segmentaion-baseline-inference) — Widely adopted 2.5D segmentation baseline inference notebook for fragment ink detection. *(Ryosuke Tanaka · Apache-2.0)*
- [VesuviusInkGenerator](https://github.com/StewartSethA/VesuviusInkGenerator) — Gradient-ascent generator synthesizing ink-volume patch exemplars from trained detectors. *(Seth Stewart · Unspecified)*
- [ink-seer](https://github.com/StewartSethA/ink-seer) — t-SNE feature-vector clustering and visualization toolkit separating ink from non-ink features. *(Seth Stewart · Unspecified)*
- [Scroll 5 Early Ink Labels](https://github.com/Bodillium/Herculaneum-Scroll-Labels) — Early community-contributed ink label masks for Scroll 5. *(Nicola Bodill · Unspecified)*
- [Volumetric 3D Ink Predictions (Scrolls 1–4)](https://dl.ash2txt.org/community-uploads/bruniss/3d%20Ink%20/) — Public volumetric 3D ink-detection outputs across Scrolls 1 through 4. *(Sean Johnson · CC BY-NC 4.0)*
- [3D Ink Predictions Zarr Archive](https://dl.ash2txt.org/community-uploads/ryan/) — Full-scroll 3D volumetric ink-detection predictions stored in Zarr format. *(Ryan Chesler · CC BY-NC 4.0)*
- [Scroll 4 Grand Prize Model Predictions](https://dl.ash2txt.org/community-uploads/luke/youssef_uploads/scroll_4/) — Published Scroll 4 inference outputs from the 2023 Grand Prize model. *(Youssef Nader · CC BY-NC 4.0)*
- [Crackle Labels on Scroll 1](https://dl.ash2txt.org/community-uploads/bruniss/) — Public community upload archive including Scroll 1 crackle labels. *(Sean Johnson · CC BY-NC 4.0)*

## Hugging Face Models, Checkpoints & Surface Datasets

Open model weights, Greek letter classifiers, surface-patch benchmarks, crosswalk tables, and traced-sheet atlases hosted on Hugging Face.

- [mh0pe/vesuvius-b2-greek-letter-reader](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader) — Frozen 4-fold Greek letter recognition model (24 letters + blank, 4.82M params/checkpoint, ONNX/Safetensors). *(mh0pe · CC BY-NC 4.0)*
- [mh0pe/vesuvius-b2-greek-letter-reader-paired](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader-paired) — Paired and single-view research adapters on frozen B2 features for damaged Greek letter crops. *(mh0pe · CC BY-NC 4.0)*
- [mh0pe/vesuvius-b2-greek-letter-reader-finetuned](https://huggingface.co/mh0pe/vesuvius-b2-greek-letter-reader-finetuned) — B2 finetuned on 2,575 rolled-scroll letters and blank papyrus (blank false positives 62% -> 2%; left-out scroll accuracy 81% -> 89%). *(mh0pe · CC BY-NC 4.0)*
- [mh0pe/vesuvius-atlas-30k-crosswalk](https://huggingface.co/datasets/mh0pe/vesuvius-atlas-30k-crosswalk) — Crosswalk table linking Qualzz20's ATLAS-30K layouts to 29,359 public prediction canvases across 36 specimens. *(mh0pe · MIT)*
- [mh0pe/vesuvius-megasheet-geometry](https://huggingface.co/datasets/mh0pe/vesuvius-megasheet-geometry) — Geometry-only flattened papyrus surface atlas across 23 Herculaneum specimens (38 archives, 3D mappings and support masks). *(mh0pe · CC BY-NC 4.0)*
- [Qualzz20/ATLAS-30K](https://huggingface.co/datasets/Qualzz20/ATLAS-30K) — Independently traced papyrus surface-patch reference dataset used for equal-area cut-and-rejoin and turn-number evaluation. *(Qualzz20 · MIT)*
- [Qualzz20/ATLAS-15k](https://huggingface.co/datasets/Qualzz20/ATLAS-15k) — Earlier 15k-patch release of the ATLAS Herculaneum papyrus surface dataset. *(Qualzz20 · MIT)*
- [broekzak/herculex_sheets](https://huggingface.co/datasets/broekzak/herculex_sheets) — Public whole-scroll HerculeX m7 sheet traces providing uncut baseline comparisons. *(broekzak · CC BY-NC 4.0)*
- [ROSSAAT/herculaneum-traced-sheets](https://huggingface.co/datasets/ROSSAAT/herculaneum-traced-sheets) — Public dataset of traced papyrus sheets spanning 26 Herculaneum scrolls. *(ROSSAAT · CC BY-NC 4.0)*
- [domenicor046/reader-v2-labels](https://huggingface.co/datasets/domenicor046/reader-v2-labels) — Training and evaluation ink labels published alongside the Reader family of ink-detection models. *(Domenico Russo · CC BY-NC 4.0)*
- [Dreamskid/herculabels](https://huggingface.co/datasets/Dreamskid/herculabels) — Community-curated Herculaneum label dataset (version 2026.12.27.1). *(Dreamskid · CC BY-NC 4.0)*
- [scrollprize/hecate](https://huggingface.co/scrollprize/hecate) — Official Vesuvius Challenge model card hosted on Hugging Face. *(Vesuvius Challenge · CC BY-NC 4.0)*
- [scrollprize/ink_9um](https://huggingface.co/scrollprize/ink_9um) — Official compact 9 um ink-detection model pair released by Vesuvius Challenge. *(Vesuvius Challenge · CC BY-NC 4.0)*
- [ruiconte/argus-v3](https://huggingface.co/ruiconte/argus-v3) — Public Argus V3 ink-detection model weights published on Hugging Face. *(ruiconte · CC BY-NC 4.0)*
- [RDS777/reader-v5-layer-order](https://huggingface.co/RDS777/reader-v5-layer-order) — Layer-order variant and artifacts related to Reader V5 surface orientation experiments. *(RDS777 · CC BY-NC 4.0)*

## Letter Recognition, Papyrology, Evidence Fusion & Controls

Review workflows, log-odds fusion, control-gated hypothesis testing, validation harnesses, and topological-repair companion datasets.

- [vesuvius-hunt-skill](https://github.com/mh0pe/vesuvius-hunt-skill) — Agent skill for reviewing Herculaneum ink maps, log-odds evidence fusion, layered 3D export, and Greek hypotheses against controls. *(mh0pe · MIT)*
- [Ink Detection Validation Harness](https://github.com/khj1222/vesuvius-challenge) — Whole-region holdout validation mask generator, DRD/pseudo-F-measure scoring, checkpoint sweeps, and k-fold harness. *(khj1222 · Unspecified)*
- [pherc1218-topological-repair (Kaggle Dataset)](https://www.kaggle.com/datasets/jhjeong0815/pherc1218-topological-repair) — Three-tier dataset documenting 54,377 repaired sheet-fusion sites in published PHerc1218 instance labels. *(Jinho Jeong · Unspecified)*
- [vesuvius-sheet-tools](https://github.com/IyanDopico/vesuvius-sheet-tools) — Intensity-based sheet splitter and matched spatial-control cross-check companion to pherc1218-topological-repair. *(Iyan Dopico · Unspecified)*

## Formal Verification, Numerical Reproducibility & Audit Suites

Lean 4 equivalence proofs, cross-device reproducibility audits, phantom contamination checks, compiler precision fixes, and validation suites.

- [vesuvius-repro](https://github.com/TAUIL-Abd-Elilah/vesuvius-repro) — Regional reproducibility spot-checks across 41 m7 artifacts on 36 scrolls verifying TTA provenance and Dice agreement. *(TAUIL Abd Elilah · Unspecified)*
- [vesuvius-phantom-audit](https://github.com/Schurkai/vesuvius-phantom-audit) — Chunk-listing phantom contamination audit across 36 published m7 surface predictions with voxel-exact cleanup tool. *(Schurkai · Unspecified)*
- [Herculaneum Scroll Tools](https://github.com/axiosdevs/herculaneum-scroll-tools) — CT-consistency QA (audit_ct_support) measuring phantom fractions across 36 samples, plus registration and dual-energy rendering. *(axiosdevs · Unspecified)*
- [spiralcheck](https://github.com/Nicodol/spiralcheck) — CPU-only held-out spiral-fit evaluator quantifying spatial leakage, winding-order checks, and synthetic planted-defect demos. *(Nicolas Dolegieviez · Unspecified)*
- [vesuvius-surface-geometry-diagnostic](https://github.com/Jinhojeong/vesuvius-surface-geometry-diagnostic) — Geometry-stratified failure diagnostic in compressed regions with a 200-patch pool and topometrics oracle analysis. *(Jinho Jeong · Unspecified)*
- [pytorch/xla#9779 — Propagate mat_mul_precision() to Transposed/Backward Convs](https://github.com/pytorch/xla/pull/9779) — Upstream compiler fix stopping silent precision loss in Cloud TPU transposed and backward convolutions. *(mh0pe · BSD-3-Clause)*
- [vesuvius-worklog](https://github.com/mh0pe/vesuvius-worklog) — Rolling 3-month public changelog, owned asset catalog, 18 research preprints, formal proof receipts, and benchmark CSVs. *(mh0pe · MIT)*
- [Formal Equivalence Proof Receipts (Lean 4.37.1, 7/7 Suites)](https://github.com/mh0pe/vesuvius-worklog/blob/main/data/equivalence_proofs_summary.json) — Machine-readable proof summary covering TurboLean, PastaLean, ClangIR, and zword formal equivalence suites. *(mh0pe · MIT)*
- [awesome-project-vesuvius](https://github.com/mh0pe/awesome-project-vesuvius) — Machine-validated JSON catalog and curated Awesome list covering the open-source Vesuvius Challenge ecosystem. *(mh0pe · MIT)*

## Research Papers, Preprints & Technical Reports

Foundational papers, dissertation, technical reports, historical notes, and all 18 publication-cleared research preprints (Markdown, PDF, and LaTeX).

### Papers, Technical Reports & Notes

- [EduceLab-Scrolls: Verifiable Recovery of Text from Herculaneum Papyri Using X-ray CT](https://arxiv.org/abs/2304.02084) — Foundational 2023 EduceLab paper introducing the Herculaneum scroll dataset and verifiable text-recovery methodology. *(Stephen Parsons, C. Seth Parker, Christy Chapman, Mami Hayashida & W. Brent Seales · arXiv)*
- [ThaumatoAnakalyptor Technical Report and Roadmap](https://github.com/schillij95/ThaumatoAnakalyptor/blob/main/documentation/ThaumatoAnakalyptor___Technical_Report_and_Roadmap.pdf) — Technical report detailing the ThaumatoAnakalyptor automatic segmentation pipeline and roadmap. *(Julian Schilliger · Unspecified)*
- [Physical Equalization of Scrolls' Brightness (Scroll_Equalizer)](https://github.com/giorgioangel/vesuvius_autoseg_preprocess/blob/main/equalize/Scroll_Equalizer.pdf) — Technical note on physics-informed brightness equalization for Herculaneum CT scroll volumes. *(Giorgio Angelotti · Unspecified)*
- [Hard-Hearted Scrolls (PhD Dissertation)](https://uknowledge.uky.edu/cs_etds/138/) — University of Kentucky PhD dissertation establishing volumetric CT ink detection and virtual unwrapping foundations. *(Stephen Parsons · All rights reserved (ETD))*
- [Kaggle Challenge Top Ink Detection Model Analysis](https://github.com/ainatersol/Vesuvius-InkDetection/blob/main/additional_findings.md) — Ablation and error analysis following up on the top Kaggle fragment ink-detection solutions. *(Ryan Chesler · Unspecified)*
- [Ink Detection Model Resolution Analysis](https://github.com/MIC-DKFZ/OverthINKingSegmenter/blob/master/vesuvius_followup_writeup.pdf) — Follow-up study examining spatial resolution effects in fragment ink-detection networks. *(Yannick Kirchhoff, Maximilian Rokuss & Benjamin Hamm · Unspecified)*
- [Creating Segments from Intersecting Horizontal and Vertical Fibers](https://gist.github.com/jrudolph/3e0ebbd6e731f794733c236a86ff39fb) — Technical note on reconstructing papyrus sheets from orthogonal fiber intersections. *(Johannes Rudolph · Unspecified)*
- [Introduction to Ink Detection (Medium)](https://medium.com/@jaredlandau/vesuvius-challenge-ink-detection-part-1-introduction-1cb125a56b21) — Accessible introductory guide to neural ink detection in Herculaneum papyrus surface volumes. *(Jared Landau · All rights reserved)*
- [First Ink on Scroll 1](https://caseyhandmer.wordpress.com/2023/08/05/reading-ancient-scrolls/) — Historical 2023 blog report documenting early visual crackle and ink-detection discoveries on Scroll 1. *(Casey Handmer · All rights reserved)*
- [CT Scanning Campfire Scrolls](https://dl.ash2txt.org/community-uploads/waynewaynehello/) — DIY replicated carbonized papyrus phantom scans acquired with a personal CT scanner. *(Ahron Wayne · CC BY-NC 4.0)*

### Research Preprints (`mh0pe/vesuvius-worklog`, 18 Manuscripts)

All 18 publication-cleared manuscripts are available in Markdown, PDF, and LaTeX (not peer reviewed; no embargoed or sealed-specimen measurements):

| # | Title | Formats | Summary |
| ---: | --- | --- | --- |
| 00 | [Reassessment of 1,109 methods set aside in a program for virtual unrolling and ink detection](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/00-reassessment-of-methods-set-aside.md) | [MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/00-reassessment-of-methods-set-aside.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/00-reassessment-of-methods-set-aside.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/00-reassessment-of-methods-set-aside.tex) | Audits 1,109 historical dismissals (946 cleared reported; only 97/540 tested failures carry strong negative evidence). |
| 01 | [Sheet-switch frequency and surface size after cutting and rejoining traces of carbonized papyrus](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/01-sheet-switch-frequency-and-surface-size-cut-and-rejoin.md) | [MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/01-sheet-switch-frequency-and-surface-size-cut-and-rejoin.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/01-sheet-switch-frequency-and-surface-size-cut-and-rejoin.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/01-sheet-switch-frequency-and-surface-size-cut-and-rejoin.tex) | Four-arm equal-area cut-and-rejoin evaluation across PHerc. 1299, 1451, 1545, and 332. |
| 02 | [Negative controls for cross-resolution confirmation of ink in Herculaneum papyrus scans](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/02-negative-controls-cross-resolution-ink.md) | [MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/02-negative-controls-cross-resolution-ink.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/02-negative-controls-cross-resolution-ink.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/02-negative-controls-cross-resolution-ink.tex) | Quantifies false confirmation when re-checking coarse ink candidates on sharper scans against blank-back controls. |
| 04 | [Transfer of simulated-stroke and photograph-supervised ink detectors to opened Herculaneum papyri](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/04-simulated-stroke-and-photo-supervision-transfer.md) | [MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/04-simulated-stroke-and-photo-supervision-transfer.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/04-simulated-stroke-and-photo-supervision-transfer.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/04-simulated-stroke-and-photo-supervision-transfer.tex) | 24 matched fits comparing simulated-stroke vs. photograph-supervised ink detectors on opened papyri. |
| 05 | [Correlated turn-number errors in repeated tracing of carbonized papyrus](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/05-correlated-turn-number-errors-in-repeated-tracing.md) | [MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/05-correlated-turn-number-errors-in-repeated-tracing.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/05-correlated-turn-number-errors-in-repeated-tracing.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/05-correlated-turn-number-errors-in-repeated-tracing.tex) | Measures repeated identical wrong turn assignments on 3,522 hand-labelled PHerc. 332 points. |
| 06 | [Identifying the written face of Herculaneum papyrus from fibre orientation and air gaps in computed tomography](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/06-identifying-written-face-from-ct-fibres-and-gaps.md) | [MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/06-identifying-written-face-from-ct-fibres-and-gaps.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/06-identifying-written-face-from-ct-fibres-and-gaps.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/06-identifying-written-face-from-ct-fibres-and-gaps.tex) | Label-free recto/verso orientation from raw CT fiber direction and air gaps across 200 pieces. |
| 07 | [Executable research protocols and fault detection in scientific software written by artificial intelligence agents](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/07-executable-research-protocols-and-fault-detection.md) | [MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/07-executable-research-protocols-and-fault-detection.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/07-executable-research-protocols-and-fault-detection.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/07-executable-research-protocols-and-fault-detection.tex) | Measures protocol computability (171/415 rules) and complementary fault detection across 36 matched code changes. |
| 08 | [Repeatability of candidate letter identifications after retracing Herculaneum papyrus in the same scan](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/08-repeatability-of-letter-identifications-after-retracing.md) | [MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/08-repeatability-of-letter-identifications-after-retracing.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/08-repeatability-of-letter-identifications-after-retracing.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/08-repeatability-of-letter-identifications-after-retracing.tex) | Tests letter repeatability after same-scan retracing across 22 scrolls vs. controlled reference recuts. |
| 09 | [A mirror-asymmetry test for writing on ink maps of Herculaneum papyri](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/09-mirror-asymmetry-test-for-writing-on-ink-maps.md) | [MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/09-mirror-asymmetry-test-for-writing-on-ink-maps.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/09-mirror-asymmetry-test-for-writing-on-ink-maps.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/09-mirror-asymmetry-test-for-writing-on-ink-maps.tex) | Evaluates asymmetric Greek capital preference across 115 sharp maps from 5 Herculaneum scrolls. |
| 11 | [Physical signs and blank-face controls for distinguishing ink from fibre in Herculaneum papyri](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/11-physical-signs-and-blank-face-controls-ink-vs-fibre.md) | [MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/11-physical-signs-and-blank-face-controls-ink-vs-fibre.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/11-physical-signs-and-blank-face-controls-ink-vs-fibre.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/11-physical-signs-and-blank-face-controls-ink-vs-fibre.tex) | Evaluates surface roughness, sub-layer brightness, and back-face calibration against blank controls. |
| 13 | [Numerical reproducibility of papyrus ink maps across arithmetic formats, tile grids and accelerators](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/13-numerical-reproducibility-of-papyrus-ink-maps.md) | [MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/13-numerical-reproducibility-of-papyrus-ink-maps.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/13-numerical-reproducibility-of-papyrus-ink-maps.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/13-numerical-reproducibility-of-papyrus-ink-maps.tex) | Quantifies tile-grid flips vs. FP16/FP32-sum drift and demonstrates exact T4-to-TPU v5e-1 SHA-256 parity. |
| 14 | [Non-uniqueness and near-optimality in exact turn assignments for papyrus surface patches](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/14-non-uniqueness-in-exact-turn-assignments.md) | [MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/14-non-uniqueness-in-exact-turn-assignments.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/14-non-uniqueness-in-exact-turn-assignments.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/14-non-uniqueness-in-exact-turn-assignments.tex) | Quantifies exact objective-value ties in HerculeX turn-assignment graphs with min-cost flow certificates. |
| 16 | [Repeatability of blinded vision-model judgments of papyrus sheet continuity in computed tomography](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/16-repeatability-of-blinded-vision-model-sheet-continuity.md) | [MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/16-repeatability-of-blinded-vision-model-sheet-continuity.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/16-repeatability-of-blinded-vision-model-sheet-continuity.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/16-repeatability-of-blinded-vision-model-sheet-continuity.tex) | Benchmarks planted-switch recall vs. real-trace repeatability for blinded readers and open VLMs. |
| 18 | [When the published Vesuvius surface-scoring formula rewards merged sheets in synthetic masks](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/18-when-vesuvius-surface-score-rewards-merged-sheets.md) | [MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/18-when-vesuvius-surface-score-rewards-merged-sheets.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/18-when-vesuvius-surface-score-rewards-merged-sheets.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/18-when-vesuvius-surface-score-rewards-merged-sheets.tex) | Maps 132 synthetic recall/noise/merge cells showing regimes where composite surface scoring rewards merges. |
| 19 | [Estimating one-sided papyrus surface area in 34 Herculaneum scans and evaluating denominators for mapping coverage](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/19-papyrus-surface-area-census-34-scans.md) | [MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/19-papyrus-surface-area-census-34-scans.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/19-papyrus-surface-area-census-34-scans.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/19-papyrus-surface-area-census-34-scans.tex) | Estimates ~311,500 cm2 one-sided papyrus surface area across 34 Herculaneum CT scans. |
| 20 | [Silent loss of precision in transposed convolutions on a tensor processing unit during papyrus surface segmentation](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/20-tpu-transposed-convolution-precision-loss.md) | [MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/20-tpu-transposed-convolution-precision-loss.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/20-tpu-transposed-convolution-precision-loss.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/20-tpu-transposed-convolution-precision-loss.tex) | Documents torch_xla dropping mat_mul_precision() on transposed and backward convolutions and validates the fix. |
| 21 | [Local sub-voxel surface transfer and downstream contrast evaluation across reconstructed Herculaneum micro-CT volumes](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/21-local-sheet-registration-across-rebuilt-ct-scans.md) | [MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/21-local-sheet-registration-across-rebuilt-ct-scans.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/21-local-sheet-registration-across-rebuilt-ct-scans.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/21-local-sheet-registration-across-rebuilt-ct-scans.tex) | 1,047 matched sites across 18 paired vctomo-pag1000 scrolls achieving 0.192 vox pooled LOO p90 registration error. |
| 22 | [Machine-checked formal equivalence and bit-exact algorithmic acceleration in virtual unrolling pipelines](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/22-formal-equivalence-and-exact-acceleration-in-virtual-unrolling.md) | [MD](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/22-formal-equivalence-and-exact-acceleration-in-virtual-unrolling.md) · [PDF](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/pdf/22-formal-equivalence-and-exact-acceleration-in-virtual-unrolling.pdf) · [TeX](https://github.com/mh0pe/vesuvius-worklog/blob/main/papers/latex/22-formal-equivalence-and-exact-acceleration-in-virtual-unrolling.tex) | Summarizes 379 Lean 4.37.1 theorems, 7/7 equivalence suites, and verified upstream kernel speedups. |

## Competitions, Milestones & Community

Kaggle competitions, top-10 solution write-ups, official prize tracks, open-problems roadmaps, talks, and the community Discord.

- [Kaggle: Vesuvius Challenge — Ink Detection](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/overview) — 2023 fragment-based ink detection machine learning competition that launched community ink modeling. *(Vesuvius Challenge / Kaggle · Competition Rules)*
- [Kaggle Ink Detection — 1st Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417496) — First-place winning write-up from the 2023 Kaggle fragment ink detection competition. *(Ryan Chesler · Public write-up)*
- [Kaggle Ink Detection — 2nd Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417255) — Second-place write-up from the 2023 Kaggle fragment ink detection competition. *(RTX2309 · Public write-up)*
- [Kaggle Ink Detection — 3rd Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417536) — Third-place write-up from the 2023 Kaggle fragment ink detection competition. *(wuyu · Public write-up)*
- [Kaggle Ink Detection — 4th Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417779) — Fourth-place write-up from the 2023 Kaggle fragment ink detection competition. *(POSCO DX (Heeyoung Ahn) · Public write-up)*
- [Kaggle Ink Detection — 5th Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417642) — Fifth-place write-up from the 2023 Kaggle fragment ink detection competition. *(Aksell · Public write-up)*
- [Kaggle Ink Detection — 6th Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417274) — Sixth-place write-up from the 2023 Kaggle fragment ink detection competition. *(chumajin · Public write-up)*
- [Kaggle Ink Detection — 7th Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417430) — Seventh-place write-up from the 2023 Kaggle fragment ink detection competition. *(OverthINKingSegmenter · Public write-up)*
- [Kaggle Ink Detection — 8th Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417383) — Eighth-place write-up from the 2023 Kaggle fragment ink detection competition. *(Luck is all you need · Public write-up)*
- [Kaggle Ink Detection — 9th Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417361) — Ninth-place write-up from the 2023 Kaggle fragment ink detection competition. *(still 1 fold, 2 net · Public write-up)*
- [Kaggle Ink Detection — 10th Place Solution](https://www.kaggle.com/competitions/vesuvius-challenge-ink-detection/discussion/417363) — Tenth-place write-up from the 2023 Kaggle fragment ink detection competition. *(Feng Qilong · Public write-up)*
- [Kaggle: Vesuvius Challenge — Surface Detection](https://www.kaggle.com/competitions/vesuvius-challenge-surface-detection) — Kaggle competition targeting 3D papyrus sheet surface detection inside rolled Herculaneum CT volumes. *(Vesuvius Challenge / Kaggle · Competition Rules)*
- [Vesuvius Challenge Discord Community](https://discord.com/invite/uTfNwwecCQ) — Primary real-time community hub for segmentation, ink detection, data access, and prize updates. *(Vesuvius Challenge · Community)*
- [2023 Grand Prize Technical Presentation (YouTube)](https://www.youtube.com/watch?v=F5ak1pRaqVo&ab_channel=VesuviusChallenge) — Official presentation walking through the 2023 Grand Prize segmentation and ink-detection pipeline. *(Youssef Nader & Julian Schilliger · YouTube)*
- [Vesuvius Challenge — 2026 Open Problems](https://scrollprize.org/2026_open_problems) — Official overview of open technical problems across virtual unrolling, turn assignment, and ink recovery. *(Vesuvius Challenge · Public)*
- [Vesuvius Challenge — 2027 First Letters Prize](https://scrollprize.org/2027_first_letters) — Official prize track targeting verifiable first-letter recovery in newly scanned scrolls. *(Vesuvius Challenge · Competition Rules)*
- [Vesuvius Challenge — Master Plan](https://scrollprize.org/master_plan) — Official strategic roadmap for scaling virtual unwrapping and reading the Herculaneum library. *(Vesuvius Challenge · Public)*

## Catalog CLI & Validation

[`scripts/validate_catalog.py`](scripts/validate_catalog.py) is a zero-dependency Python 3.12+ validator and query CLI. It checks JSON schema integrity, slug and URL uniqueness, dotted `http(s)` URL syntax, `README.md` header and crosslink bar rules, tagged and closed Markdown code fences, GitHub-compatible `#anchor` and relative links, and **100% catalog URL coverage** in `README.md`.

```bash
# Run full validation suite
python3 scripts/validate_catalog.py --check

# Print deterministic catalog statistics
python3 scripts/validate_catalog.py --stats

# Query by category or resource kind (outputs JSON)
python3 scripts/validate_catalog.py --category huggingface-models-datasets
python3 scripts/validate_catalog.py --kind proof
python3 scripts/validate_catalog.py --category ink-detection-inference --kind tool
```

Exact verbatim output of `python3 scripts/validate_catalog.py --stats` (verified automatically by CI):

```text
Total resources: 205
Categories: 12/12
By category:
  official-portals-open-data: 8
  data-access-streaming-audits: 14
  interactive-viewers-visualization: 17
  segmentation-surface-tracing: 41
  mesh-repair-cutting-flattening: 14
  cross-scan-registration: 5
  ink-detection-inference: 33
  huggingface-models-datasets: 15
  papyrology-fusion-controls: 4
  formal-verification-reproducibility: 9
  papers-preprints-reports: 28
  competitions-milestones-community: 17
By kind:
  portal: 6
  tool: 77
  viewer: 16
  model: 27
  dataset: 10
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

Contributions are welcome! Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) before opening a pull request. Every new resource must be added to both [`catalog/resources.json`](catalog/resources.json) and `README.md` and pass `validate_catalog.py --check`, `pytest` (`>= 95%` coverage), Commitizen checks, and Docker verification.

## License & Attribution

This catalog, validator CLI, tests, and documentation are released under the **MIT License** ([`LICENSE`](LICENSE)). Individual linked repositories, datasets, and model weights carry their respective upstream licenses.

Scroll-derived datasets and references follow [Vesuvius Challenge Open Data](https://scrollprize.org/data) (**CC BY-NC 4.0**). Mandatory foundational citation:

> Stephen Parsons, C. Seth Parker, Christy Chapman, Mami Hayashida, and W. Brent Seales. 2023. *EduceLab-Scrolls: Verifiable Recovery of Text from Herculaneum Papyri Using X-ray CT.* arXiv:2304.02084. https://arxiv.org/abs/2304.02084
