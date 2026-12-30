"""Pemeriksaan mandiri: tidak memakai kode notebook. Label dibuat ulang dari berkas .xpt; LightGBM dilatih ulang tanpa pipeline notebook."""
import sys, os, glob, time, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, brier_score_loss
import lightgbm as lgb, statsmodels.api as sm
P, PRO = sys.argv[1:3]; t0 = time.time(); D = P + "/Dataset/NHANES"; semua = os.listdir(D)
def baca(k, s):
    n = [x for x in semua if x.upper() == f"{k}_{s}.XPT"]; assert len(n) == 1, (k, s, n); return pd.read_sas(os.path.join(D, n[0]), format="xport")
label = []
for s in "EFGHIJ":
    x = baca("DEMO", s)[["SEQN", "RIAGENDR", "RIDAGEYR"]].merge(baca("BIOPRO", s)[["SEQN", "LBXSUA"]], on="SEQN", how="left").merge(baca("MCQ", s)[["SEQN", "MCQ160N"]], on="SEQN", how="left")
    if s == "J": x["LBXSUA"] = np.floor((0.9323 * x.LBXSUA + 0.2326) * 10 + 0.5) / 10
    x = x[(x.RIDAGEYR >= 20) & x.LBXSUA.notna() & ~(x.MCQ160N.round() == 1)]; x["y"] = (x.LBXSUA >= np.where(x.RIAGENDR == 1, 7, 6)).astype(int); x["S"] = s; label.append(x)
L = pd.concat(label); print("orang", len(L), "| kasus", L.y.sum(), "| prevalensi J", round(100 * L[L.S == "J"].y.mean(), 2))
A = pd.read_csv(PRO + "/hiperurisemia_siap_modeling.csv", low_memory=False); F = open(PRO + "/fitur_dipakai.txt").read().split()
m = A[["SEQN", "HUA"]].merge(L[["SEQN", "y"]], on="SEQN", how="outer", indicator=True); print("orang sama:", (m._merge == "both").all(), "| label sama:", (m.HUA == m.y).all())
X = A[F].copy()
for c in X.columns:
    if not pd.api.types.is_numeric_dtype(X[c]): X[c] = X[c].astype("category")
y = A.HUA.astype(int).to_numpy(); J = (A.SIKLUS == "J").to_numpy()
def uji(a, b):
    p = lgb.LGBMClassifier(n_estimators=200, n_jobs=3, random_state=0, verbose=-1).fit(X.iloc[a], y[a]).predict_proba(X.iloc[b])[:, 1]; return p, y[b]
def ukur(p, z):
    o = np.log(p / (1 - p)); c = sm.GLM(z, np.ones((len(z), 1)), family=sm.families.Binomial(), offset=o).fit().params[0]
    return roc_auc_score(z, p), brier_score_loss(z, p), p.mean() / z.mean(), c, np.mean((p >= .2) & (z == 1)) - np.mean((p >= .2) & (z == 0)) * .25
idx = np.arange(len(y)); T = ukur(*uji(idx[~J], idx[J])); R = []
for b in range(101, 121):
    a, c = train_test_split(idx, test_size=.2, stratify=y, random_state=b); R.append(ukur(*uji(a, c)))
R = np.array(R); nama = ["AUC", "Brier", "E/O", "CITL", "manfaat bersih 0,20"]
for i, n in enumerate(nama): print(f"{n:20s} temporal {T[i]:.4f} | rata-rata 20 acak {R[:, i].mean():.4f} (rentang {R[:, i].min():.4f} sampai {R[:, i].max():.4f}) | selisih {T[i] - R[:, i].mean():+.4f}")
print("WAKTU", round(time.time() - t0), "detik")
