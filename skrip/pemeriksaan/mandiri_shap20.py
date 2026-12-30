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
for b in range(20): acak += np.split(np.random.default_rng(900 + b).permutation(idx), ukuran)
H = Parallel(n_jobs=9)(delayed(penting)(i) for i in [idx] + siklus + acak); atas = np.argsort(-H[0])[:25]
import joblib
nama=pd.Index(F); joblib.dump({"sidik":"mandiri","isi":[pd.Series(h,index=nama) for h in H]},sys.argv[2]); print("WAKTU",round(time.time()-t0),"detik")
