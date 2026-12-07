# RO1 Step 26C.3-I — Data Provenance, Temporal Integrity and Reporting Audit (v1.0)

**Scope:** RO1 forecasting and conformal prediction pipeline only (`RO1_PRICE`, `RO1_DEMAND`).
**Date:** 2026-12-05.
**Status:** audit complete; no code or result artifacts were modified. Two documentation gaps
were corrected (README provenance claim, new provenance manifest) and two reporting caveats
are recorded below.

This audit re-derived counts and temporal properties from the stored artifacts rather than
from documentation. Every number below was reproduced from the files named in §2.

---

## 1. Pipeline execution path (source data → reported RO1 tables)

```
data/raw/ConstructionMaterialMarketPricesMonthly.csv   (wide, 5 series × 330 months)
data/raw/DemandForConstructionMaterialsMonthly.csv     (wide, 4 series × 329 months)
        │  01_eda_structural.py            wide→long, unit labels assigned here
        ▼
data/interim/RO1_price_long.csv  (1650 rows)
data/interim/RO1_demand_long.csv (1316 rows)
        │  01b_eda_alignment.py            explicit material mapping table
        │  02_temporal_stationarity.py     descriptive diagnostics (COVID regime, stationarity)
        │  03_structural_breaks.py         descriptive diagnostics (structural breaks)
        │  04_rolling_origin_engine.py     task generation + audit (60-month minimum training)
        ▼
experiments/RO1_forecasting/14–15  probabilistic statistical baselines (ETS / SARIMA)
        │     26b1 forecasts, validation metrics, validation-only selection at h=3
        │  16_probabilistic_ml_specification.py   freezes 9 series, h∈{1,3,6,12}, primary h=3,
        │                                         quantiles, splits, minimum calibration n
        │  17_probabilistic_ml_development.py     expanding-window training per origin,
        │                                         16 leakage-safe features, 6 candidate configs,
        │                                         selection at h=3 on validation pinball
        │  18_probabilistic_calibration_contract.py  asserts counts, winners, source hashes
        │  19_probabilistic_cqr_calibration.py     prequential CQR on validation
        │                                         → 72 frozen series×horizon×interval cells
        │  20a_frozen_ml_test_forecast_generation.py  frozen winners on untouched test
        │  20_probabilistic_cqr_test_evaluation.py    frozen parameters applied to test
        │  21_cqr_test_result_analysis.py          descriptive CQR-vs-raw analysis
        │  22_cqr_paired_statistical_evaluation.py block-bootstrap + BH (CQR vs raw ML)
        │  23_final_probabilistic_comparison.py    descriptive CQR vs selected statistical baseline
        ▼
results/forecasting/probabilistic_calibration/RO1_step26c3_validation_metrics.csv
   → results/8Q_publication_artifacts/T1_RO1_validation_metrics.csv (36 rows)
results/forecasting/final_probabilistic_comparison/RO1_step26c3g_*.csv
results/forecasting/final_probabilistic_comparison/RO1_step26c3h_final_integrity_audit.json
```

Notes on the path actually exercised:

- Steps 16–26 do **not** read the diagnostic tables produced by 02/03; those tables are
  descriptive and do not feed model specification, selection or calibration.
- Both forecast families are selected on validation at h=3 and then applied to all horizons:
  ML winners (`26c2_model_selection.csv`, 9 rows, `horizon = 3`, `split = validation`) and
  statistical baselines (`26b1_selected_probabilistic_baselines.csv`, 9 rows,
  `primary_horizon = 3`, `selection_basis = Validation mean pinball`). Selection is therefore
  symmetric across families and never uses test data.

---

## 2. Files inspected

Source data and manifests

- `data/raw/ConstructionMaterialMarketPricesMonthly.csv`
- `data/raw/DemandForConstructionMaterialsMonthly.csv`
- `data/interim/RO1_price_long.csv`, `data/interim/RO1_demand_long.csv`
- `data/metadata/` (was empty; manifest added by this audit)

Code

- `src/evaluation/rolling_origin.py` — data contract, monthly continuity, evaluation window,
  `generate_forecast_tasks`, `audit_tasks`
- `experiments/RO1_forecasting/01_eda_structural.py`, `01b_eda_alignment.py`,
  `02_temporal_stationarity.py`, `03_structural_breaks.py`, `04_rolling_origin_engine.py`
- `15_probabilistic_statistical_baseline.py`, `16_probabilistic_ml_specification.py`,
  `17_probabilistic_ml_development.py`, `18_probabilistic_calibration_contract.py`,
  `19_probabilistic_cqr_calibration.py`, `20a_frozen_ml_test_forecast_generation.py`,
  `20_probabilistic_cqr_test_evaluation.py`, `21_cqr_test_result_analysis.py`,
  `22_cqr_paired_statistical_evaluation.py`, `23_final_probabilistic_comparison.py`,
  `26c3h_ro1_final_integrity_audit.py`

Artifacts

- `results/forecasting/probabilistic_ml/RO1_step26c2_{validation,test}_forecasts.csv`,
  `RO1_step26c2_model_selection.csv`, `RO1_step26c2_quantile_crossing_audit.csv`
- `results/forecasting/probabilistic_calibration/RO1_step26c3_*.csv|json|txt`
  (validation/test forecasts, metrics, scores, parameters, contract, audits, run summaries)
- `results/forecasting/probabilistic_calibration/analysis_26c3e/*`, `analysis_26c3f/*`
- `results/forecasting/probabilistic_statistical/RO1_step26b1_*`
- `results/forecasting/final_probabilistic_comparison/RO1_step26c3g_*`, `RO1_step26c3h_*`
- `results/8Q_publication_artifacts/T1_RO1_validation_metrics.csv`
- `docs/RO1_26C3A_Probabilistic_Calibration_Specification_v1.0.md`,
  `docs/CMIDO_FINAL_RESEARCH_MASTER_SPECIFICATION_v1.0.md`, `README.md`

---

## 3. Verified source-data provenance

| Property | RO1_PRICE | RO1_DEMAND |
|---|---|---|
| Raw file | `data/raw/ConstructionMaterialMarketPricesMonthly.csv` | `data/raw/DemandForConstructionMaterialsMonthly.csv` |
| SHA-256 | `00ee12e2…2c83` | `6b0511f6…f770` |
| Layout | wide, `YYYYMon` columns newest-first | wide, `YYYYMon` columns newest-first |
| Coverage | 1999-01 → 2026-06 (330 months/series) | 1999-01 → 2026-05 (329 months/series) |
| Series | 5 | 4 |
| Missing/duplicate cells | 0 / 0 | 0 / 0 |
| Interim file | `RO1_price_long.csv` (1650 rows, `37e9c5ea…`) | `RO1_demand_long.csv` (1316 rows, `21aa8740…`) |
| Frequency | monthly | monthly |
| Units | per series: S$/tonne (cement, sand, granite, steel); S$/cubic metre (ready-mixed concrete) | per series: thousand tonnes (cement, granite, steel); thousand cubic metres (ready-mixed concrete) |

Verified transformations:

- `01_eda_structural.py` melts wide→long, parses `%Y%b`, coerces to numeric, sorts by
  series/date. Spot checks confirm raw and long values are identical (e.g. price Cement
  2026-06 = 124.15; demand Cement 1999-01).
- Every series is monthly-continuous over its observed span; no imputation, interpolation or
  gap filling is used anywhere in RO1. `validate_forecasting_data` rejects missing,
  non-numeric, non-positive and duplicate series-month values.
- Material mapping is explicit and auditable: `tables/RO1_material_series_mapping.csv`
  (01b) and `SERIES_NORMALIZATION` (17). Canonical pairs:
  Cement, Granite, Ready Mixed Concrete, Steel Reinforcement Bars (price + demand);
  Concreting Sand (price only). Result: 9 evaluated series.
- Units are **pipeline-authored labels**, not source metadata. The raw files contain no unit,
  currency or flag columns.

### 3.1 Official source reconciliation (2026-12-07)

The earlier audit correctly recorded that the repository itself contained no source metadata.
Official Singapore references have since been supplied and the datasets reconciled:

| Property | RO1_PRICE | RO1_DEMAND |
|---|---|---|
| Official title | Construction Material Market Prices, Monthly | Demand For Construction Materials, Monthly |
| Publisher | Singapore Department of Statistics (SingStat) | Singapore Department of Statistics (SingStat) |
| Source agency | Building and Construction Authority (BCA) | Building and Construction Authority (BCA) |
| Table identifier | TS/M211251 | TS/M400901 |
| Dataset page | `data.gov.sg/datasets/d_29f7b431ad79f61f19a731a6a86b0247/view` | `data.gov.sg/datasets/d_ba3c493ad160125ce347d5572712f14f/view` |
| Licence | data.gov.sg Open Data Licence | data.gov.sg Open Data Licence |
| Units | S$/tonne, except ready-mixed concrete S$/cubic metre | thousand tonnes, except ready-mixed concrete thousand cubic metres |
| Extraction date | not recorded; remains `null` | not recorded; remains `null` |

Identity evidence: each repository filename is identical to the official data.gov.sg CSV
filename; all series labels match exactly; both tables start in 1999-01; and the April–July
2020 values reproduce the official history, including the steel June–July exception. The
snapshot ends 2026-06 (price) / 2026-05 (demand), whereas the official page served data through
2026-08 when checked on 2026-12-07, so the files are an earlier monthly vintage. The download
timestamp was never captured and is not inferred. Full fields are in
`data/metadata/RO1_data_provenance.json`.

### 3.2 COVID-related assumptions — resolved by the source

The official price table states: "In view of the lack of business transactions for construction
materials due to a stoppage/slowdown of most construction activities on the back of the Covid-19
fallout, the construction material market prices in May-July 2020 (except for steel reinforcement
bars in June-July 2020) are assumed unchanged from those of April 2020."

- The repository file reproduces this exactly: all 13 affected cells (May–July for cement, sand,
  granite and ready-mixed concrete; May only for steel) equal their April 2020 value, while steel
  June (716.5) and July (718.4) differ, matching the documented exception.
- No COVID flag, dummy or regime indicator enters any RO1 model, calibration or metric.
  `02`/`03` use date windows for descriptive diagnostics only and do not feed steps 16–26.
- The master specification requires flags to be "retained where the source indicates
  unchanged/assumed prices". The source indicates the assumption in a footnote, not a
  per-observation column, so there is no published flag to copy. The footnote, its scope and all
  13 cells are retained in the provenance manifest. No generic flag or model feature was added.
- Demand has no unchanged/assumed-value footnote and no consecutive equal values.

---

## 4. Temporal integrity

### 4.1 Meaning of the `Horizon` field

`Horizon` is an **integer number of calendar months ahead**. For every one of the 2,664 stored
forecast rows (666 validation + 666 test in 26C.2, and the same in 26C.3):

```
target_date == forecast_origin + pd.DateOffset(months=horizon)
```

This was verified row-by-row for all four forecast tables, not sampled. Because the series are
monthly, "months ahead" and "forecast steps" coincide here; the field is not a row index,
quantile index or stride.

### 4.2 Split boundaries and target-based membership

Membership is determined by **target date**, not origin date
(`src/evaluation/rolling_origin.py`; enforced again in 17 and 19).

| Dataset | Validation window | Test window |
|---|---|---|
| RO1_PRICE | 2022-07 → 2024-06 | 2024-07 → 2026-06 |
| RO1_DEMAND | 2022-06 → 2024-05 | 2024-06 → 2026-05 |

Observed target spans exactly match these windows (price validation targets 2022-08→2024-06,
price test targets 2024-08→2026-06; demand one month earlier in each case). Every stored
target exists in the interim data; no target extends past the dataset endpoint.

Because membership is target-based, the number of usable origins per cell is smaller than the
24-month window:

| Horizon | origins per series | validation rows | test rows |
|---|---|---|---|
| 1 | 23 | 9 × 23 = 207 | 207 |
| 3 | 21 | 9 × 21 = 189 | 189 |
| 6 | 18 | 9 × 18 = 162 | 162 |
| 12 | 12 | 9 × 12 = 108 | 108 |
| **Total** | | **666** | **666** |

### 4.3 Training-data rule (no look-ahead in features or targets)

At origin `t`, models are trained only on rows with `target_date <= t` and `origin < t`
(`train_predict_at_origin` in 17 and 20a). Features use values only through `t-1`
(`lag_*`, rolling statistics on `shift(1)`, changes on `shift(1)`). The only target-date
information used is the target **calendar month/quarter**, which is known in advance.
Minimum history is 60 training rows; all origins satisfy it. For all 1,332 26C.2 validation
and test rows, the training-set size (`train_rows`) and the eligibility rule were re-derived
from the interim data: `train_rows` equals the number of post-feature-warmup rows with
`target_date <= origin`, and no training row has a target after its origin (0 mismatches).

### 4.4 Calibration procedure

- Method: CQR on the 50% (q25–q75, α=0.50) and 80% (q10–q90, α=0.20) intervals.
- Validation: per series×horizon, origins sorted chronologically; at origin `t` the pool is
  the scores of **earlier forecast origins only**. The current row's own score is appended
  only after its interval is produced, so a forecast never calibrates itself.
- Minimum pool size 10; earlier rows are explicitly marked `calibration_available_* = False`.
- Reproduced independently: for all 666 validation rows, `calibration_n` equals the number of
  strictly earlier origins in the cell, and the stored rank/adjustment equals
  `ceil((n+1)(1-α))`-th smallest earlier score. Zero mismatches.
- Frozen parameters: 72 cells (9 series × 4 horizons × 2 intervals), all
  `FROZEN_FROM_VALIDATION`, `calibration_n` = 23/21/18/12 by horizon.
- Test: all 666 test rows use `calibration_source = VALIDATION_ONLY`,
  `test_recalibration = False`, and adjustments identical to the frozen parameters; calibrated
  bounds equal raw bounds ± the frozen adjustment. Zero mismatches. Test actuals and origins
  were never used to refit, reselect or recalibrate anything.

### 4.5 Finding F-1 — validation "prequential" pool includes targets not yet realised

The 26C.3-A specification states the calibration information must satisfy

```
t_calibration < t_forecast < t_target
```

and "no future observation may influence an earlier interval". The implementation satisfies
this in **origin** order (each score comes from an earlier forecast origin), but the
corresponding targets may lie **after** the current forecast origin. Measured on the stored
validation artifacts:

- 630 of 666 validation rows (94.6%) draw on at least one calibration score whose target date
  is on or after the current forecast origin.
- Maximum number of such scores in one pool: 11 (11 months of target look-ahead, h=12 cells).
- Under a strict target-realised pool (`target_date < forecast_origin`), only 198 of 666 rows
  reach the pre-registered minimum n=10: h=1 108 rows, h=3 72, h=6 18, **h=12 zero**.
- On the 198 rows where both rules are eligible: 80% coverage 0.833 (published) vs 0.818
  (strict), mean Winkler-80 176.9 vs 178.5, mean interval width 142.9 vs 143.6.

Impact assessment:

- The **test evaluation is unaffected**. All validation targets end 2024-06 (price) / 2024-05
  (demand), before the first test origin (2024-07 / 2024-06), so every frozen test parameter
  uses only targets realised before every test forecast. The test-set ranking and the
  CQR-vs-baseline conclusions in §6 are not affected by F-1.
- The **validation prequential metrics** (the columns carried into the publication table
  `T1_RO1_validation_metrics.csv`) are affected in interpretation: they measure
  origin-ordered prequential calibration, not calibration restricted to already-observed
  outcomes.
- **No correction was applied.** Enforcing the literal inequality would leave h=12 with no
  eligible rows at all (target-realised n never reaches 10 within the frozen 24-month
  validation window), would break the pre-registered 666-row / 72-cell contract, and would
  change the frozen parameters consumed downstream. The origin-ordered rule is the only one
  consistent with the frozen design, so the defensible action is to scope the claim, not to
  re-run with a different rule. This audit recommends that any manuscript text describing
  validation calibration say "origin-ordered (prequential) calibration" rather than
  "calibration using only past observations".

---

## 5. Reproduced counts and gate results

All counts were derived from artifacts, independently of documentation.

| Claim | Verified value | Source |
|---|---|---|
| Evaluated series | 9 (5 price + 4 demand) | 26C.2/26C.3 forecasts |
| Horizons | 1, 3, 6, 12 | all forecast files |
| Primary horizon | 3 (frozen in 26C.1/26C.3-A before test) | spec, contract JSON |
| Validation forecast records | 666 | `RO1_step26c3_validation_forecasts.csv` |
| Test forecast records | 666 | `RO1_step26c3_test_forecasts.csv` |
| Metric cells | 36 per split (9 series × 4 horizons) | validation/test metrics |
| CQR parameter cells | 72 (9 × 4 × 2 intervals) | calibration parameters |
| Paired test observations | 666 | `RO1_step26c3g_paired_observation_data.csv` |
| Min training history | 60 rows, satisfied at every origin | 17 / 26C.2 audit |

Gate results (actual statuses):

- 26C.3-B contract audit: **6/6 PASS** (`RO1_step26c3_contract_audit.csv`).
- 26C.3-C validation audit: **10/10 PASS** (`RO1_step26c3_audit.csv`).
- 26C.3-D test audit: **10/10 PASS** (`RO1_step26c3_test_audit.csv`).
- 26C.3-H final integrity audit: **status PASS**, with `final_paired_test_rows = 666`,
  `cqr_validation_rows = 666`, `cqr_test_rows = 666`, `cqr_parameter_cells = 72`,
  `model_training = false`, `model_selection = false`, `test_recalibration = false`.

**The reported "13/13 PASS" is not an RO1 gate.** It is the 8N integrated-evidence gate
(`CMIDO_PUBLICATION_FREEZE/04_RESULTS/RO3/ablation/8M_gate/CMIDO_8M_GATE_AUDIT.csv`,
row `common_evaluation_audit_all_pass,True,13/13`; also cited in
`EVIDENCE_AUDIT_INDEX.md`, `progress_message.md`, `REGISTRY_GAPS.md`). RO1's own gates are
the 10/10, 10/10 and 6/6 audits plus the 26C.3-H PASS above. No RO1 artifact contains a
13-check gate.

---

## 6. Statistical reporting

### 6.1 CQR vs its own raw ML intervals (26C.3-E/F, test set, h=3, 80% Winkler)

| Quantity | Value |
|---|---|
| Mean raw ML Winkler-80 | 337.10 |
| Mean CQR Winkler-80 | 319.95 |
| Mean paired difference (CQR − raw) | −17.15 |
| Median paired difference | −4.70 |
| Series where CQR better / worse / equal | 6 / 1 / 2 |
| Raw p < 0.05 | 2/9 |
| BH-adjusted p < 0.05 | 2/9 |

The two significant cells are one improvement (`RO1_DEMAND/Granite`, BH p = 0.0198) and one degradation (`RO1_PRICE/Concreting Sand`, BH p ≈ 0.000); they do not both favour CQR.

This is a within-family comparison: CQR improves on the *uncalibrated* ML intervals. It is
reported as descriptive; the report itself states that the nine series are not independent
replications and that it does not compare against conventional statistical baselines.

BH control is implemented correctly (step-up monotone adjustment) and applied separately
within each metric×horizon family of nine series (216 inferential rows total =
9 × 4 × 6 metrics). The reported 2/9 BH-significant cells reproduce from
`RO1_step26c3f_paired_bootstrap_results.csv`.

Minor note: for interval-width metrics the CQR adjustment is a single constant per cell, so
all paired width differences are identical and the bootstrap p-value degenerates to 0 or 1.
These p-values are not used in the primary claim, but they should not be read as sampling
evidence.

### 6.2 CQR vs selected statistical baselines (26C.3-G, test set)

Baselines: ETS for 7 series, SARIMA for 2 (Granite price, Steel price), selected on validation
pinball at h=3. Comparison uses the exact 666 origin-target-series-horizon intersection.

| Horizon | Mean Winkler-80 change (CQR − stat) | Series better / worse | Mean 80% coverage error stat / CQR | Mean width stat / CQR |
|---|---|---|---|---|
| 1 | +71.60 | 2 / 7 | 0.105 / 0.119 | 123.2 / 129.0 |
| **3 (primary)** | **+110.12** | **2 / 7** | **0.116 / 0.162** | **183.7 / 142.6** |
| 6 | +88.55 | 4 / 5 | 0.130 / 0.148 | 246.1 / 198.8 |
| 12 | +103.85 | 2 / 7 | 0.167 / 0.287 | 350.6 / 207.7 |

Positive change = CQR worse. At the primary horizon the statistical baselines have both lower
Winkler loss and lower coverage error; CQR intervals are narrower but under-cover
(mean 80% coverage error 0.162 vs 0.116). **CQR does not outperform the conventional
statistical baselines at any horizon on mean Winkler-80.**

Reporting status:

- 26C.3-G contains **no p-values or multiplicity adjustment**; its fields are descriptive
  (`n_ml_cqr_better_winkler_80`, mean/median change). This is consistent with how it is
  described in the artifact.
- The repository's own narrative already discloses this result:
  `docs/CMIDO_LITERATURE_REVIEW_AND_NOVELTY.md` states "RO1 H1 is not supported as originally
  hypothesized (statistical probabilistic baselines beat ML-CQR on aggregate Winkler at h=3)".
- The manuscript §9.1 reports the calibrated validation metrics without a superiority claim,
  and the 26C.3-A specification explicitly requires reporting a calibration–sharpness
  trade-off rather than unconditional improvement.
- No document claims BH-adjusted superiority of CQR over statistical baselines; such a claim
  would be unsupported because that comparison was never tested inferentially.

**Conclusion for reporting:** CQR vs raw ML is a descriptive improvement with 2/9
BH-significant series; CQR vs statistical baselines is descriptively *worse* overall and was
not tested for significance. These must not be combined into a claim that ML-CQR improves
probabilistic forecasting.

---

## 7. Changes made by this audit

1. Added `data/metadata/RO1_data_provenance.json` — machine-readable provenance for both raw
   files and interim derivatives, with verified hashes/counts. The manifest was reconciled to the
   official SingStat/BCA sources on 2026-12-07. No data values were changed.
2. Corrected `README.md` Dataset A/B text, which claimed source/provenance information was
   retained; it now states the actual coverage and points to the manifest.
3. Added this audit note.

No experiment script, threshold, split boundary, calibration rule, metric or result artifact
was modified. No confirmed code defect was found that could be corrected without changing the
frozen evaluation design; finding F-1 is recorded as a scoped limitation instead.

---

## 8. Verification executed

- Independent re-derivation of counts and temporal invariants from the stored CSVs
  (666/666 rows, 9 series, horizons, 23/21/18/12 per cell, `Horizon` = months, origin < target,
  unique keys, target existence, train-row eligibility, metric cells, coverage reproduction,
  paired-row equality).
- Re-computation of every prequential calibration adjustment from earlier-origin scores
  (0 mismatches) and of the frozen-parameter application on test (0 mismatches).
- Raw↔interim value spot checks, monthly-continuity and duplicate checks, SHA-256 of all four
  data files.
- Recount of gate CSVs and of the 8N 13/13 gate source.
- Recheck of the reported BH-significant counts and aggregate statistics from
  `analysis_26c3f`/`analysis_26c3g`.

No test suite covers these experiment scripts; the RO1-related tests under `tests/construction/`
(e.g. `test_dashboard_10a7.py`, artifact adapter/registry tests) only exercise dashboard
rendering of stored artifacts. Verification is therefore artifact- and code-based as described
above.

---

## 9. Remaining limitations

1. **Resolved 2026-12-07.** Source provenance reconciled to SingStat tables TS/M211251 and
   TS/M400901 (BCA-sourced), with title, publisher, URLs, licence, per-series units, currency and
   source dictionary recorded. The extraction timestamp was never captured and remains `null`.
2. **Resolved 2026-12-07.** The source-defined May–July 2020 assumption is documented verbatim
   and all 13 affected cells are verified. No RO1 model consumes a COVID indicator; no flag
   column was published to retain and no methodological change was made.
3. Validation prequential calibration is origin-ordered, not target-realised (F-1); the
   publication table's prequential columns inherit this interpretation.
4. The statistical-baseline comparison (26C.3-G) is descriptive only; no significance testing
   was performed, and the baseline model was selected at h=3 and reused at other horizons.
5. `environment/` and the frozen `CMIDO_PUBLICATION_FREEZE/` package were not re-executed by this
   audit; it verifies the stored artifacts and the code that produces them, not a fresh end-to-end
   re-run. **Closure update (2026-12-06):** the 26C.3-B … 26C.3-H chain was subsequently re-executed
   in an isolated sandbox copy of the results tree and reproduced, with one exception recorded in
   `docs/RO1_Closure_and_Final_Evidence_Report.md` §6.3 (the paired-bootstrap seed is process
   dependent). The frozen package itself was not overwritten. **Closure update (2026-12-07):** the seed defect was corrected with a deterministic CRC32 over the dataset–series key, 26C.3-F was regenerated and re-frozen, and two different `PYTHONHASHSEED` runs produced byte-identical outputs (91 BH-significant in both the pre-correction and corrected artifacts; zero flags flipped).
6. **Resolved (2026-12-06).** The stale duplicate
   `experiments/RO1_forecasting/15_probabilistic_statistical_baseline_BACKUP_2877.py` was removed
   under the RO1 closure task. It was byte-identical to the live
   `15_probabilistic_statistical_baseline.py` (both SHA-256
   `8a6b3bf76884470d97590a30cc2d10484a47bc00bd5144b6bd70395d563464a0`), so no unique content was
   lost and no artifact referenced it.
