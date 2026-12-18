"""Per contracting pair: sparsest exact tape over all divisors with period <= NMAX."""
import sys, pickle, collections
from fractions import Fraction as F
sys.dont_write_bytecode=True
new=pickle.load(open('/tmp/e1new.pkl','rb'))
hard=set(pickle.load(open('/tmp/e1hard.pkl','rb')))
res={}
for l in open(sys.argv[1]):
    p=l.split()
    if p[0]=='C':
        n,G,d,m=int(p[1]),int(p[2]),int(p[3]),int(p[4]); res[(n,G)]=F(m,d)
    else:
        n,M,m=int(p[1]),int(p[2]),int(p[3]); G=((1<<n)-1)//M; res[(n,G)]=F(m,n) if m<254 else None
best={};hardp=collections.defaultdict(list)
pairs=set()
for Kb,U,n,G,L in new:
    pairs.add((Kb,U))
    if (n,G) in hard: hardp[(Kb,U)].append((n,G)); continue
    r=res[(n,G)]
    if r is not None and ((Kb,U) not in best or r<best[(Kb,U)][0]): best[(Kb,U)]=(r,n,G)
tot=sum(1 for Kb in range(2,251) for U in range(1,Kb) if 3**U<2**Kb)
sp=[k for k,v in best.items() if v[0]<F(1,5)]
vs=[k for k,v in best.items() if v[0]<0.0783]
print(f"contracting pairs Kb<=250: {tot}; with some divisor of period<=1000: {len(pairs)}")
print(f"pairs with an exact tape rho<1/5: {len(sp)};  rho<0.0783: {len(vs)}")
print(f"pairs whose verdict leans on unsolved hard rows (no exact sparse found): {sum(1 for p in hardp if p not in sp)}")
dist=collections.Counter(best[p][0] for p in sp)
print("density histogram (rho<1/5):",sorted((str(k),v) for k,v in dist.items()))
# smallest-Kb examples and the all-time sparsest
for p in sorted(sp)[:12]: print(" ",p,best[p][0],"period",best[p][1],"G",best[p][2])
print("sparsest overall:",sorted(sp,key=lambda p:(best[p][0],p))[:10], [str(best[p][0]) for p in sorted(sp,key=lambda p:(best[p][0],p))[:10]])
pickle.dump((best,dict(hardp),sp),open('/tmp/e1best.pkl','wb'))
