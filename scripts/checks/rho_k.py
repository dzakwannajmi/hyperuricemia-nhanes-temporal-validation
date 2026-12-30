import joblib,sys,itertools,numpy as np,pandas as pd
from scipy.stats import spearmanr
h=joblib.load(sys.argv[1])["contents"]; print(len(h),type(h[0]).__name__,len(h[0]))
U=h[0].sort_values(ascending=False).index; K=pd.concat(h[1:7],axis=1); K.columns=list("EFGHIJ")
def rho(T): 
    r=np.corrcoef(T.rank().to_numpy().T); i=np.triu_indices(r.shape[0],1); return r[i].mean()
R=[pd.concat(h[7+6*b:13+6*b],axis=1) for b in range((len(h)-7)//6)]
print("k | between cycles | random mean (min..max) | random lower | difference")
for k in (5,10,15,20,25,30,35,40,50,60,80,100,len(U)):
    t=U[:k]; a=rho(K.loc[t]); r=np.array([rho(x.loc[t]) for x in R]); print(f"{k:3d} | {a:.3f} | {r.mean():.3f} ({r.min():.3f}..{r.max():.3f}) | {(r<a).sum()}/{len(r)} | {a-r.mean():+.3f}")
# choices of the top 25 that do not depend on the E-I model: mean importance over the six per-cycle models, or over the random groups
for name,order in (("25 by mean of per-cycle models",K.mean(axis=1)),("25 by mean of random models",pd.concat(R,axis=1).mean(axis=1))):
    t=order.sort_values(ascending=False).index[:25]; a=rho(K.loc[t]); r=np.array([rho(x.loc[t]) for x in R]); print(name,f"{a:.3f} | {r.mean():.3f} ({r.min():.3f}..{r.max():.3f}) | {(r<a).sum()}/{len(r)}","| different members:",sorted(set(t)^set(U[:25])))
t=U[:25]; d=(K.loc[t].rank(ascending=False)); random=pd.concat([x.loc[t].rank(ascending=False).set_axis(range(6),axis=1) for x in R],axis=1)
z=pd.DataFrame({"importance":h[0][t].round(3),**{c:d[c].astype(int) for c in d},"sd cycles":d.std(axis=1).round(1),"sd random":np.mean([x.loc[t].rank(ascending=False).std(axis=1) for x in R],axis=0).round(1)}); print(z.to_string())
