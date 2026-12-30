# Separate checks

These scripts recalculate several numbers **without using the notebook code**. Run the notebook first, because the scripts read `Dataset/NHANES/` and `data/processed/`.

The scripts train LightGBM without the notebook pipeline (no imputation and no one-hot encoding), so their numbers **will not match the result tables exactly**. Compare the direction and the rough size instead. For example, E/O in the temporal test is 1.09 in `independent.py` and 1.11 in the notebook.

Run them from the main folder of the repository:

```bash
python scripts/checks/independent.py . data/processed                # labels from the raw files, LightGBM retrained
python scripts/checks/independent2.py data/processed tables          # paired design, LOCO, without biochemistry
python scripts/checks/independent_ablation.py data/processed tables  # ablation of all feature groups
python scripts/checks/independent_shap.py data/processed             # SHAP rankings, 10 random groupings
python scripts/checks/independent_shap20.py data/processed shap20.joblib   # SHAP rankings, 20 random groupings
python scripts/checks/rho_k.py shap20.joblib                         # ranking stability for different numbers of variables
```
