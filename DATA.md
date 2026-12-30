# Data

## Source

The data come from [NHANES](https://wwwn.cdc.gov/nchs/nhanes/), a publicly available United States health survey. Raw data are not stored in this repository. The notebook downloads them to `Dataset/NHANES/` (72 `.xpt` files, about 157 MB).

| Code | Cycle | Used for |
| --- | --- | --- |
| E, F, G, H, I | 2007–2008 to 2015–2016 | training data |
| J | 2017–2018 | temporal test |

Each cycle uses 12 components: `DEMO`, `BIOPRO`, `HDL`, `BMX`, `BPX`, `ALQ`, `BPQ`, `DIQ`, `KIQ_U`, `MCQ`, `PAQ`, and `SMQ`.

Download addresses follow the pattern `https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/<first year>/DataFiles/<COMPONENT>_<CODE>.xpt`.

## Participants

| Stage | Count |
| --- | --- |
| All participants 2007–2018 | 59,842 |
| Aged 20 years or older | 34,770 |
| With a serum uric acid value | 31,269 |
| Excluded because of a history of gout | 1,481 |
| **Final sample** | **29,788** |
| Hyperuricemia | 5,554 (18.65%) |

Counts per cycle are in [`tables/participant_flow.csv`](tables/participant_flow.csv).

## Label

Hyperuricemia means serum uric acid ≥ 7 mg/dL in men or ≥ 6 mg/dL in women. The definition with `>` is tested in the sensitivity analyses.

## Laboratory instrument harmonization

The NHANES biochemistry laboratory moved from the Beckman DxC 660i to the Roche Cobas 6000 in cycle J. Cycle J values are converted back to the old instrument's scale with the equations in the [BIOPRO_J documentation](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/BIOPRO_J.htm). `x` is the value reported in cycle J.

| Analyte | Column | Equation |
| --- | --- | --- |
| Uric acid (label) | `LBXSUA` | 0.9323x + 0.2326 |
| Albumin | `LBXSAL` | 1.044x + 0.01128 |
| Alkaline phosphatase (ALP) | `LBXSAPSI` | 10^(1.001 log10(x) − 0.04294) |
| AST | `LBXSASSI` | 1.018x + 3.762 |
| ALT | `LBXSATSI` | 1.013x + 2.688 |
| Blood urea nitrogen | `LBXSBU` | 1.001x + 0.4488 |
| Total cholesterol | `LBXSCH` | 1.046x − 2.203 |
| Creatinine | `LBXSCR` | 1.051x − 0.06945 |
| GGT | `LBXSGTSI` | 0.8042x + 2.363 |
| Iron | `LBXSIR` | 0.9776x − 4.494 |
| LDH | `LBXSLDSI` | 0.8568x + 2.062 |
| Triglycerides | `LBXSTR` | 0.9655x − 7.020 |

- Harmonized uric acid is rounded to one decimal.
- Globulin is recalculated as total protein minus albumin.
- Analytes that need no adjustment according to CDC are left unchanged.
- Results with raw values and with the opposite harmonization direction are in [`tables_article/table_S3_sensitivity.csv`](tables_article/table_S3_sensitivity.csv).
