# Build 379 E1 analysis: tables from scanner output, exact witness recomputation, heuristic integer count
import sys, math
from fractions import Fraction
from math import comb, gcd
sys.path.insert(0, sys.argv[0].rsplit('/',1)[0])
from check379 import parse, word, NU
def mob(n):
    r=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0: return 0
            r=-r
        p+=1
    return -r if n>1 else r
def P(L,U):
    g=gcd(L,U); return sum(mob(d)*comb(L//d,U//d) for d in range(1,g+1) if g%d==0)//L
m=int(sys.argv[1]); files=sys.argv[2:]
st={}; ints=[]; NZ={}
for fn in files:
    a,b=parse(fn); st.update(a); ints+=b; NZ.update(parse.nz)
Ls=sorted({k[0] for k in st})
ws=lambda b,L:''.join(map(str,word(b,L)))
print(f"# E1 tables, {m}x+1, L = {Ls[0]}..{Ls[-1]}")
for side,name in (('P','positive side, 2^L > m^U'),('N','negative side, 2^L < m^U')):
    print(f"\n## {name}\n")
    print("| L | necklaces | integer | expected integer Σ P(L,U)/|D| | min D_red>1 (count) | witness word, x0 | max gcd (non-int) | log2 maxgcd / log2 |D| | closest ‖x_k‖ to any integer (orbit) | closest |x_k| to a NONZERO integer (orbit) | gcd>1 share |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    cum_e=0.0
    for L in Ls:
        f=st[(L,side)]; cnt=int(f[0])
        e=sum(P(L,U)/abs(2**L-m**U) for U in range(1,L+1) if (2**L>m**U)==(side=='P'))
        cum_e+=e
        if f[2]=='-':
            print(f"| {L} | {cnt} | {f[1]} | {e:.3g} | – | – | – | – | – | – | – |"); continue
        Dr=int(f[2]); b=int(f[4]); U=int(f[5]); w=word(b,L); N,U2=NU(w,m); D=2**L-m**U
        x=Fraction(N,D); assert x.denominator==Dr and U2==U
        g=int(f[6]); gb=int(f[7]); gU=int(f[8]); gD=abs(2**L-m**gU)
        Ng,_=NU(word(gb,L),m); assert gcd(Ng,gD)==g
        r,Dd=int(f[14]),int(f[15]); k=int(f[18]); ob=int(f[16]); wo=word(ob,L); wk=wo[k:]+wo[:k]
        Nk,_=NU(wk,m); assert min(Nk%Dd,Dd-Nk%Dd)==r
        z=NZ[(L,side)]; zr,zD,zq,zb,zU,zk=int(z[0]),int(z[1]),int(z[2]),int(z[3]),int(z[4]),int(z[5])
        wz=word(zb,L); wz=wz[zk:]+wz[:zk]; Nz,_=NU(wz,m); ax=Fraction(Nz,zD); assert ax.numerator//ax.denominator==zq
        sx = '' if side=='P' else '-'
        print(f"| {L} | {cnt:,} | {f[1]} | {e:.3g} | {Dr} ({f[3]}) | {ws(b,L)}, {x} | {g:,} | {math.log2(g)/math.log2(gD):.3f} | {r}/{Dd} = {r/Dd:.3g} | {zr}/{zD} = {zr/zD:.3g} at x={sx}{ax} | {int(f[13])/max(cnt-int(f[1]),1):.3f} |")
    print(f"\ncumulative expected integer count (all L listed): {cum_e:.4f}")
print("\n## integer cycles found (each map-verified in check379)\n")
for (L,s,b,U,N,D) in sorted(ints):
    x = N//D if s=='P' else -(N//D)
    print(f"- L={L} side={s} word {ws(b,L)} x0={x}")
