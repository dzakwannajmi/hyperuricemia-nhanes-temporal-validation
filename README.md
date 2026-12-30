# Temporal Validation of Hyperuricemia Prediction Models on NHANES

Code, tables, and figures for the study *Temporal Validation of Hyperuricemia Prediction Models Across NHANES Cycles with Laboratory Harmonization*.

Prediction models are usually tested on a random split of the data. This study checks whether those results still hold in a new period. Eight models are trained on NHANES cycles 2007–2016 and tested on 2017–2018, then compared with the mean of 20 random splits. The NHANES laboratory instrument changed in 2017–2018, so its values are first harmonized with the official CDC equations.

> **Status:** the article has not been published yet.

## Main results

These numbers are for the stacking model. Square brackets hold 95% confidence intervals.

| Measure | Temporal test (2017–2018) | Random test (mean of 20 splits) | Difference |
| --- | --- | --- | --- |
| AUC | 0.810 | 0.808 | +0.001 [−0.015; +0.017] |
| Brier score | 0.106 | 0.120 | −0.014 [−0.019; −0.008] |
| Expected/observed case ratio (E/O) | 1.26 | 1.02 | +0.238 [+0.171; +0.317] |
| Net benefit, threshold 0.20 | 0.062 | 0.081 | −0.020 [−0.030; −0.010] |

- **Discrimination is not shown to fall**, but risk is predicted too high in the new period.
- **The conclusion about calibration depends on the instrument harmonization.** With raw values, E/O is only 1.06.
- **Updating the intercept with 461 participants** from the new period brings the mean E/O back to 1.00.

All tables are in [`tables_article/ALL_TABLES.md`](tables_article/ALL_TABLES.md).

![Temporal test minus random test](figures_article/figure_3_temporal_minus_random.png)

## Running the analysis

You need Python 3.11 and an internet connection. On a Mac, also install `libomp`, for example with `brew install libomp`.

```bash
python3.11 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m ipykernel install --user --name venv-hyperuricemia
```

Open `notebooks/01_hyperuricemia_experiments.ipynb`, choose the `venv-hyperuricemia` kernel, and run all cells. The CDC data are downloaded automatically. Run times, settings, and possible problems are described in [`REPRODUCING.md`](REPRODUCING.md).

## Repository contents

| Location | Contents |
| --- | --- |
| `notebooks/` | The full analysis with its outputs |
| `tables_article/` | 10 main tables and 10 supplementary tables (S1–S10) |
| `figures_article/` | 6 article figures |
| `tables/`, `figures/` | Full results for checking the numbers |
| `data/reference/` | Column meanings and special codes, condensed from the CDC codebooks |
| `scripts/checks/` | Separate recalculations that do not use the notebook code |
| [`DATA.md`](DATA.md) | Data source, participant criteria, and harmonization equations |
| [`REPRODUCING.md`](REPRODUCING.md) | How to rerun the analysis and compare the results |

## Limitations

- There is only one new period, so the shift may not repeat in other periods.
- The size of the calibration shift is sensitive to the accuracy of the harmonization equations.
- The models have not been tested outside NHANES and are **not intended for diagnosis or clinical decisions**.

## Use of AI

Claude (Anthropic) was used to write and run this version of the analysis code, and to create the tables, figures, and this documentation.

## Data and citation

The data come from [NHANES](https://wwwn.cdc.gov/nchs/nhanes/), National Center for Health Statistics, Centers for Disease Control and Prevention. Instructions for citing the article will be added after publication.

## License

The code is available under the [MIT License](LICENSE). NHANES data come from CDC and are not covered by this license.
