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
for b in range(10): random += np.split(np.random.default_rng(900 + b).permutation(idx), measure)
H = Parallel(n_jobs=4)(delayed(top_features)(i) for i in [idx] + cycle + random); high = np.argsort(-H[0])[:25]
def rho(placements, k): return np.mean([spearmanr(a[k], b[k])[0] for a, b in itertools.combinations(placements, 2)])
for n, k in (("top 25", high), ("all", np.arange(len(F)))):
    r = [rho(H[7 + 6 * b:13 + 6 * b], k) for b in range(10)]; print(f"{n:11s} between cycles {rho(H[1:7], k):.3f} | random groups {np.mean(r):.3f} (range {min(r):.3f} to {max(r):.3f})")
print("top five:", [F[i] for i in high[:5]], "| rank of creatinine by cycle:", [int((-h).argsort().tolist().index(F.index("LBXSCR"))) + 1 for h in H[1:7]]); print("TIME", round(time.time() - t0), "seconds")
