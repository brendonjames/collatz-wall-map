"""Rigorous per-pair verdict over ALL rows (every n<=1000, every G_n, not just primitive):
min tape density over all divisors q of D with period <= 1000, exact except 'hard' G."""
import sys, pickle, collections
from fractions import Fraction as F
sys.dont_write_bytecode=True
S=pickle.load(open('/tmp/e1G.pkl','rb')); hard=set(G for n,G in pickle.load(open('/tmp/e1Ghard.pkl','rb')))
rho={}
for l in open(sys.argv[1]):
    p=l.split()
    if p[0]=='C': rho[int(p[2])]=F(int(p[4]),int(p[3]))
    else:
        n,M,m=int(p[1]),int(p[2]),int(p[3]); rho[((1<<n)-1)//M]=F(m,n) if m<254 else None
best={}; sparseG=collections.defaultdict(set); hardpairs=collections.defaultdict(set)
for l in open(sys.argv[2]):
    if l[0]=='#': continue
    Kb,U,n,G=map(int,l.split()); P=(Kb,U)
    if G in hard: hardpairs[P].add(G); continue
    r=rho[G]
    if r is not None and (P not in best or r<best[P][0]): best[P]=(r,n,G)
    if r is not None and r<F(1,5): sparseG[P].add(G)
sp=[P for P in best if best[P][0]<F(1,5)]; vs=[P for P in best if best[P][0]<0.0783]
print(f"distinct G {len(S)}; exact {len(rho)}; hard {len(hard)}")
print(f"pairs with exact sparse divisor (rho<1/5): {len(sp)}; with rho<0.0783: {len(vs)}")
print("rho<0.0783 pairs:",sorted((P,str(best[P][0]),best[P][1]) for P in vs))
lean=[P for P in hardpairs if P not in sp]
print(f"pairs not sparse in exact rows but touching hard G: {len(lean)}")
hist=collections.Counter(best[P][0] for P in sp)
print("histogram:",sorted((float(k),str(k),v) for k,v in hist.items()))
pickle.dump((best,dict(sparseG),sp),open('/tmp/e1g.pkl','wb'))
