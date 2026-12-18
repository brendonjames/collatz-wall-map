"""Pairs with a divisor tape rho<0.0783: apply the sharper per-pair ceiling
yield <= l_max/(rho*Kb), l_max = floor(U/2) (PROVED: s = U-2l >= 0).  For survivors,
count exactly (a) the sparse residues S mod D (n-bit words of weight < n*rho_need that
are multiples of (2^n-1)/gcd(D,2^n-1)), (b) the words whose long-letter count could beat
the saddle, and give the HEURISTIC expected number of saddle-beating loops N_good*|S|/D."""
import sys, math, pickle, itertools
from fractions import Fraction as F
sys.dont_write_bytecode=True
SAD=4.2553
best,sG,sp=pickle.load(open('/tmp/e1g.pkl','rb'))
def nw_l(Kb,U,lmin):
    t=0
    for l in range(lmin,U//2+1):
        s=U-2*l; h=Kb-2*s-3*l
        if s<0 or h<0: continue
        t+=math.factorial(h+s+l)//(math.factorial(h)*math.factorial(s)*math.factorial(l))*2**l
    return t
tot=0
for P in sorted(P for P in best if best[P][0]<0.0783):
    Kb,U=P; rho,n,G=best[P]; lmax=U//2
    ceil=F(lmax)/(rho*Kb)
    if ceil<=SAD:
        print(f"{P} rho={rho} ceiling l_max/(rho Kb) = {float(ceil):.4f} <= {SAD}: DEAD (PROVED)"); continue
    D=2**Kb-3**U; A=(1<<n)-1; M=A//math.gcd(D,A)
    # sparse words: weight j with j/n*Kb ones per lap... yield = l/(ones per lap); ones/lap = j*Kb/n
    S=0; Sj={}
    for j in range(1,n):
        if F(lmax)/(F(j*Kb,n))<=SAD: break
        c=sum(1 for comb in itertools.combinations(range(n),j) if sum(1<<i for i in comb)%M==0)
        Sj[j]=c; S+=c
    E=0
    for j,c in Sj.items():
        lmin=math.floor(SAD*j*Kb/n)+1
        E+=nw_l(Kb,U,lmin)*c/D
    tot+=E
    print(f"{P} rho={rho} ceiling {float(ceil):.4f}: survives the ceiling. sparse residues by weight/{n}: {Sj}; words able to beat saddle: 2^{math.log2(max(1,nw_l(Kb,U,math.floor(SAD*min(j for j in Sj if Sj[j])*Kb/n)+1))):.1f}; expected saddle-beating loops {E:.3g}")
print(f"TOTAL expected saddle-beating loops, Kb<=250 (HEURISTIC): {tot:.3g}")
