"""Independent ablation check: LightGBM (not XGBoost), without the notebook code. Differences in AUC in cycle J and in 5-fold x 2 cross-validation within E-I."""
import sys, time, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
import lightgbm as lgb; from joblib import Parallel, delayed; from sklearn.model_selection import StratifiedKFold; from sklearn.metrics import roc_auc_score
from scipy import stats
PRO, T = sys.argv[1:3]; t0 = time.time(); A = pd.read_csv(PRO + "/hyperuricemia_modeling_dataset.csv", low_memory=False); F = open(PRO + "/features_used.txt").read().split(); X = A[F].copy()
for c in F:
    if not pd.api.types.is_numeric_dtype(X[c]): X[c] = X[c].astype("category").cat.codes.astype(float)
y = A.HUA.astype(int).to_numpy(); S = A.CYCLE.to_numpy(); idx = np.arange(len(y)); J, L = idx[S == "J"], idx[S != "J"]; k = pd.read_csv(T + "/ablation_group_definitions.csv"); G = {"(all)": []} | {g: x.iloc[:, 0].tolist() for g, x in k.groupby("group")}
def p(a, b, removed): Z = X[[f for f in F if f not in set(removed)]].to_numpy(float); return lgb.LGBMClassifier(n_estimators=200, n_jobs=1, random_state=0, verbose=-1).fit(Z[a], y[a]).predict_proba(Z[b])[:, 1]
folds_ = [(L[a], L[b]) for r in (1, 2) for a, b in StratifiedKFold(5, shuffle=True, random_state=r).split(L, y[L])]
H = Parallel(n_jobs=4)(delayed(p)(a, b, G[g]) for g in G for a, b in [(L, J)] + folds_); n = 1 + len(folds_); H = {g: H[i * n:(i + 1) * n] for i, g in enumerate(G)}
rng = np.random.default_rng(3); I = [rng.integers(0, len(J), len(J)) for _ in range(400)]; yj = y[J]; base = H["(all)"]; cv0 = np.array([roc_auc_score(y[b], q) for (_, b), q in zip(folds_, base[1:])]); a0 = roc_auc_score(yj, base[0]); print(f"all features: AUC J {a0:.4f}, CV {cv0.mean():.4f}")
for g in list(G)[1:]:
    q = H[g]; d = np.array([roc_auc_score(yj[i], q[0][i]) - roc_auc_score(yj[i], base[0][i]) for i in I]); c = np.array([roc_auc_score(y[b], z) for (_, b), z in zip(folds_, q[1:])]) - cv0; se = np.sqrt((1 / 10 + 1 / 4) * c.var(ddof=1)); h = stats.t.ppf(.975, 9) * se
    print(f"without {g:20s} ({len(G[g]):3d} columns) J {roc_auc_score(yj, q[0]) - a0:+.4f} [{np.percentile(d, 2.5):+.4f}; {np.percentile(d, 97.5):+.4f}] | CV {c.mean():+.4f} [{c.mean() - h:+.4f}; {c.mean() + h:+.4f}]")
print("TIME", round(time.time() - t0))
