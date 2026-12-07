# RO1 — Closure and Final Evidence Report

**Research objective:** RO1 — probabilistic price and demand forecasting with conformal calibration (`RO1_PRICE`, `RO1_DEMAND`).
**Date:** 2026-12-07 (provenance reconciliation).
**Basis:** `docs/RO1_26C3I_Provenance_And_Temporal_Integrity_Audit_v1.0.md`, `data/metadata/RO1_data_provenance.json`, `docs/RO1_26C3A_Probabilistic_Calibration_Specification_v1.0.md`, the RO1 experiment scripts, and the frozen result tree.
**Verdict:** `CLOSED` (O-1, O-2, O-3 and O-4 resolved 2026-12-07).

---

## 1. Verdict

RO1 is **closed**. The analysis was already reproducible: the frozen chain re-executes to the same numbers, the corrected 26C.3-F is byte-identical across processes, the gates pass, and the limitations are stated. The two remaining evidence decisions are now resolved from sources rather than waived.

**O-1 (provenance).** Both datasets are reconciled to official Singapore Department of Statistics tables adapted from Building and Construction Authority data: *Construction Material Market Prices, Monthly* (TS/M211251) and *Demand For Construction Materials, Monthly* (TS/M400901). Title, publisher, source agency, table identifiers, dataset URLs, citation, data.gov.sg Open Data Licence, per-series units, currency and source definitions are recorded in `data/metadata/RO1_data_provenance.json`. Identity is supported by matching official filenames, exact series labels, 1999-01 coverage and reproduction of the published 2020 values. The download timestamp was never captured and remains `null`; it is not inferred.

**O-2 (COVID flags).** The price table documents that May–July 2020 prices, except steel reinforcement bars in June–July 2020, were assumed unchanged from April 2020 because of the pandemic construction stoppage. The repository file reproduces this exactly in all 13 affected cells, and the steel June–July values vary as documented. The footnote, scope and affected cells are retained; no RO1 model consumes a COVID indicator, so no model-level flag or methodological change was introduced. The specification's "retained where the source indicates" requirement is met by retaining the source-defined anomaly, not by inventing a flag.

## 2. What was checked

| Area | Evidence examined |
|---|---|
| Audit of record | `docs/RO1_26C3I_Provenance_And_Temporal_Integrity_Audit_v1.0.md` (all 417 lines, re-read against the artifacts it cites) |
| Provenance manifest | `data/metadata/RO1_data_provenance.json`, re-verified against the files it hashes |
| Specification | `docs/RO1_26C3A_Probabilistic_Calibration_Specification_v1.0.md` §7–§10 (preregistered calibration protocol) |
| Repository prose | `README.md` Dataset A/B, `docs/CMIDO_FINAL_RESEARCH_MASTER_SPECIFICATION_v1.0.md`, `docs/CMIDO_EVIDENCE_CONCORDANCE.md`, `docs/CMIDO_LITERATURE_REVIEW_AND_NOVELTY.md`, `CMIDO_PUBLICATION_FREEZE/README.md`, `CMIDO_PUBLICATION_FREEZE/08_INDEX/KNOWN_LIMITATIONS.md`, manuscript §9.1 |
| Pipeline code | `18`, `19`, `20a`, `20`, `21`, `22`, `23`, `26c3h` under `experiments/RO1_forecasting/` |
| Frozen artifacts | `results/forecasting/**` and `CMIDO_PUBLICATION_FREEZE/03_TABLES/T1_RO1_validation_metrics.csv` |
| Duplicate script | `experiments/RO1_forecasting/15_probabilistic_statistical_baseline_BACKUP_2877.py` |
| Tests | `tests/construction/test_dashboard_10a7.py` |

Data integrity was re-established directly rather than taken from the audit: the four data files hash exactly as the manifest records.

| File | SHA-256 | Rows (data) |
|---|---|---|
| `data/raw/ConstructionMaterialMarketPricesMonthly.csv` | `00ee12e2…2c83` ✓ | wide, 5 series × 330 months |
| `data/raw/DemandForConstructionMaterialsMonthly.csv` | `6b0511f6…f770` ✓ | wide, 4 series × 329 months |
| `data/interim/RO1_price_long.csv` | `37e9c5ea…bb47` ✓ | 1650 |
| `data/interim/RO1_demand_long.csv` | `21aa8740…4509` ✓ | 1316 |

## 3. Issues closed by this task

| # | Issue | Action | Evidence |
|---|---|---|---|
| C-1 | Stale duplicate backup script | **Removed** after verifying it is byte-identical to the live script (both SHA-256 `8a6b3bf7…64a0`), is referenced by no artifact, test, manifest or loader, and is recoverable from Git history (it was tracked and clean at HEAD). No unique content existed to preserve. | `git status` shows the deletion; `docs/RO1_26C3I…Audit_v1.0.md` §9 item 6 annotated as resolved |
| C-2 | Audit statements that no re-execution had occurred | §9 items 5 and 6 updated to record the sandbox re-execution and the removal, with the limitation that remains (§6.3 below) | audit §9 |
| C-3 | README provenance overstatement | **Superseded 2026-12-07 (C-7).** The README now records the official SingStat/BCA sources and per-series units instead of saying provenance is unavailable | `README.md` Dataset A/B |
| C-4 | Reproducibility of the frozen chain | Verified by re-execution in an isolated sandbox: all eight steps exit 0 with their own assertions PASS, and 20 of 22 artifact CSVs match the frozen copies within 1e-9 with identical row/column counts and identical text fields (§6) | §6 tables |
| C-5 | Publication table integrity | `T1_RO1_validation_metrics.csv` recomputed from the rerun: all 13 shared numeric columns agree to ≤ 2.8 × 10⁻¹⁴ (float text formatting), 0 cells differ above 1e-9 | §6.2 |
| C-6 | Consistency of the "13/13" gate claim | Confirmed not an RO1 gate; RO1's gates are 6/6 (26C.3-B), 10/10 (26C.3-C), 10/10 (26C.3-D) and 26C.3-H PASS. No RO1 document claims 13/13 | audit §5 |
| C-7 | Official source provenance and COVID assumption | **Resolved 2026-12-07.** Both raw files matched to SingStat TS/M211251 and TS/M400901 (BCA-sourced); the 13 source-assumed 2020 price cells verified against the file; units corrected per series (ready-mixed concrete is per cubic metre) | `data/metadata/RO1_data_provenance.json`; `tests/construction/experiments/test_ro1_provenance.py` |

## 4. Decisions and resolution status

| # | Issue | Why it cannot be closed here | Required decision or source |
|---|---|---|---|
| O-1 | Source provenance: dataset title, publisher, source URL, licence, data dictionary, currency | **RESOLVED 2026-12-07.** Reconciled to SingStat TS/M211251 (prices) and TS/M400901 (demand), both sourced from BCA and published on data.gov.sg under the Open Data Licence. Per-series units and currency recorded. | `data/metadata/RO1_data_provenance.json`; official pages cited there. Extraction date remains `null` because it was never captured |
| O-2 | COVID-period data-quality flags | **RESOLVED 2026-12-07.** The price source defines the May–July 2020 assumption in a footnote; all 13 affected cells reproduce it, with the steel June–July exception. The anomaly is retained verbatim; no RO1 model consumes a COVID indicator and no flag was invented. | `RO1_data_provenance.json` `covid_flags` and `covid_requirement`; `test_ro1_provenance.py` |
| O-3 | Paired-bootstrap seed is process dependent | **RESOLVED 2026-12-07.** The seed now derives from `zlib.crc32(f"{dataset}|{series}".encode("utf-8")) % 10000`, preserving the full dataset–series key. Two runs under different `PYTHONHASHSEED` values produced byte-identical 26C.3-F outputs. Frozen (pre-correction) and deterministic runs differ in 59 of 216 p-values (max 0.0276) but in **zero** BH flags: both report 91 BH-significant cells and the primary h=3 result remains 6 better / 1 worse / 2 equal, 2/9 BH-significant. | Re-frozen 2026-12-07: the four `analysis_26c3f` files, their `CMIDO_PUBLICATION_FREEZE/04_RESULTS/...` copies and `08_INDEX/MANIFEST.sha256`. 26C.3-E, 26C.3-G, 26C.3-H and T1 were verified unchanged |
| O-4 | F-1 calibration scoping in manuscript prose | **RESOLVED 2026-12-07.** The manuscript §9.1 now states that calibration is origin-ordered: scores come from earlier forecast origins, but their targets may lie on or after the current origin; validation metrics therefore describe origin-ordered calibration, not calibration restricted to realised outcomes. No numbers changed. | Manuscript (freeze and deliverables copies), review copy and PDF rebuilt; package hashes updated |

## 5. Provenance status

The manifest is now a reconciled provenance record, not merely an inventory. Per dataset it records: official title, publisher, source agency, table identifier, table and dataset URLs, description, citation, Open Data Licence, extraction-date status, source description and definitions, per-series units, currency, file path and SHA-256, coverage, series names, derived interim file with hash and transform, continuity checks, and the COVID assumption.

Three points matter for readers.

1. **Units.** The pipeline's single labels (`price_dollars_per_tonne`, `demand_thousand_tonnes`) are authored by `01_eda_structural.py`. They are correct for cement, sand, granite and steel, but not for ready-mixed concrete, which is officially S$/cubic metre (price) and thousand cubic metres (demand). The authoritative per-series units are recorded in the manifest. No number or model depends on the label; metrics are computed within series.
2. **Extraction date.** The exact download timestamp was never recorded. The repository snapshot ends 2026-06 (price) and 2026-05 (demand), while the official pages were serving 2026-08 when checked on 2026-12-07. The manifest records this distinction and leaves `extraction_date` null rather than guessing.
3. **Status.** The manifest status is `RECONCILED_TO_OFFICIAL_SOURCE`. The earlier `PARTIAL_PROVENANCE` status was correct before the official references were supplied.

## 6. Reproducibility: fresh re-execution of the frozen chain

### 6.1 Method

The frozen artifacts were not touched. A sandbox copy was made at `%LOCALAPPDATA%\Temp\ro1_repro` (deleted after the run), containing `experiments/RO1_forecasting`, `src`, `tables`, `data`, `docs` and `results/forecasting`. The only edit to any script was the hardcoded project root: `Path(r"D:\CMIDO")` was rewritten to the sandbox path in the 12 of 28 scripts that contain it. No threshold, horizon, split boundary, seed constant, model configuration or evaluation rule was changed.

Environment: `environment/.venv/Scripts/python.exe`, Python 3.12.10, pandas 2.3.3, numpy 2.5.3, scikit-learn 1.9.0, SciPy 1.18.1, XGBoost 3.4.1, LightGBM 4.7.0, statsmodels 0.15.0.

### 6.2 Results

| Step | Outcome | Key figures | Wall time |
|---|---|---|---|
| 26C.3-B contract (`18`) | All assertions PASS, `FROZEN-READY` | 6 audit rows | 0.06 s |
| 26C.3-C calibration (`19`) | All assertions PASS | 666 validation rows, 666 prequential rows, 72 frozen parameter cells | 0.59 s |
| 26C.3-D-A test forecast generation (`20a`) | All assertions PASS | 666 rows, 9 frozen winners, no reselection, no test calibration | 0.00 min — resumed from `checkpoints_26c3d_test`; **no model was refit** |
| 26C.3-D test evaluation (`20`) | All assertions PASS | 666 test rows, 36 metric cells, parameters frozen from validation | 0.39 s |
| 26C.3-E descriptive analysis (`21`) | All assertions PASS | h=3: raw Winkler-80 337.099655 → CQR 319.948602, mean paired difference −17.151054 | — |
| 26C.3-F paired bootstrap (`22`) | All assertions PASS | h=3 Winkler-80: 6 better / 1 worse / 2 equal, 2/9 BH-significant (one improvement, one degradation) | ~3 min |
| 26C.3-G baseline comparison (`23`) | All assertions PASS | h=3: statistical 209.829957 vs ML-CQR 319.948602, change +110.118644; better 2/9, worse 7/9; coverage error 0.116402 vs 0.161905; width 183.730177 vs 142.552145 | — |
| 26C.3-H final integrity (`26c3h`) | PASS | 666 paired test rows, 666 validation rows, 666 test rows, 72 parameter cells, `model_training=false`, `model_selection=false`, `test_recalibration=false` | — |

Artifact comparison against the frozen copies (22 CSVs; numeric columns at 1e-9 tolerance, string columns compared exactly):

| Result | Count | Files |
|---|---|---|
| Identical | 20 | Contract audit, calibration scores, parameters, validation forecasts/metrics, validation audit, test forecasts/metrics, primary-h3 summary, test audit, all four 26C.3-E outputs, 26C.3-F aggregate, all four 26C.3-G outputs, 26C.2 test forecasts, 26C.3-H JSON |
| Differ | 2 | `RO1_step26c3f_paired_bootstrap_results.csv`, `RO1_step26c3f_primary_h3_winkler_results.csv` — p-values and bootstrap intervals only (§6.3) |

The publication table `T1_RO1_validation_metrics.csv` was rebuilt from the rerun: 36 rows match on `dataset`/`series`/`horizon`, and all 13 shared numeric columns agree, the largest absolute difference being 2.8 × 10⁻¹⁴, which is Excel/CSV decimal formatting rather than a computational difference.

### 6.3 The one reproducibility defect found — and its resolution

The original 26C.3-F seeded each bootstrap cell with

```python
seed = BOOTSTRAP_SEED + horizon * 100 + len(rows) + abs(hash((dataset, series))) % 10000
```

`hash()` on strings is salted by `PYTHONHASHSEED`, which Python randomises per process, so the resample stream changed between runs. The 2026-12-06 closure task demonstrated this with two consecutive sandbox runs (58–60 of 216 p-values differing and one marginal BH flag flipping).

**Correction applied 2026-12-07 (authorised).** The seed is now

```python
seed = BOOTSTRAP_SEED + horizon * 100 + metric_index + zlib.crc32(f"{dataset}|{series}".encode("utf-8")) % 10000
```

The full dataset–series key is hashed, so `RO1_PRICE|Cement` and `RO1_DEMAND|Cement` receive different offsets. Nothing else changed: same base seed, block length, 10,000 repetitions, empirical p-value and percentile-CI rules, and BH family definition.

Verification actually performed:

| Check | Result |
|---|---|
| Two full runs, `PYTHONHASHSEED=0` and `PYTHONHASHSEED=1` | 4/4 output files byte-identical |
| Stored p-values vs corrected run | 59 of 216 differ, maximum difference 0.0276 |
| BH flags | **0 flipped**; both frozen and corrected artifacts contain **91** BH-significant rows (97 raw p < 0.05) |
| Primary h=3 Winkler-80 | 6 better / 1 worse / 2 equal; 2/9 BH-significant, unchanged |
| Unaffected artifacts | 26C.3-E (5 files), 26C.3-G (4 files), 26C.3-H (2 files), T1 and validation metrics: SHA-256 unchanged |

The earlier report's statement that the BH count was "90 in both" runs was incorrect. The stored artifact contains 91, and the deterministic rerun also contains 91: the old one-flag difference was a property of a nondeterministic resample stream, not a reproducible effect. The corrected artifact is the evidence of record.

What is affected: only the stored p-values, bootstrap intervals and BH flags of 26C.3-F. Every point estimate, the 26C.3-G baseline comparison, the 26C.3-E descriptive result and the publication table are unchanged.

## 7. Calibration validity (finding F-1)

The implemented protocol is **origin-ordered prequential calibration**. For each series × horizon × interval, origins are sorted chronologically and the interval at origin `t` is calibrated on scores from strictly earlier forecast origins; the current row's own score is appended only after its interval is produced. This is not strict real-time calibration: the calibration scores' *targets* may fall on or after the current forecast origin. Measured on the stored validation artifacts, 630 of 666 validation rows (94.6%) draw on at least one score whose target is on or after the current origin, and under a strictly target-realised pool only 198 of 666 rows would reach the preregistered minimum n = 10 (zero at h = 12).

The test evaluation is unaffected: all validation targets end before the first test origin, so every frozen test parameter uses only targets realised before every test forecast.

This is already stated correctly in the audit (§4.5) and in the manifest's related-documents list; the audit is the authoritative description. Nothing in the repository now describes the validation calibration as strict real-time, "online" or restricted to realised outcomes. The preregistered specification (§7, `t_calibration < t_forecast < t_target`) was deliberately left unchanged: it is the protocol of record, and the deviation is a documented property of the implementation, not a licence to rewrite the protocol after the fact. Manuscript prose still needs the clarification once the freeze package is reopened (O-4).

## 8. Statistical baseline comparison

The comparison against conventional probabilistic statistical baselines (26C.3-G) is **descriptive and unfavourable to the ML-CQR method**. At the primary horizon h=3 the statistical baselines have the lower mean Winkler-80 (209.83 vs 319.95) and the lower mean 80% coverage error (0.116 vs 0.162); the ML-CQR intervals are narrower (142.55 vs 183.73) but under-cover. CQR is better on 2 of 9 series and worse on 7. The same direction holds at h=1, 6 and 12. No significance test exists for this comparison, and none is implied.

The within-family comparison (CQR versus the uncalibrated ML intervals) is a descriptive improvement of −17.15 mean Winkler-80 at h=3, with 2 of 9 series BH-significant: one improvement (`RO1_DEMAND/Granite`, BH p = 0.0198) and one degradation (`RO1_PRICE/Concreting Sand`, BH p ≈ 0.000). The two significant cells therefore do not both favour CQR. These two results must not be combined into a claim that calibrated ML forecasting improves on statistical baselines; the repository's frozen `KNOWN_LIMITATIONS.md` already forbids that claim, and this report repeats it because it is the single most likely place for an overstated summary to appear.

## 9. Documentation corrected in this task

| File | Change |
|---|---|
| `docs/RO1_26C3I_Provenance_And_Temporal_Integrity_Audit_v1.0.md` | §9 item 5: records that the chain was subsequently re-executed in a sandbox and reproduced, with a pointer to §6.3 here. §9 item 6: the duplicate-script limitation is marked resolved, with both hashes |
| `experiments/RO1_forecasting/15_probabilistic_statistical_baseline_BACKUP_2877.py` | Deleted (verified duplicate) |
| `README.md` | No change required — already corrected by the prior audit |
| `data/metadata/RO1_data_provenance.json` | Reconciled 2026-12-07 to the official SingStat/BCA sources; status is `RECONCILED_TO_OFFICIAL_SOURCE`, with per-series units, the 13 COVID-assumed cells and the requirement resolution recorded |

Not modified: `docs/RO1_26C3A…v1.0.md` (preregistered protocol), all frozen results under `results/forecasting/**`, the whole `CMIDO_PUBLICATION_FREEZE/` package, RO2, RO3, EVM, the dashboard, project data and tests. No Git commit, reset or checkout was performed.

## 10. Tests and runs performed

| Activity | Result |
|---|---|
| `tests/construction/test_dashboard_10a7.py` (RO1 dashboard surface) | 37 passed in 13.22 s |
| Steps 18, 19, 20a, 20, 21, 22, 23, 26c3h in sandbox | 8/8 exit 0, all built-in assertions PASS (see §6.2) |
| Frozen-vs-rerun artifact comparison | 22 files compared; 20 identical, 2 differing only in bootstrap p-values/intervals |
| T1 publication table reconciliation | 36/36 rows; max numeric difference 2.8e-14 |
| Data hashes | 4/4 match `RO1_data_provenance.json` |
| Duplicate-script identity | `diff` clean, SHA-256 equal |
| Seed determinism (2026-12-07) | 4 tests pass; full 26C.3-F runs under two `PYTHONHASHSEED` values are byte-identical |
| Re-freeze integrity (2026-12-07) | `sha256sum -c MANIFEST.sha256`: 494/494 entries OK |

The experiment scripts have no unit tests in the suite; the RO1 coverage is artifact-level (the audit's re-derivations plus this re-execution). That remains a structural limitation of the project, not of this task.

## 11. Decisions required

1. ~~Supply or waive source provenance (O-1).~~ **Resolved 2026-12-07**: official SingStat/BCA tables identified and recorded with licence, per-series units, currency and source definitions. The extraction date was never captured and remains `null`.
2. ~~Disposition of the COVID data-quality flag requirement (O-2).~~ **Resolved 2026-12-07**: the source-defined May–July 2020 assumption is documented and all 13 affected cells verified; no model consumes a COVID indicator.
3. ~~Authorise or decline the deterministic-seed fix (O-3).~~ **Resolved 2026-12-07**: the stable CRC32 seed is applied, outputs are deterministic across processes and 26C.3-F is re-frozen.
4. ~~Manuscript calibration wording (O-4).~~ **Resolved 2026-12-07**: §9.1 now carries the F-1 scoping sentence.
5. ~~Acceptance of the verdict below, or its reclassification once O-1 is resolved.~~ **Resolved 2026-12-07**: the verdict is `CLOSED`.

## 12. Verdict, restated

`CLOSED`

All four decisions are resolved. O-1 is resolved by matching both datasets to official SingStat/BCA tables and recording the licence, units, currency and source definitions; only the never-captured extraction timestamp remains `null`, explicitly and without inference. O-2 is resolved by documenting the source's own May–July 2020 assumption and verifying all 13 affected cells; no model-level COVID flag is required by the specification and none was added. O-3 (deterministic seed) and O-4 (manuscript scoping) remain resolved and re-frozen.

The analysis is complete and reproducible: the frozen chain re-executes to the same numbers, the corrected 26C.3-F is byte-identical across processes, 26C.3-E/G/H and T1 are unchanged, the calibration protocol is described as origin-ordered prequential, and the baseline comparison remains descriptive and unfavourable. No numeric output changed in this reconciliation. The only non-evidentiary item is repository hygiene: the RO1 deliverables remain uncommitted because no Git state-changing operation was authorised.
