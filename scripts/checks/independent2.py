"""Independent check 2: paired design, LOCO, biochemistry ablation, and raw data, using LightGBM without the notebook code."""
import sys, time, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
import lightgbm as lgb; from joblib import Parallel, delayed; from sklearn.metrics import roc_auc_score; from sklearn.model_selection import StratifiedKFold
PRO, T = sys.argv[1:3]; t0 = time.time(); A = pd.read_csv(PRO + "/hyperuricemia_modeling_dataset.csv", low_memory=False); F = open(PRO + "/features_used.txt").read().split(); X = A[F].copy()
for c in F:
    if not pd.api.types.is_numeric_dtype(X[c]): X[c] = X[c].astype("category").cat.codes.astype(float)
y = A.HUA.astype(int).to_numpy(); S = A.CYCLE.to_numpy(); idx = np.arange(len(y)); J, L = idx[S == "J"], idx[S != "J"]
def p(a, b, cols=None): Z = X[cols or F].to_numpy(float); return lgb.LGBMClassifier(n_estimators=200, n_jobs=1, random_state=0, verbose=-1).fit(Z[a], y[a]).predict_proba(Z[b])[:, 1]
tasks = [(L, J)]; info = []
for r in range(3):
    g = np.random.default_rng(70 + r)
    for a, b in StratifiedKFold(5, shuffle=True, random_state=70 + r).split(J, y[J]): tasks.append((np.r_[J[a], g.choice(L, len(L) - len(a), replace=False)], J[b])); info.append((r, b))
for s in "EFGHI": tasks.append((idx[S != s], idx[S == s]))
group = pd.read_csv(T + "/ablation_group_definitions.csv"); bio = group[group.group == "blood_biochemistry"].iloc[:, 0].tolist(); tasks.append((L, J, [f for f in F if f not in bio]))
H = Parallel(n_jobs=5)(delayed(p)(*t) for t in tasks); u = lambda q, z: (roc_auc_score(z, q), q.mean() / z.mean())
base = u(H[0], y[J]); c = []
for r in range(3):
    q = np.zeros(len(J)); [q.__setitem__(b, H[1 + i]) for i, (k, b) in enumerate(info) if k == r]; c.append(u(q, y[J]))
c = np.mean(c, 0); print(f"paired LGB: AUC {base[0]:.4f} vs {c[0]:.4f} ({base[0]-c[0]:+.4f}) | E/O {base[1]:.3f} vs {c[1]:.3f} ({base[1]-c[1]:+.3f})")
print("LOCO LGB:", {s: tuple(round(v, 3) for v in u(H[16 + i], y[S == s])) for i, s in enumerate("EFGHI")}); a = u(H[21], y[J]); print(f"without biochemistry, AUC J {a[0]:.4f} ({a[0]-base[0]:+.4f})", len(bio), "biochemistry columns"); print("TIME", round(time.time() - t0))
