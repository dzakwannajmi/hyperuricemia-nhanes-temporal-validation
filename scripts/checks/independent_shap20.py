"""Independent check of SHAP rankings: LightGBM pred_contrib, without the shap library or the notebook pipeline."""
import sys, time, itertools, numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
import lightgbm as lgb; from joblib import Parallel, delayed; from scipy.stats import spearmanr
PRO = sys.argv[1]; t0 = time.time(); A = pd.read_csv(PRO + "/hyperuricemia_modeling_dataset.csv", low_memory=False); F = open(PRO + "/features_used.txt").read().split()
X = A[F].copy()
for c in F:
    if not pd.api.types.is_numeric_dtype(X[c]): X[c] = X[c].astype("category").cat.codes.astype(float)
X = X.to_numpy(float); y = A.HUA.astype(int).to_numpy(); S = A.CYCLE.to_numpy(); idx = np.arange(len(y))
def top_features(i): return np.abs(lgb.LGBMClassifier(n_estimators=200, n_jobs=1, random_state=0, verbose=-1).fit(X[i], y[i]).predict_proba(X[i], pred_contrib=True)[:, :-1]).mean(0)
cycle = [idx[S == s] for s in "EFGHIJ"]; measure = np.cumsum([len(i) for i in cycle])[:-1]; random = []
for b in range(20): random += np.split(np.random.default_rng(900 + b).permutation(idx), measure)
H = Parallel(n_jobs=9)(delayed(top_features)(i) for i in [idx] + cycle + random); high = np.argsort(-H[0])[:25]
import joblib
name=pd.Index(F); joblib.dump({"fingerprint":"independent","contents":[pd.Series(h,index=name) for h in H]},sys.argv[2]); print("TIME",round(time.time()-t0),"seconds")
