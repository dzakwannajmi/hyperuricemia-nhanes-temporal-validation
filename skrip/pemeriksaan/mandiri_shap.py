"""Pemeriksaan mandiri urutan SHAP: LightGBM pred_contrib, tanpa pustaka shap dan tanpa pipeline notebook."""
import sys, time, itertools, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
import lightgbm as lgb; from joblib import Parallel, delayed; from scipy.stats import spearmanr
PRO = sys.argv[1]; t0 = time.time(); A = pd.read_csv(PRO + "/hiperurisemia_siap_modeling.csv", low_memory=False); F = open(PRO + "/fitur_dipakai.txt").read().split()
X = A[F].copy()
for c in F:
    if not pd.api.types.is_numeric_dtype(X[c]): X[c] = X[c].astype("category").cat.codes.astype(float)
X = X.to_numpy(float); y = A.HUA.astype(int).to_numpy(); S = A.SIKLUS.to_numpy(); idx = np.arange(len(y))
def penting(i): return np.abs(lgb.LGBMClassifier(n_estimators=200, n_jobs=1, random_state=0, verbose=-1).fit(X[i], y[i]).predict_proba(X[i], pred_contrib=True)[:, :-1]).mean(0)
siklus = [idx[S == s] for s in "EFGHIJ"]; ukuran = np.cumsum([len(i) for i in siklus])[:-1]; acak = []
for b in range(10): acak += np.split(np.random.default_rng(900 + b).permutation(idx), ukuran)
H = Parallel(n_jobs=4)(delayed(penting)(i) for i in [idx] + siklus + acak); atas = np.argsort(-H[0])[:25]
def rho(kel, k): return np.mean([spearmanr(a[k], b[k])[0] for a, b in itertools.combinations(kel, 2)])
for n, k in (("25 teratas", atas), ("semua", np.arange(len(F)))):
    r = [rho(H[7 + 6 * b:13 + 6 * b], k) for b in range(10)]; print(f"{n:11s} antar siklus {rho(H[1:7], k):.3f} | kelompok acak {np.mean(r):.3f} (rentang {min(r):.3f} sampai {max(r):.3f})")
print("lima teratas:", [F[i] for i in atas[:5]], "| peringkat kreatinin per siklus:", [int((-h).argsort().tolist().index(F.index("LBXSCR"))) + 1 for h in H[1:7]]); print("WAKTU", round(time.time() - t0), "detik")
