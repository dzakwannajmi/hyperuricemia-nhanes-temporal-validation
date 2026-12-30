"""Independent check: does not use the notebook code. Labels are rebuilt from the .xpt files; LightGBM is retrained without the notebook pipeline."""
import sys, os, glob, time, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, brier_score_loss
import lightgbm as lgb, statsmodels.api as sm
P, PRO = sys.argv[1:3]; t0 = time.time(); D = P + "/Dataset/NHANES"; all_files = os.listdir(D)
def read_file(k, s):
    n = [x for x in all_files if x.upper() == f"{k}_{s}.XPT"]; assert len(n) == 1, (k, s, n); return pd.read_sas(os.path.join(D, n[0]), format="xport")
label = []
for s in "EFGHIJ":
    x = read_file("DEMO", s)[["SEQN", "RIAGENDR", "RIDAGEYR"]].merge(read_file("BIOPRO", s)[["SEQN", "LBXSUA"]], on="SEQN", how="left").merge(read_file("MCQ", s)[["SEQN", "MCQ160N"]], on="SEQN", how="left")
    if s == "J": x["LBXSUA"] = np.floor((0.9323 * x.LBXSUA + 0.2326) * 10 + 0.5) / 10
    x = x[(x.RIDAGEYR >= 20) & x.LBXSUA.notna() & ~(x.MCQ160N.round() == 1)]; x["y"] = (x.LBXSUA >= np.where(x.RIAGENDR == 1, 7, 6)).astype(int); x["S"] = s; label.append(x)
L = pd.concat(label); print("people", len(L), "| cases", L.y.sum(), "| prevalence J", round(100 * L[L.S == "J"].y.mean(), 2))
A = pd.read_csv(PRO + "/hyperuricemia_modeling_dataset.csv", low_memory=False); F = open(PRO + "/features_used.txt").read().split()
m = A[["SEQN", "HUA"]].merge(L[["SEQN", "y"]], on="SEQN", how="outer", indicator=True); print("same people:", (m._merge == "both").all(), "| same labels:", (m.HUA == m.y).all())
X = A[F].copy()
for c in X.columns:
    if not pd.api.types.is_numeric_dtype(X[c]): X[c] = X[c].astype("category")
y = A.HUA.astype(int).to_numpy(); J = (A.CYCLE == "J").to_numpy()
def test(a, b):
    p = lgb.LGBMClassifier(n_estimators=200, n_jobs=3, random_state=0, verbose=-1).fit(X.iloc[a], y[a]).predict_proba(X.iloc[b])[:, 1]; return p, y[b]
def measure_(p, z):
    o = np.log(p / (1 - p)); c = sm.GLM(z, np.ones((len(z), 1)), family=sm.families.Binomial(), offset=o).fit().params[0]
    return roc_auc_score(z, p), brier_score_loss(z, p), p.mean() / z.mean(), c, np.mean((p >= .2) & (z == 1)) - np.mean((p >= .2) & (z == 0)) * .25
idx = np.arange(len(y)); T = measure_(*test(idx[~J], idx[J])); R = []
for b in range(101, 121):
    a, c = train_test_split(idx, test_size=.2, stratify=y, random_state=b); R.append(measure_(*test(a, c)))
R = np.array(R); name = ["AUC", "Brier", "E/O", "CITL", "net benefit 0.20"]
for i, n in enumerate(name): print(f"{n:20s} temporal {T[i]:.4f} | mean of 20 random {R[:, i].mean():.4f} (range {R[:, i].min():.4f} to {R[:, i].max():.4f}) | difference {T[i] - R[:, i].mean():+.4f}")
print("TIME", round(time.time() - t0), "seconds")
