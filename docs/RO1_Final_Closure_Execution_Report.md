# RO1 — Final Closure Execution Report

**Date:** 2026-12-07.
**Scope:** RO1 only (`RO1_PRICE`, `RO1_DEMAND`). No RO2, RO3, EVM, Resilience, Mobile or Sustainability work was performed.
**Starting point:** `docs/RO1_Closure_and_Final_Evidence_Report.md`, `docs/RO1_Final_Closure_Readiness_v1.0.md`.
**Verdict:** `CLOSED` — O-1 and O-2 are resolved by official source evidence (2026-12-07), and O-3/O-4 were resolved by the prior execution. No waiver was used.

---

## 1. Decisions resolved in this task

| ID | Decision | Outcome | Evidence |
|---|---|---|---|
| O-3 | Deterministic seed correction | **Resolved (authorised).** `abs(hash((dataset, series)))` was replaced by a CRC32 over the complete `dataset|series` key. 26C.3-F was regenerated and re-frozen | Seed tests pass; two full runs under different `PYTHONHASHSEED` values are byte-identical; manifest 494/494 OK |
| O-4 | Manuscript calibration wording | **Resolved.** §9.1 now states origin-ordered (prequential) calibration and that score targets may lie on or after the current origin; test evaluation is unaffected | Manuscript (freeze + deliverables), review copy, PDFs and hashes updated |
| O-1 | Source provenance | **Resolved 2026-12-07.** Matched to SingStat TS/M211251 (prices) and TS/M400901 (demand), sourced from BCA, published on data.gov.sg under the Open Data Licence. Title, publisher, URLs, citation, per-series units, currency and source definitions recorded | `data/metadata/RO1_data_provenance.json`; `test_ro1_provenance.py`; extraction date remains `null` because it was never recorded |
| O-2 | COVID-period data-quality flags | **Resolved 2026-12-07.** The price source defines the May–July 2020 assumption in a footnote; all 13 affected cells match, including the steel June–July exception. The anomaly is retained verbatim; no model consumes a COVID indicator and no flag was invented | Manifest `covid_flags` + `covid_requirement`; verification test; no master-specification waiver needed |

The task authorised O-3 specifically. It did not authorise inventing provenance, flags, or a waiver.

---

## 2. Seed correction and regeneration

### 2.1 Code change

`experiments/RO1_forecasting/22_cqr_paired_statistical_evaluation.py`:

```python
def cell_seed_offset(dataset, series):
    key = f"{dataset}|{series}".encode("utf-8")
    return zlib.crc32(key) % 10000
```

The seed formula, base seed (`26306`), block length (`max(2, horizon)`), 10,000 repetitions, empirical p-value rule, percentile CI and BH family definition are unchanged. Hashing the full key keeps `RO1_PRICE|Cement` and `RO1_DEMAND|Cement` distinct.

### 2.2 Determinism evidence

| Check | Result |
|---|---|
| `PYTHONHASHSEED=0` full run vs `PYTHONHASHSEED=1` full run | **4/4 files byte-identical** |
| Seed offsets across `PYTHONHASHSEED` 0 / 1 / 12345 / random | Identical |
| Cross-dataset distinction (`RO1_PRICE|Cement` vs `RO1_DEMAND|Cement`) | Different offsets |
| Script's own built-in assertions | PASS on both runs |

### 2.3 Regenerated outputs

Only the 26C.3-F files were regenerated, in `results/forecasting/probabilistic_calibration/analysis_26c3f/` and copied to `CMIDO_PUBLICATION_FREEZE/04_RESULTS/RO1/probabilistic_calibration/analysis_26c3f/`:

| File | SHA-256 |
|---|---|
| `RO1_step26c3f_paired_bootstrap_results.csv` | `0c2453c33c67af498cbfdacd9fa15820dd1f31fed33ffc8f093bebe8431aedfd` |
| `RO1_step26c3f_primary_h3_winkler_results.csv` | `6032b47b6176022d3a7f9a98b61348a86588d33c12814df88386ea39af3bfa13` |
| `RO1_step26c3f_primary_h3_aggregate.csv` | `87a23d8eee06547bf9797f328d9724918c52fd06d7e7b3a406d843fa3088e12e` |
| `RO1_step26c3f_statistical_report.txt` | `344b3fd74f731af13ae51979ac2b5727cc3ed34dd9325e63ea4a0c9a1dba61a5` |

The aggregate and report hashes are unchanged from the frozen versions because their contents did not change.

---

## 3. Final statistical results

### 3.1 Frozen vs deterministic (26C.3-F, 216 inferential cells)

| Quantity | Frozen (salted) | Deterministic |
|---|---|---|
| P-values differing | — | 59 of 216 changed, max absolute difference 0.0276 |
| BH-significant cells | **91** | **91** |
| BH flags flipped | — | **0** |
| Raw p < 0.05 | 97 | 97 |

The previous closure report's "90 in both" was incorrect, and its predicted "91 → 90" change did **not** reproduce: the old one-flag difference came from the deleted nondeterministic resample stream. The deterministic artifact is the evidence of record.

### 3.2 Primary h=3, 80% Winkler

| Quantity | Value |
|---|---|
| Mean raw ML Winkler-80 | 337.099655 |
| Mean CQR Winkler-80 | 319.948602 |
| Mean paired difference (CQR − raw) | −17.151054 |
| Median paired difference | −4.698794 |
| CQR better / worse / equal | 6 / 1 / 2 |
| BH-significant | 2/9 — **one improvement**: `RO1_DEMAND/Granite` (Δ −96.655469, BH p 0.0198); **one degradation**: `RO1_PRICE/Concreting Sand` (Δ +4.723888, BH p ≈ 0.000) |

### 3.3 Unaffected comparisons

- 26C.3-G statistical baselines (h=3): statistical 209.829957 vs ML-CQR 319.948602, mean Δ +110.118644 (CQR worse), 2 better / 7 worse, coverage error 0.116402 vs 0.161905, width 183.730177 vs 142.552145. Descriptive only; no significance test exists.
- 26C.3-E point estimates and verdict: unchanged.
- T1 publication table: unchanged, SHA-256 `053804db…ae7e`.
- Calibration F-1: 630/666 validation rows with target look-ahead; 198/666 eligible under a strict realised-target pool (h=12 zero); test evaluation unaffected.

No claim of CQR superiority over statistical baselines is made; the baseline comparison is unfavourable and descriptive. No strict real-time calibration claim is made.

---

## 4. Files changed

### Code and tests
- `experiments/RO1_forecasting/22_cqr_paired_statistical_evaluation.py` — deterministic seed helper; seed call replaced.
- `tests/construction/experiments/test_ro1_seed_determinism.py` — new cross-process determinism and dataset-distinction tests.

### Regenerated artifacts
- Four `analysis_26c3f` files and their four freeze copies (listed in §2.3).

### Documentation
- `docs/RO1_Closure_and_Final_Evidence_Report.md` — O-3/O-4 resolved, deterministic results, 91 corrected, significance direction, verdict updated.
- `docs/RO1_Final_Closure_Readiness_v1.0.md` — post-execution status appended.
- `docs/RO1_26C3I_Provenance_And_Temporal_Integrity_Audit_v1.0.md` — significance direction, seed-resolution closure note.
- `data/metadata/RO1_data_provenance.json` — reconciled official SingStat/BCA provenance, per-series units, 13 source-assumed price cells and the COVID requirement resolution.
- `tests/construction/experiments/test_ro1_provenance.py` — five focused provenance/COVID checks.
- `README.md` Dataset A/B and the freeze disclosure documents — official source and unit statements.
- Both manuscript copies — official source, per-series units and the source-defined 2020 assumption.
- `CMIDO_PUBLICATION_FREEZE/08_INDEX/KNOWN_LIMITATIONS.md` — direction of the two significant cells; deterministic seed and 91-cell counts.
- `CMIDO_PUBLICATION_FREEZE/06_REPRODUCIBILITY/REPRODUCIBILITY.md` — corrected seed statement.
- `CMIDO_PUBLICATION_FREEZE/README.md` — RO1 deterministic-seed and count summary.
- `CMIDO_PUBLICATION_FREEZE/01_MANUSCRIPT/CMIDO_DRAFT_MANUSCRIPT.md` and `deliverables/CMIDO_FINAL_RESEARCH_PACKAGE/01_MANUSCRIPT/CMIDO_DRAFT_MANUSCRIPT.md` — F-1 scoping paragraph and deterministic-seed sentence.
- `CMIDO_PUBLICATION_FREEZE/07_SUPPLEMENTARY/CMIDO_DRAFT_MANUSCRIPT_REVIEW_COPY.md` — origin-ordered calibration note and paired-statistical artifact pointer.
- `README.md` — pointer to this report.
- `CMIDO_PUBLICATION_FREEZE/08_INDEX/MANIFEST.sha256` — hashes updated for all changed freeze files (LF-normalised).
- `results/CMIDO_FINAL_PACKAGE_MANIFEST.json` — manuscript PDF size/hash/page-count updated.

### Rebuilt
- `deliverables/CMIDO_FINAL_RESEARCH_PACKAGE/04_PDF/CMIDO_PUBLICATION_MANUSCRIPT_DRAFT_V1.pdf`.
- `CMIDO_PUBLICATION_FREEZE/01_MANUSCRIPT/CMIDO_PUBLICATION_MANUSCRIPT_DRAFT_V1.pdf` (from the freeze Markdown).

No RO2, RO3, EVM, dashboard, Mobility or Sustainability file was touched. No Git commit, staging, reset, checkout or cleanup was performed.

---

## 5. Checks actually run

| Check | Result |
|---|---|
| `pytest tests/construction/experiments/test_ro1_seed_determinism.py -q` | 4 passed |
| 26C.3-F full run, `PYTHONHASHSEED=0` | exit 0, all internal assertions PASS |
| 26C.3-F full run, `PYTHONHASHSEED=1` | exit 0, all internal assertions PASS; 4/4 outputs byte-identical |
| Unaffected-artifact hash comparison (26C.3-E, 26C.3-G, 26C.3-H, T1, validation metrics) | all unchanged |
| `sha256sum -c CMIDO_PUBLICATION_FREEZE/08_INDEX/MANIFEST.sha256` | 494/494 OK, 0 failed |
| RO1 dashboard surface (`tests/construction/test_dashboard_10a7.py`) | passed |
| Manuscript PDF regression (`tests/optimization/test_manuscript_pdf.py`) | passed |
| Combined focused run after reconciliation | **52 passed** (provenance 5 + seed 4 + dashboard 37 + PDF 6) |
| Provenance/COVID tests (`test_ro1_provenance.py`) | 5 passed |
| Full `tests/construction` after reconciliation | 1,157 passed |
| Publication-freeze manifest | 494/494 OK after re-freeze |

This report is updated only from commands actually executed; the final message records the completed test outcomes.

---

## 6. O-1 resolution — official provenance reconciliation

| Field | RO1_PRICE | RO1_DEMAND |
|---|---|---|
| Official title | Construction Material Market Prices, Monthly | Demand For Construction Materials, Monthly |
| Publisher | Singapore Department of Statistics (SingStat) | Singapore Department of Statistics (SingStat) |
| Source agency | Building and Construction Authority (BCA) | Building and Construction Authority (BCA) |
| Table identifier | TS/M211251 | TS/M400901 |
| Dataset page | `https://data.gov.sg/datasets/d_29f7b431ad79f61f19a731a6a86b0247/view` | `https://data.gov.sg/datasets/d_ba3c493ad160125ce347d5572712f14f/view` |
| Licence | Open Data Licence (data.gov.sg) | Open Data Licence (data.gov.sg) |
| Units | S$/tonne; ready-mixed concrete S$/cubic metre | thousand tonnes; ready-mixed concrete thousand cubic metres |
| Extraction date | not recorded; `null` | not recorded; `null` |

Identity was accepted only where the evidence supported it: the repository filenames are identical to the official CSV filenames, all nine series labels match exactly, coverage begins 1999-01 with the expected monthly column count, and the 2020 values reproduce the official published history. The snapshot is an earlier vintage (ends 2026-06/2026-05) than the page observed on 2026-12-07 (through 2026-08); it is therefore not described as the current release. No DOI exists for either dataset. The exact download timestamp was never captured and is left `null` rather than inferred from file mtime.

## 7. O-2 resolution — source-defined COVID anomaly

The official price table states:

> In view of the lack of business transactions for construction materials due to a stoppage/slowdown of most construction activities on the back of the Covid-19 fallout, the construction material market prices in May-July 2020 (except for steel reinforcement bars in June-July 2020) are assumed unchanged from those of April 2020.

The repository file matches this exactly. Thirteen cells are source-assumed unchanged (May–July for cement, concreting sand, granite and ready-mixed concrete; May only for steel), and every one equals its April 2020 value. Steel June 2020 (716.5) and July 2020 (718.4) differ from May (716.3), matching the documented exception.

No RO1 model, feature, split, calibration rule, metric or test consumes a COVID indicator. The two descriptive windows in `02`/`03` are diagnostics that do not feed steps 16–26. The master specification requires flags to be **retained** where the source indicates unchanged/assumed prices; the source indicates this in a footnote, not a per-observation column. The footnote, scope and all 13 cells are retained in the provenance manifest. No generic flag, model feature or methodological change was introduced, and no waiver was needed.

## 8. Final verdict

`CLOSED`

O-1 and O-2 are resolved from official source evidence and direct verification of the repository data. O-3 and O-4 remain resolved from the prior execution. No forecast, split, calibration, statistical setting, seed, result artifact or frozen table was changed by this reconciliation. The only unresolved item is repository hygiene: the RO1 deliverables remain uncommitted because no Git state-changing operation was authorised.
