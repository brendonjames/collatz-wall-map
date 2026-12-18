"""P0: fuel-gauge fits on the 53-stem child dataset (408's stems: 374 record setters K=8..60).
Within-stem demeaning, then pooled least squares L2 ~ a*L1 + features.  Reports within-stem R^2,
partial correlations, and coefficients in 'steps of own life' units (coef / coef_L1)."""
import sys, numpy as np, collections
sys.dont_write_bytecode=True
rows=[l.split() for l in open(sys.argv[1]) if not l.startswith('#')]
D=collections.defaultdict(list)
for r in rows:
    sid,b1,hpar,L1,Hp,Hm,A10,L2,b2=int(r[0]),int(r[1]),int(r[2]),int(r[3]),int(r[4]),float(r[5]),float(r[6]),int(r[7]),int(r[8])
    if L2<0: continue
    D[sid].append((L1,Hp,Hm,A10,hpar,L2))
print(f"stems {len(D)}, children {sum(len(v) for v in D.values())}")
def design(cols,hcut=None):
    X=[];Y=[]
    for sid,v in D.items():
        a=np.array(v,float)
        if len(a)<10: continue
        feats={'L1':a[:,0],'Hpeak':a[:,1],'Hmean':a[:,2],'A10':a[:,3],'hland':a[:,4]}
        if hcut is not None: feats['gate']=(a[:,4]>=hcut).astype(float)*1.0
        M=np.column_stack([feats[c] for c in cols]); M=M-M.mean(0); y=a[:,5]-a[:,5].mean()
        X.append(M);Y.append(y)
    return np.vstack(X),np.concatenate(Y)
def fit(cols,hcut=None):
    X,y=design(cols,hcut); c,*_=np.linalg.lstsq(X,y,rcond=None); r=y-X@c
    return 1-r.var()/y.var(),c
out=[]
base,_=fit(['L1'])
models=[['L1'],['L1','Hpeak'],['L1','Hmean'],['L1','A10'],['L1','Hmean','A10'],['L1','Hpeak','Hmean'],['L1','Hpeak','A10'],['L1','Hpeak','Hmean','A10']]
for m in models:
    R2,c=fit(m)
    print(f"{'+'.join(m):28s} within-stem R2 = {R2:.4f}  (+{R2-base:.4f} over L1)  coefs/L1 = "+', '.join(f'{n}:{ci/c[0]:.3f}' for n,ci in zip(m[1:],c[1:])))
best=None
for hc in range(0,25):
    R2,c=fit(['L1','Hpeak','gate'],hc)
    if best is None or R2>best[0]: best=(R2,hc,c)
print(f"L1+Hpeak+gate[h(b1)>=hcut]: best hcut={best[1]}  R2={best[0]:.4f}  gate worth {best[2][2]/best[2][0]:.2f} steps")
for hc in range(0,25):
    R2,c=fit(['L1','Hmean','gate'],hc)
    if hc in (5,10,12,14,15,16,18): print(f"   L1+Hmean+gate hcut={hc}: R2={R2:.4f} gate {c[2]/c[0]:.2f}")
# partial correlation of L2 with each feature given L1 (pooled demeaned)
X,y=design(['L1','Hpeak','Hmean','A10','hland'])
for i,n in enumerate(['Hpeak','Hmean','A10','hland'],1):
    Z=np.column_stack([X[:,0]]); 
    ry=y-Z@np.linalg.lstsq(Z,y,rcond=None)[0]; rx=X[:,i]-Z@np.linalg.lstsq(Z,X[:,i],rcond=None)[0]
    print(f"partial corr(L2, {n} | L1) = {np.corrcoef(ry,rx)[0,1]:.3f}")
