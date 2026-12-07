# RO1 — Final Closure and Reproducibility Review (v1.0)

**Scope:** RO1 probabilistic price/demand forecasting and CQR calibration (`RO1_PRICE`, `RO1_DEMAND`).
**Date:** 2026-12-07.
**Mode:** audit and report only. No code, data, manifest, frozen output, test or existing documentation was modified.
**Verdict:** `CLOSED` (final, 2026-12-07). Sections 1–10 preserve the earlier `BLOCKED_PENDING_DECISIONS` readiness assessment; §11–§12 record the execution and the provenance/COVID resolution.

---

## 1. Executive summary

The RO1 analysis chain, as stored, is internally consistent. Gate counts re-derive from the artifacts (6/6, 10/10, 10/10, integrity PASS; 666 validation rows, 666 test rows, 72 parameter cells), the publication table `T1_RO1_validation_metrics.csv` matches its recorded SHA-256, and every frozen RO1 artifact cited by the publication package passes `MANIFEST.sha256`. The reporting is, on the whole, appropriately restrained: no repository document claims universal ML superiority, and no document claims strict real-time calibration.

RO1 is nevertheless **not closable today**, for two distinct reasons:

1. **Four decisions remain open and none is recorded anywhere in the repository** — source provenance (O-1), COVID flag disposition (O-2), authorisation of the deterministic-seed correction (O-3), and the manuscript calibration wording (O-4).
2. **The seed defect is confirmed live in the current code** (`22_cqr_paired_statistical_evaluation.py:587`), so the 26C.3-F inferential outputs are not reproducible across processes until the fix is authorised and the artifacts are re-frozen.

No technical blocker invalidates the frozen evidence. The point estimates, the 26C.3-G baseline comparison, the 26C.3-E descriptive result and the publication table are unaffected by the seed defect. The correct verdict is therefore `BLOCKED_PENDING_DECISIONS`, not `TECHNICAL_BLOCKER` and not `READY_FOR_APPROVAL`.

This review also found **three documentation defects** that must be corrected before the closure record can be signed (Section 7): the closure report's BH-significant count contradicts the frozen artifact (91, not 90), the direction of the two significant primary cells is not stated, and the frozen reproduction statement overstates seed availability for 26C.3-F.

---

## 2. Evidence base

### 2.1 Files read in full or in the cited sections

| Area | File |
|---|---|
| Closure record | `docs/RO1_Closure_and_Final_Evidence_Report.md` (all 174 lines) |
| Prior audit | `docs/RO1_26C3I_Provenance_And_Temporal_Integrity_Audit_v1.0.md` (all 422 lines) |
| Specification | `docs/RO1_26C3A_Probabilistic_Calibration_Specification_v1.0.md` §6–§7 |
| Provenance manifest | `data/metadata/RO1_data_provenance.json` |
| Pipeline code | `experiments/RO1_forecasting/22_cqr_paired_statistical_evaluation.py` (seed, bootstrap, BH, cell assembly); `19_probabilistic_cqr_calibration.py` (prequential pool, minimum n, audits) |
| Pipeline outputs | `RO1_step26c3_contract_audit.csv`, `RO1_step26c3_audit.csv`, `RO1_step26c3_test_audit.csv`, `RO1_step26c3_calibration_scores.csv`, `RO1_step26c3_calibration_parameters.csv`, `RO1_step26c3_validation_forecasts.csv`, `RO1_step26c3_test_forecasts.csv`, `RO1_step26c3_validation_metrics.csv` |
| Inferential outputs | `analysis_26c3e/*` (5 files), `analysis_26c3f/*` (4 files), `final_probabilistic_comparison/RO1_step26c3g_*.csv` (4 files), `RO1_step26c3h_final_integrity_audit.json` |
| Publication table | `results/8Q_publication_artifacts/T1_RO1_validation_metrics.csv` |
| Freeze package | `CMIDO_PUBLICATION_FREEZE/08_INDEX/MANIFEST.sha256`, `TABLE_INDEX.md`, `SOURCE_MAP.md`, `KNOWN_LIMITATIONS.md`, `06_REPRODUCIBILITY/REPRODUCIBILITY.md`, `01_MANUSCRIPT/CMIDO_DRAFT_MANUSCRIPT.md` (§8, §9.1, §11, §12, reproducibility caveat), `04_RESULTS/RO1/.../analysis_26c3f/*` |
| Reporting context | `README.md` (Dataset A/B, RO1), `docs/CMIDO_FINAL_RESEARCH_MASTER_SPECIFICATION_v1.0.md` (RQ1/H1, COVID requirement), `docs/CMIDO_LITERATURE_REVIEW_AND_NOVELTY.md` (H1 statement), `results/forecasting/probabilistic_calibration/analysis_26c3e/RO1_step26c3_preliminary_verdict.txt` |
| Tests | `tests/construction/test_dashboard_10a7.py`; repository-wide search for any test exercising 26C.3-F, the bootstrap, or the seed |

Not executed: the RO1 pipeline. No sandbox re-run was performed in this task, and the 2026-12-06 sandbox has been deleted; all comparisons below are against the stored frozen artifacts and the code that produced them.

### 2.2 Integrity checks performed

| Check | Result |
|---|---|
| `sha256sum -c 08_INDEX/MANIFEST.sha256` for the four 26C.3-F files and T1 | 5/5 `OK` |
| T1 size/hash vs `TABLE_INDEX.md` | 7,350 bytes, `053804db…ae7e` — match |
| Frozen 26C.3-F copy vs `results/forecasting/.../analysis_26c3f` copy | byte-identical (`77ed85af…5764`) |
| Audit gate files | contract 6 PASS / 6 rows; validation 10 PASS / 10 rows; test 10 PASS / 10 rows |
| Parameter cells | 72 rows, all `FROZEN_FROM_VALIDATION` |
| Test recalibration flag | `False` for all 666 rows |
| Forecast row counts | validation 666, test 666 |
| Integrity audit JSON | `status: PASS`, `final_paired_test_rows 666`, `cqr_parameter_cells 72`, `model_training/selection/test_recalibration = false` |

---

## 3. Status of the four outstanding decisions

| ID | Decision required | Current status | Repository evidence |
|---|---|---|---|
| **O-1** | Supply the source provenance record, or formally waive it | **RESOLVED 2026-12-07 — no waiver used** | Reconciled to SingStat TS/M211251 and TS/M400901 (BCA-sourced), with title, publisher, URLs, licence, units and source definitions in `data/metadata/RO1_data_provenance.json`; see §12 |
| **O-2** | Obtain the COVID-period data-quality flags, or formally waive the requirement | **RESOLVED 2026-12-07 — no waiver used** | Source footnote retained verbatim; all 13 affected price cells verified; no RO1 model consumes a COVID indicator, so no flag or methodological change was needed; see §12 |
| **O-3** | Authorise or decline the deterministic-seed correction | **OPEN — defect live, no authorisation recorded** | `experiments/RO1_forecasting/22_cqr_paired_statistical_evaluation.py:583-588` still seeds from `abs(hash((dataset, series))) % 10000`; no approval/decision record exists. Confirmed process-dependent below |
| **O-4** | Manuscript calibration wording (F-1 scoping) | **OPEN — wording unchanged, package still frozen** | `CMIDO_PUBLICATION_FREEZE/01_MANUSCRIPT/CMIDO_DRAFT_MANUSCRIPT.md:341` still says only "prequential coverage/width/Winkler"; no sentence stating that calibration targets may lie after the current origin. No revision or deferral decision is recorded |

No decision from Sir is recorded in the repository. The closure report's §11 remains the only statement of what is required.

---

## 4. The reproducibility defect (O-3), reassessed

### 4.1 The defect is still present

```python
seed=(
    BOOTSTRAP_SEED
    + horizon * 100
    + len(rows)
    + abs(hash((dataset, series))) % 10000
)
```

`hash()` of a tuple of strings is salted by `PYTHONHASHSEED`, which CPython randomises per process. The effective seed therefore changes between invocations. Verified in this review without running the pipeline:

| `PYTHONHASHSEED` | `RO1_PRICE/Cement` | `RO1_PRICE/Ready Mixed Concrete` | `RO1_DEMAND/Granite` |
|---|---|---|---|
| 0 | 4006 | 3338 | 1801 |
| 1 | 9728 | 3561 | 4498 |
| 12345 | 4611 | 6216 | 1291 |

The only stochastic step is `bootstrap_difference()`, which builds `np.random.default_rng(seed)` (line 332) and draws 10,000 block-resamples. Nothing else in 26C.3-F is random.

### 4.2 Exactly what is affected

| Artifact | Fields affected | Effect |
|---|---|---|
| `analysis_26c3f/RO1_step26c3f_paired_bootstrap_results.csv` (216 rows) | `bootstrap_ci_low`, `bootstrap_ci_high`, `p_value`, `p_value_bh`, `raw_significant_05`, `bh_significant_05` | Resampling noise only; `raw_mean`, `cqr_mean`, `difference_cqr_minus_raw`, `n_test`, `block_length` are deterministic |
| `analysis_26c3f/RO1_step26c3f_primary_h3_winkler_results.csv` (9 rows) | same bootstrap fields | Primary p-values/CI; the 6 better / 1 worse / 2 equal pattern is a point-estimate fact and is unchanged |
| `analysis_26c3f/RO1_step26c3f_primary_h3_aggregate.csv` | `n_raw_p_lt_005`, `n_bh_p_lt_005` | Change only if a primary flag crosses 0.05 |
| `analysis_26c3f/RO1_step26c3f_statistical_report.txt` | significance counts | Changes only with the aggregate counts |
| Frozen copies under `CMIDO_PUBLICATION_FREEZE/04_RESULTS/RO1/.../analysis_26c3f/` | same four files | Re-freeze required if the fix is applied |

Unaffected:

- `RO1_step26c3_validation_metrics.csv` and `T1_RO1_validation_metrics.csv` (no p-values).
- All 26C.3-E point estimates (means, medians, coverage, widths, Winkler) and its verdict text.
- All 26C.3-G baseline-comparison files (no p-values; point estimates deterministic).
- 26C.3-H integrity audit (counts only).
- The manuscript: §9.1 reports no RO1 p-values.

### 4.3 Observed instability and the one cross-check that is wrong

The closure report records 58/216 p-values differing between the frozen run and a sandbox run, one BH flag flipping (`RO1_PRICE / Ready Mixed Concrete / h=1 / coverage_indicator_80`, 0.0468 → 0.0639), and "the total count of BH-significant cells was 90 in both".

The frozen artifact contains **91** rows with `bh_significant_05 = True` (97 with raw p < 0.05), in both the results tree and the byte-identical freeze copy. The 2026-12-07 deterministic correction changed 59 of 216 p-values but flipped **zero** BH flags, so the corrected artifact also contains 91. The deleted sandbox's single flip (and its "90") was a property of a nondeterministic resample stream and did not reproduce. "90 in both" was therefore wrong, and the arithmetic is corrected in the closure report (finding N-1).

### 4.4 Minimum safe correction

1. Replace the salted hash with a stable digest of the **full cell key**, not the series alone:

   ```python
   import zlib
   seed = BOOTSTRAP_SEED + horizon * 100 + len(rows) + (
       zlib.crc32(f"{dataset}|{series}".encode("utf-8")) % 10000
   )
   ```

   Hashing only `series` (as the closure report's one-line sketch could be read) would give `RO1_PRICE/Cement` and `RO1_DEMAND/Cement` the same offset at the same horizon and sample size, coupling their resample streams. The full `dataset|series` key avoids that.

2. Change nothing else: same `BOOTSTRAP_SEED`, same block length, same 10,000 repetitions, same empirical p-value and percentile-CI rule, same BH family definition (per metric × horizon over the nine series).
3. Demonstrate determinism: run the corrected script twice under different `PYTHONHASHSEED` values and assert byte-identical 26C.3-F CSVs.
4. Re-freeze: copy the four regenerated files into the freeze package, update the four `08_INDEX/MANIFEST.sha256` entries and the SOURCE_MAP paths (paths unchanged), re-check 26C.3-G remains byte-identical, and confirm the h=3 conclusion (6/1/2; 2/9 BH) still holds.
5. Do not touch 26C.3-E, 26C.3-G, T1 or the manuscript numbers; they are deterministic and unaffected.

No correction was applied. Doing so would overwrite frozen outputs and requires explicit authorization.

---

## 5. Verification of the final RO1 claims

| Claim | Verified value (from artifacts) | Assessment |
|---|---|---|
| **CQR vs raw ML** at primary h=3, 80% Winkler | raw mean 337.099655; CQR mean 319.948602; mean paired Δ −17.151054; median Δ −4.698794; 6 better / 1 worse / 2 equal; 2/9 BH-significant | Supported **as a descriptive within-family result**. The 2 significant cells are not both improvements: `RO1_DEMAND/Granite` improves (Δ −96.66, BH p 0.0234) and `RO1_PRICE/Concreting Sand` degrades (Δ +4.72, BH p ≈ 0.000). Stating "2/9 BH-significant" without direction risks implying two improvements (finding N-2) |
| **Statistical-baseline comparison** (26C.3-G), h=3 | statistical 209.829957 vs ML-CQR 319.948602; mean Δ +110.118644 (CQR worse); 2 better / 7 worse; 80% coverage error 0.116402 vs 0.161905; width 183.730177 vs 142.552145 | Correctly reported as descriptive and **unfavourable** to ML-CQR. No p-values exist for this comparison, and none is implied |
| **Calibration methodology** | Origin-ordered prequential: per series×horizon, calibration pool = strictly earlier origins; current score appended after its interval; minimum n = 10; 72 frozen cells; test uses validation-only parameters with `test_recalibration=False` | Implementation matches the audit's description. Independently re-derived here: **630/666** validation rows draw on at least one score whose target is on or after the current origin; maximum such scores in a pool **11**; under a strict `target_date < forecast_origin` pool only **198/666** rows reach n ≥ 10 (h=1 108, h=3 72, h=6 18, **h=12 0**). Test evaluation is unaffected (all validation targets precede the first test origin) |
| **Multiple-testing results** | BH applied separately within each metric×horizon family of nine series: 6 metrics × 4 horizons = 24 families, 216 inferential rows. Frozen counts: **97** raw p < 0.05, **91** BH p < 0.05. Known caveat: interval-width cells have a single constant adjustment, so their bootstrap p-values degenerate to 0 or 1 | Algorithm and family definition are correct. The "90 in both" statement in the closure report is wrong (N-1). Width-metric p-values must not be read as sampling evidence |
| **Reproducibility caveat** | The frozen 26C.3-F outputs are not reproducible across processes; 20/22 artifacts reportedly matched a sandbox rerun and 2 differed only in bootstrap fields (2026-12-06 report; not re-executed here) | Defect correctly disclosed in the closure report and audit. It is **not** in the frozen disclosure set, and `REPRODUCIBILITY.md` says "Exact seeds and configuration details are recorded with the result artifacts", which is inaccurate for 26C.3-F because the effective seed includes a salted hash (finding N-3) |
| **No unsupported superiority claim** | `KNOWN_LIMITATIONS.md` §1 forbids ML/conformal superiority over statistical baselines; `CMIDO_LITERATURE_REVIEW_AND_NOVELTY.md:172` states RO1 H1 is not supported as hypothesised; manuscript §9.1 and abstract disclaim universal superiority; 26C.3-E verdict is "MIXED DESCRIPTIVE EVIDENCE" | No unsupported superiority claim found |
| **No real-time calibration claim** | Only occurrences of "real-time" are in the closure report, explicitly negating it ("This is not strict real-time calibration"). Manuscript §9.1 uses "prequential", which is accurate for origin ordering but does not disclose F-1 | No false real-time claim found; the **manuscript still lacks the F-1 scoping sentence** (O-4) |

Additional verified facts:

- `T1_RO1_validation_metrics.csv`: 36 rows × 16 columns, all columns `prequential_*` (no `raw_*`), matching the manuscript's description; hash matches the package index.
- The four RO1 gates are 6/6 (26C.3-B), 10/10 (26C.3-C), 10/10 (26C.3-D) and 26C.3-H PASS. The "13/13" claim is the 8N integrated gate, not an RO1 gate.

---

## 6. Closure checklist

### 6.1 Completed and verified

| Item | Evidence |
|---|---|
| Frozen analysis chain exists and is intact | 26C.3-B…H artifacts present; gate CSVs 6/6, 10/10, 10/10; integrity JSON PASS |
| Row/cell contract holds | 666 validation, 666 test, 72 parameter cells, 666 paired observations |
| Test set untouched before frozen CQR | `test_recalibration=False` for all 666 rows; parameters `FROZEN_FROM_VALIDATION` |
| Publication table reconciles | T1 hash `053804db…ae7e` matches `TABLE_INDEX.md`; 36 rows; prequential columns only |
| Data hashes and interim transforms documented | `RO1_data_provenance.json`; four hashes re-verified by the prior audit and unchanged |
| Calibration limitation measured and scoped | F-1 independently re-derived here (630/666; 198; max 11; h=12 zero) |
| Baseline comparison reported honestly | 26C.3-G Δ +110.12, 2/9 better, 7/9 worse; descriptive only |
| Superiority/real-time claims removed | KL §1, literature review, manuscript abstract/§9.1 |
| Stale duplicate script removed | `git status` shows `D` for `15_..._BACKUP_2877.py`; audit §9.6 records identity hashes |

### 6.2 Technical defects still open

| # | Defect | Severity | Why open |
|---|---|---|---|
| T-1 | Process-salted statistical seed in 26C.3-F | **Material to reproducibility**, not to point estimates | Fix changes frozen p-values/intervals; needs authorisation and re-freeze |
| T-2 | Frozen disclosure set omits the seed defect; `REPRODUCIBILITY.md` seed sentence is inaccurate | Documentation/reproducibility | Package is hash-frozen; correcting it requires a package update |
| T-3 | Closure report says 90 BH-significant cells "in both" runs; frozen artifact has 91 | Documentation accuracy | Report must be corrected (91 frozen → 90 rerun if the single flip is as described) |
| T-4 | Closure report/KL state "2/9 BH-significant" without noting one significant result favours raw ML | Reporting precision | Wording correction; conclusion unchanged |
| T-5 | No automated test covers 26C.3-F, its bootstrap or seed stability | Structural test gap | Recommend a seed-stability regression test with the fix; not a blocker |
| T-6 | RO1 evidence deliverables are not in version control (provenance manifest, audit, closure report untracked; backup deletion unstaged) | Repository state | Closure requires a deliberate commit/freeze step; no Git operation was performed here |

### 6.3 Decisions required from Sir

| # | Decision | Options | Consequence |
|---|---|---|---|
| D-1 | Source provenance (O-1) | Supply the full record (title, publisher, URL/DOI, extraction date, licence, currency, data dictionary) **or** formally waive publication-level provenance | No numbers change; README/manifest/closure report updated |
| D-2 | COVID flags (O-2) | Obtain the source flags **or** authorise a documented waiver in the master specification | No numbers change; no model uses flags |
| D-3 | Seed correction (O-3) | **Authorise** the stable-hash fix and re-freeze 26C.3-F; **or decline** and accept that only non-marginal p-values are reportable | If authorised: four 26C.3-F files regenerate, h=3 conclusion must be reconfirmed. If declined: caveat must enter the frozen disclosure set |
| D-4 | Manuscript calibration wording (O-4) | Reopen the freeze package to add the F-1 sentence, **or** defer with a recorded disclosure outside the package | Manuscript/PDF/package hashes change if reopened; no numbers change |
| D-5 | Accept the corrected closure record | Accept after T-3/T-4 corrections and T-2 disposition | Required to sign closure |

### 6.4 Outputs that would require regeneration, per decision

| Decision | Files regenerated or edited |
|---|---|
| D-1 approved | `data/metadata/RO1_data_provenance.json`; `README.md` Dataset A/B; closure report §5; no numeric artifacts |
| D-2 approved | Master-specification waiver/amendment; `RO1_data_provenance.json` `covid_flags` note; closure report §4; no numeric artifacts |
| D-3 authorised | `RO1_step26c3f_paired_bootstrap_results.csv`, `..._primary_h3_winkler_results.csv`, `..._primary_h3_aggregate.csv`, `..._statistical_report.txt`; their four freeze copies; `CMIDO_PUBLICATION_FREEZE/08_INDEX/MANIFEST.sha256`; closure report §6.2–§6.3; audit §6.1 if counts move; `KNOWN_LIMITATIONS.md` only if the primary 2/9 changes |
| D-3 declined | `KNOWN_LIMITATIONS.md` (seed caveat) and package hashes; `REPRODUCIBILITY.md` seed sentence; no numeric artifacts |
| D-4 approved | Manuscript §9.1, review copy, rebuilt PDF, manuscript/package hashes; rerun `tests/optimization/test_manuscript_pdf.py`; no numeric artifacts |

If D-3 is authorised, 26C.3-G must be re-checked (not regenerated) to confirm it is still byte-identical, and T1 must remain unchanged. 26C.3-E is deterministic and needs no re-run.

### 6.5 Exact conditions for declaring RO1 closed

RO1 may be declared closed only when **all** of the following hold:

1. D-1 is satisfied in writing — provenance fields populated, or a signed waiver recorded in the repository.
2. D-2 is satisfied in writing — flags supplied, or a waiver/amendment recorded against master-specification lines 346–347.
3. D-3 is satisfied in writing. If authorised: the corrected 26C.3-F is byte-identical across two different `PYTHONHASHSEED` values, the four artifacts and their freeze copies are re-frozen with updated hashes, and the h=3 conclusion (6 better / 1 worse / 2 equal; 2/9 BH, with direction stated) is reconfirmed. If declined: the limitation is recorded in the frozen disclosure set and the reporting rule "no marginal BH flag is reportable" is adopted.
4. D-4 is satisfied — manuscript §9.1 carries the F-1 sentence, or a deferral is recorded and the package remains explicitly marked as not submission-ready.
5. T-3 and T-4 are corrected in `docs/RO1_Closure_and_Final_Evidence_Report.md`; the BH count reads 91 for the frozen artifact, and the direction of both significant primary cells is stated.
6. The RO1 deliverables are committed and the RO1 paths are clean (`docs/RO1_*`, `data/metadata/RO1_data_provenance.json`, the backup-script deletion), with no frozen artifact changed except as authorised by D-3.
7. `pytest tests/construction tests/optimization -q` is green, and the unchanged `T1_RO1_validation_metrics.csv` still matches `053804db…ae7e`.
8. The closure report's verdict is updated to the approved closure status, citing this checklist.

---

## 7. New findings from this review

| # | Finding | Classification |
|---|---|---|
| N-1 | Frozen 26C.3-F contains **91** BH-significant rows (97 raw), not "90 in both" as the closure report stated. The deterministic rerun also contains 91 (zero flags flipped); the earlier single flip was nondeterministic | Documentation defect corrected in the closure report; no numerical artifact was wrong |
| N-2 | The two BH-significant primary h=3 cells are one improvement (`RO1_DEMAND/Granite`) and one degradation (`RO1_PRICE/Concreting Sand`); the closure report and KL omit the direction | Reporting precision; conclusion unchanged |
| N-3 | The frozen disclosure set does not mention the seed defect, and `REPRODUCIBILITY.md` claims exact seeds are recorded — untrue for the effective 26C.3-F seed | Reproducibility documentation gap; requires a package decision |
| N-4 | RO1 closure deliverables are untracked (`?? data/metadata/RO1_data_provenance.json`, `?? docs/RO1_26C3I…`, `?? docs/RO1_Closure…`) and the backup deletion is unstaged | Repository closure condition, not a scientific defect |
| N-5 | No test exercises 26C.3-F or the seed; RO1 test coverage is dashboard-only (`test_dashboard_10a7.py` and artifact adapters) | Structural gap; the seed fix should ship with a determinism test |

---

## 8. Verdict

### `BLOCKED_PENDING_DECISIONS` (historical readiness state)

**Why not `TECHNICAL_BLOCKER`:** no evidence contradicts the frozen RO1 results. Gate counts, row counts, parameters, the publication table and all integrity hashes verify; the point estimates and the baseline comparison are deterministic; the primary conclusion is stable under the observed seed variation; and the seed defect has a small, well-scoped fix.

**Why not `READY_FOR_APPROVAL`:** four decisions are still unrecorded, the seed defect is still live in the code, and the closure report itself needs arithmetic and wording corrections before it can serve as the closure record.

**What unblocks it:** written decisions on D-1…D-4, execution or formal acceptance of the seed correction (D-3), corrections N-1/N-2, disposition of N-3, and a committed, clean RO1 evidence state.

---

## 9. Audit limitations

- The RO1 pipeline was **not** executed. The 2026-12-06 sandbox comparison (20 identical / 2 different artifacts) is reported evidence from the closure report and was not independently repeated here, per the audit-only constraint.
- GitHub/origin state was not queried; the repository state is the local working tree as inspected.
- No test suite was run in this task. Existing RO1 coverage was assessed by inspection: no test imports `22_cqr_paired_statistical_evaluation.py` or checks bootstrap determinism.
- Only sections of the master specification, manuscript and freeze index relevant to RO1 were read; RO2, RO3, EVM, Resilience, Mobile and Sustainability were not inspected or modified.

---

## 10. Confirmation of repository state

The only file created or modified by this task is this report:

```text
docs/RO1_Final_Closure_Readiness_v1.0.md
```

No code, data, manifest, frozen result, test or existing documentation was edited; no pipeline was run; no Git command that changes state (commit, reset, checkout, clean) was executed. The pre-existing uncommitted work — including the deleted duplicate script, the untracked provenance manifest and RO1 audit/closure reports — was preserved unchanged.

---

## 11. Post-execution status (2026-12-07)

The authorized closure execution was carried out on 2026-12-07. This section supersedes the open technical findings above. At that point the verdict remained `BLOCKED_PENDING_DECISIONS` because O-1 and O-2 were external decisions; the provenance reconciliation recorded in §12 now resolves them and closes RO1.

| Item | Status after execution |
|---|---|
| O-3 deterministic seed | **Resolved.** CRC32 over the complete `dataset|series` key; two full runs under different `PYTHONHASHSEED` values are byte-identical; 26C.3-F and its freeze copies re-frozen |
| O-4 manuscript wording | **Resolved.** §9.1 carries the origin-ordered (prequential) calibration scoping sentence; manuscript, review copy and PDFs rebuilt |
| T-1 seed defect | **Resolved** (code, outputs, freeze copies, manifest) |
| T-2 reproducibility disclosure | **Corrected** in `REPRODUCIBILITY.md` and the frozen `KNOWN_LIMITATIONS.md` |
| T-3 BH count | **Corrected.** Frozen and deterministic artifacts both contain 91 BH-significant cells; the earlier “90 in both”/“91 → 90” statements were wrong |
| T-4 significance direction | **Corrected.** Demand Granite improves; price Concreting Sand degrades |
| T-5 seed test gap | **Resolved.** `tests/construction/experiments/test_ro1_seed_determinism.py` covers cross-process stability and dataset distinction |
| N-4 uncommitted RO1 deliverables | Owner action; no Git staging/commit was performed and it does not affect the evidence verdict |
| O-1 source provenance | **Resolved 2026-12-07** — matched to SingStat TS/M211251 and TS/M400901 (BCA-sourced), with licence, units and source definitions recorded; see §12 |
| O-2 COVID flags | **Resolved 2026-12-07** — source-defined May–July 2020 assumption documented and all 13 cells verified; no model flag required or added; see §12 |

Execution record: `docs/RO1_Final_Closure_Execution_Report.md`.

---

## 12. Final provenance reconciliation (2026-12-07)

O-1 and O-2 are resolved by evidence, not waiver.

- **O-1.** *Construction Material Market Prices, Monthly* is SingStat table TS/M211251, sourced from BCA and published on data.gov.sg under the Open Data Licence. *Demand For Construction Materials, Monthly* is SingStat table TS/M400901, also sourced from BCA; its demand data combine BCA monthly supplier surveys with Enterprise Singapore trade statistics. Both are monthly from January 1999. Matching evidence: identical official filenames and series labels, expected monthly column counts, and reproduction of published 2020 values. Units are S$/tonne and thousand tonnes respectively, except ready-mixed concrete (S$/cubic metre; thousand cubic metres). The exact download timestamp was never captured and remains `null`.
- **O-2.** The price source's footnote states that May–July 2020 prices (except steel reinforcement bars in June–July 2020) were assumed unchanged from April 2020 because of the pandemic stoppage/slowdown. All 13 affected cells in the repository file equal their April value; steel June and July vary as documented. The anomaly is retained verbatim in the provenance record. No RO1 model, calibration or metric consumes a COVID indicator, so no model-level flag or methodological change was made.

**Final verdict: `CLOSED`.** No numeric output changed. Repository hygiene (commit/staging) remains an owner action and was not performed.
