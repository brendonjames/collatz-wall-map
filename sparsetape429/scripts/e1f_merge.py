import sys, pickle
from fractions import Fraction as F
sys.dont_write_bytecode=True
hits=pickle.load(open('/tmp/e1fam.pkl','rb'))
best,hardp,sp=pickle.load(open('/tmp/e1best.pkl','rb'))
rows={}
for l in open(sys.argv[1]):
    _,_,q,d,m,r=l.split(); rows[int(q)]=(F(int(m),int(d)),int(d),int(r))
sparseq=sorted((v[0],q,v[1]) for q,v in rows.items() if v[0]<F(1,5))
print("hitting candidates with a sparse coset (rho<1/5):",len(sparseq))
for rho,q,d in sparseq: print(f"  q={q} period={d} rho={rho} pairs={len(hits[q])} first={hits[q][:4]}")
newp=set()
for rho,q,d in sparseq:
    for p in hits[q]:
        if p not in sp: newp.add((p,q))
print("pairs with sparse divisor NOT already found by the period<=1000 sieve:",sorted(newp))
longp=[(q,rows[q][1]) for q in rows if rows[q][1]>1000]
print("hitting candidates with period >1000:",len(longp),"; min rho among them:",min(rows[q][0] for q,_ in longp) if longp else None)
mx=min((rows[q][0],q) for q,_ in longp)
print("  sparsest long-period candidate:",mx, float(mx[0]))
