# CMIDO — Reproducibility Statement

**Repository:** `Sanjayram3269/CMIDO`
**Branch:** `main`
**Frozen dashboard checkpoint:** `c100b477ed8b79e8cdf1384ecfddd80b136adb78`
**Packaging session:** 2026-10-14

This statement records how the final package was produced and how it can be reproduced.

## How the package was produced

1. The frozen dashboard checkpoint was verified to be synced with `origin/main`.
2. The 8M, 8N, 8O, 8P, 8Q, 8R, and 8S gates were executed from the frozen result files.
3. The 8Q publication tables and 8R publication figures were verified against their declared sources.
4. The 8S reconciliation was used as the stronger numeric check.
5. The full construction + optimization regression suite was run as the final verification.
6. The editable manuscript and review copy were assembled from the frozen evidence and existing documentation.
7. The package folder was populated with figures, tables, supplementary pointers, audit pointers, reproducibility
   notes, and the supervisor-review message.

## What is source of truth

The source of truth for the manuscript’s numbers is the frozen result files and the 8Q/8R publication artifacts
generated from them.

Reproducibility does not depend on this package folder alone; it depends on the repository plus the result files
under `results/` plus the generation scripts.

## Results not recomputed in this packaging step

No new scientific results were generated in this packaging step. The tables and figures in this package are copies
of the already-frozen 8Q/8R artifacts for convenience.

## Environment summary

- Repository root: `D:/CMIDO`
- Branch: `main`
- HEAD: `c100b477ed8b79e8cdf1384ecfddd80b136adb78`
- `origin/main`: same SHA
- Python: 3.12.10
- OS: Windows
- Architecture: AMD64
- Tracked working tree at packaging time: clean
- Pre-existing untracked artifacts: preserved

## Seeds and configuration references

- RO3.6 uses 11 locked forecast origins, 4 common materials, and 12 realized months per origin/material.
- The inference unit is the forecast origin.
- Uncertainty uses paired bootstrap and Benjamini–Hochberg multiplicity control.
- Exact seeds and configuration details are recorded with the result artifacts and generation scripts.
- RO1 26C.3-F derives each cell's bootstrap seed deterministically from the complete dataset–series key
  (`zlib.crc32(f"{dataset}|{series}") % 10000` plus the fixed base seed, horizon and metric index).
  It no longer uses process-salted `hash()`; reruns under different `PYTHONHASHSEED` values reproduce
  byte-identical p-values, confidence intervals and BH flags
  (`04_RESULTS/RO1/probabilistic_calibration/analysis_26c3f/RO1_step26c3f_paired_bootstrap_results.csv`).

## Source/result manifest

A machine-readable manifest is recorded at:

- `results/CMIDO_FINAL_PACKAGE_MANIFEST.json`

It records the repo head, origin head, repo sync status, environment summary, and the status of each evidence gate.

## Final verification command

```bash
cd /d/CMIDO
git fetch origin main
git checkout main
git rev-parse HEAD
git rev-parse origin/main
git status --short

python -m pytest tests/construction/ tests/optimization/ -q --tb=line
```

The final regression result for this packaging session was:

- 1059 passed
- exit code 0

A more focused freeze-relevant suite also passes:

```bash
cd /d/CMIDO
python -m pytest \
  tests/construction/test_dashboard_10a14.py \
  tests/construction/test_dashboard_10a13.py \
  tests/construction/test_dashboard_shell.py \
  tests/construction/test_dashboard_ui.py \
  tests/construction/test_dashboard_artifact_adapters.py \
  tests/construction/test_dashboard_app_contract.py \
  tests/construction/test_dashboard_10a9.py \
  tests/construction/test_dashboard_10a10.py \
  tests/construction/test_dashboard_10a11.py \
  tests/construction/test_dashboard_10a12.py \
  tests/optimization/ \
  -q --tb=line
```

## Rendering the manuscript PDF

The review-draft PDF is built from the authoritative Markdown source and the frozen publication figures. It is a
single-page-layout render (not a typeset journal proof):

```bash
cd /d/CMIDO
python -B deliverables/CMIDO_FINAL_RESEARCH_PACKAGE/01_MANUSCRIPT/build_manuscript_pdf.py
```

Output: `deliverables/CMIDO_FINAL_RESEARCH_PACKAGE/04_PDF/CMIDO_PUBLICATION_MANUSCRIPT_DRAFT_V1.pdf`.
The build embeds publication figures F1\u2013F6 inline (Flate-compressed RGB XObjects) and is covered by
`tests/optimization/test_manuscript_pdf.py`, which rebuilds the PDF and asserts page count, figure embedding,
figure aspect-ratio preservation, absence of clipped text/blank pages, and expected text markers.

The renderer requires only `reportlab`; page-count and text-extraction verification use `pymupdf` when available
and fall back to `pypdf` otherwise.

## Limitations of reproducibility here

- The rendered PDF is a review copy: it lays out the manuscript text and figures sequentially and is not a
  formatted journal submission (no journal style file, no typeset equations, no reference manager integration).
  The manuscript contains no LaTeX equations in this draft, so no equation typesetting is required.
- Some dashboard widget/button labels render only at runtime and are not asserted as visible labels in the
  headless AppTest surface.
- Reported SHA-256 fingerprints in prior artifacts have not been recomputed and verified in this packaging session;
  8S verifies source/file consistency under the declared rules, but that is not the same as recomputing every
  previously reported fingerprint from scratch.

## Stop condition

This reproducibility statement supports a review draft, not a submission claim. It is not sufficient on its own to
claim journal-submission readiness.

<!-- End of reproducibility statement. -->

## RO1 data provenance and source-defined 2020 assumption

- RO1 price data: Singapore Department of Statistics, *Construction Material Market Prices, Monthly*
  (table TS/M211251), sourced from BCA, published on data.gov.sg under the Open Data Licence.
- RO1 demand data: Singapore Department of Statistics, *Demand For Construction Materials, Monthly*
  (table TS/M400901), sourced from BCA monthly supplier surveys and Enterprise Singapore trade statistics,
  published under the same licence.
- Snapshot coverage: prices 1999-01 to 2026-06; demand 1999-01 to 2026-05. The official pages were serving
  data through 2026-08 when checked on 2026-12-07; the repository copy is an earlier monthly vintage.
- Units: S$/tonne and thousand tonnes respectively, except ready-mixed concrete (S$/cubic metre and
  thousand cubic metres). Full per-series units and source definitions are in
  `data/metadata/RO1_data_provenance.json`.
- The price source's May–July 2020 assumption is documented verbatim in the provenance manifest with all
  13 affected cells. No RO1 model or result consumes a COVID indicator.

