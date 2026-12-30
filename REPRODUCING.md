# Rerunning the analysis

Set up the environment as described in [`README.md`](README.md), then run all cells of the notebook.

## Settings

| Setting | Where | Meaning |
| --- | --- | --- |
| `FORCE = True` | first code cell | Computes everything from scratch. Takes about 39 minutes on a Mac with 15 cores, not counting the data download |
| `FORCE = False` | first code cell | Uses the saved results in `data/cache/`. Only useful after the notebook has been run once |
| `HARMONIZE_TO = "old"` | first code cell | Main analysis. Other options: `"new"` and `"raw"` |

**The contents of `tables/`, `tables_article/`, `figures/`, and `figures_article/` are overwritten every time the notebook runs.** Afterwards, `git diff --stat` shows which files changed. PDF figures always show as changed because they store their creation date.

## Comparing the results

1. Section 24 of the notebook runs 26 automated checks. All of them must be `PASSED`. The latest results are in [`tables/automated_checks.csv`](tables/automated_checks.csv).
2. Random forest and stacking can differ slightly between operating systems. The numbers in this repository come from macOS (arm64) with Python 3.11.9.
3. The scripts in [`scripts/checks/`](scripts/checks/README.md) recalculate several numbers without using the notebook code.

## Possible problems

| Symptom | What to do |
| --- | --- |
| `Library not loaded: libomp.dylib` on a Mac | `brew install libomp` |
| A `FAILED` line in the download list | Delete the failed file in `Dataset/NHANES/`, then run the download cell again. You can also download the file yourself from the address in [`DATA.md`](DATA.md) |
| `No such file or directory: .../bin/python` when choosing a kernel | An old kernel points to an environment that has been deleted. Repeat the `ipykernel install` command from `README.md`, then choose `venv-hyperuricemia` |
| The first cell does not print `pandas : 3.1.2` | The wrong kernel is in use. Choose `venv-hyperuricemia` |
| `Project folder not found` | Open the notebook from inside this repository's folder |
