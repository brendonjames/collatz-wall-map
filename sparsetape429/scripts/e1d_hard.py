"""Hard rows (both G and (2^n-1)/G > ~6e8): witness hunt by random k, w = k*M.
A hit PROVES a sparse tape exists; no hit leaves the row OPEN (expected count printed)."""
import sys, pickle, random, math
sys.dont_write_bytecode=True
random.seed(429)
hard=pickle.load(open('/tmp/e1hard.pkl','rb'))
best,hardp,sp=pickle.load(open('/tmp/e1best.pkl','rb'))
T=int(sys.argv[1])
def tailp(n):  # P(Bin(n,1/2) < n/5)
    return sum(math.comb(n,j) for j in range(0,(n+4)//5) if 5*j<n)/2**n
out={}
for n,G in sorted(hard):
    A=(1<<n)-1; M=A//G; bestw=None
    for _ in range(T):
        k=random.randrange(1,G); w=k*M; c=bin(w).count('1')
        if bestw is None or c<bestw: bestw=c
    exp=(G-1)*tailp(n)
    out[(n,G)]=bestw
    print(f"n={n} G~2^{G.bit_length()} best_sampled_ones={bestw} rho={bestw/n:.4f} sparse_witness={'YES' if 5*bestw<n else 'no'} expected_sparse_words~{exp:.3g}")
lean=[p for p in hardp if p not in sp]
print("pairs leaning on hard rows:",len(lean))
for p in sorted(lean):
    print(" ",p,[(n,G.bit_length(),out[(n,G)]) for n,G in hardp[p]], "exact best", best.get(p,(None,))[0])
