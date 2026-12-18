"""E1 family/prime sweep: every q in {2^k-1, 2^k +- 2^j +- 1 : k<=21} U {primes <= PMAX},
q odd, 3 not| q: which contracting pairs (Kb<=250) have q | 2^Kb - 3^U.  Writes jobs for
the exact coset solver (mode C) for every q that divides at least one D."""
import sys, numpy as np, pickle
sys.dont_write_bytecode=True
PMAX=int(sys.argv[1])
pairs=[(Kb,U) for Kb in range(2,251) for U in range(1,Kb) if 3**U<2**Kb]
Kb=np.array([p[0] for p in pairs]); U=np.array([p[1] for p in pairs])
fam=set()
for k in range(3,22):
    fam.add((1<<k)-1)
    for j in range(1,k):
        for s1 in (1,-1):
            for s0 in (1,-1): fam.add((1<<k)+s1*(1<<j)+s0)
sv=np.ones(PMAX+1,bool); sv[:2]=False
for i in range(2,int(PMAX**.5)+1):
    if sv[i]: sv[i*i::i]=False
primes=set(np.nonzero(sv)[0].tolist())
cands=sorted(q for q in fam|primes if q>1 and q%2 and q%3)
hits={}
for q in cands:
    p2=np.ones(251,np.int64); p3=np.ones(160,np.int64)
    for i in range(1,251): p2[i]=p2[i-1]*2%q
    for i in range(1,160): p3[i]=p3[i-1]*3%q
    h=np.nonzero(p2[Kb]==p3[U])[0]
    if len(h): hits[q]=[pairs[i] for i in h]
pickle.dump(hits,open('/tmp/e1fam.pkl','wb'))
print(len(cands),"candidates;",len(hits),"divide some D; fam members hitting:",sum(1 for q in hits if q in fam),file=sys.stderr)
for q in sorted(hits): print("C 0",q)
