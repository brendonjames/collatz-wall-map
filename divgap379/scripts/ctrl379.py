# Build 379: P0 premise checks + controls + harness self-test (exact arithmetic throughout)
import sys, random, subprocess, os
from fractions import Fraction
from math import gcd, comb
sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0])))
from check379 import NU, parse, word
W=sys.argv[1]  # work dir with binaries and factor tables
def T(x,m): return (m*x+1)/2 if x.denominator%2==1 and (x.numerator%2)!=0 else x/2
def parity(x): return x.numerator%2  # denominators odd here
def orbit(x,m,Lmax=60):
    x0=x; w=[]
    for L in range(1,Lmax+1):
        c=parity(x); w.append(c); x = (m*x+1)/2 if c else x/2
        if x==x0: return L,w
    return None,None
print("== P0.1 rotation invariance of D_red (proof in build379.md; numeric check) ==")
random.seed(379)
for m in (3,5,7,4):
    fails=0; tests=0
    for _ in range(3000):
        L=random.randint(2,40); w=[random.randint(0,1) for _ in range(L)]
        N,U=NU(w,m); D=2**L-m**U
        if D==0: fails+=1; tests+=1; continue
        dr={abs(D)//gcd(N,abs(D))}
        for k in range(1,L):
            wk=w[k:]+w[:k]; Nk,_=NU(wk,m); dr.add(abs(D)//gcd(Nk,abs(D)))
            # identity 2N(σw) = m^{w0} N(w) + w0 D
        w1=w[1:]+w[:1]; N1,_=NU(w1,m); idok = (2*N1 == (m if w[0] else 1)*N + w[0]*D)
        tests+=1
        if len(dr)>1 or not idok: fails+=1
    print(f"m={m}: words tested {tests}, rotation-invariance or identity failures {fails}")
print("\n== P0 premise numbers ==")
for (L,U) in [(8,5),(19,12),(27,17),(46,29)]:
    D=2**L-3**U; print(f"(L,U)=({L},{U}) D=2^L-3^U={D}  C(L,U)/L={Fraction(comb(L,U),L)}")
print("smallest D_red>1 possible on 3x+1: D coprime to 6 so D_red>=5; on 5x+1 coprime to 10 so D_red>=3")
print("\n== Controls: known cycles and rational ghosts ==")
for m,x in [(3,Fraction(-1)),(3,Fraction(-5)),(3,Fraction(-17)),(3,Fraction(1)),(5,Fraction(1)),(5,Fraction(13)),(5,Fraction(17)),(5,Fraction(-1)),
            (3,Fraction(19,5)),(3,Fraction(251,13)),(3,Fraction(5,23)),(3,Fraction(19,101)),(3,Fraction(31,101)),(3,Fraction(76,5))]:
    L,w=orbit(x,m)
    if L is None: print(f"m={m} x={x}: no cycle within 60 steps"); continue
    N,U=NU(w,m); D=2**L-m**U; xr=Fraction(N,D)
    # least-rotation representative and its D_red (rotation invariant)
    rots=[w[k:]+w[:k] for k in range(L)]; rep=min(rots, key=lambda v:''.join(map(str,v)))
    Nr,_=NU(rep,m); Dr=abs(D)//gcd(Nr,abs(D))
    print(f"m={m} x={x}: cycle L={L} U={U} word {''.join(map(str,w))} D={D} N/D={xr} (== x: {xr==x}); necklace D_red={Dr}; side={'P' if D>0 else 'N'}")
print("\n== Same word, two rings: the conjugacy pairs (3x+1 ghost <-> 5x+1 integer) ==")
for xg,xi in [(Fraction(5,23),Fraction(1)),(Fraction(19,101),Fraction(13)),(Fraction(31,101),Fraction(17))]:
    L3,w3=orbit(xg,3); L5,w5=orbit(xi,5)
    same = any(w3==w5[k:]+w5[:k] for k in range(L5)) if L3==L5 else False
    U=sum(w3); print(f"3x+1 {xg} (L={L3}) and 5x+1 {xi} (L={L5}): same necklace={same}; D3=2^{L3}-3^{U}={2**L3-3**U}, D5=2^{L3}-5^{U}={2**L3-5**U}")
print("\n== C1: the 4/2 ring (m=4, carry-free) ==")
for L in range(2,13,2):
    U=L//2; print(f"L={L} U={U}: D=2^L-4^U={2**L-4**U}  -> denominator vanishes: every word of weight L/2 has no x0 at all")
w=[0,1,1,0,1]; N,U=NU(w,4); D=2**5-4**U
print(f"m=4 word 01101: D={D} gcd(D,2)={gcd(D,2)}; D_red over rotations:",
      sorted({abs(D)//gcd(NU(w[k:]+w[:k],4)[0],abs(D)) for k in range(5)}), "(invariance needs gcd(D,2m)=1; it breaks)")
print("\n== Harness self-test ==")
# (a) corrupted factor table must be refused
bad=os.path.join(W,'fac3_bad.txt')
with open(os.path.join(W,'fac3.txt')) as f, open(bad,'w') as g:
    for line in f:
        if line.startswith('19 12 '): line='19 12 2 23 1 313 1\n'
        g.write(line)
r=subprocess.run([os.path.join(W,'dg'),'3','19','19',bad,'2'],capture_output=True,text=True)
print(f"(a) corrupted factor (311->313) at L=19: exit code {r.returncode}, stderr: {r.stderr.strip()}")
# (b) planted fake integer hit must be caught by the map re-run
r=subprocess.run([os.path.join(W,'dg_plant'),'3','12','12',os.path.join(W,'fac3.txt'),'2'],capture_output=True,text=True)
open(os.path.join(W,'plant.txt'),'w').write(r.stdout)
st,ints=parse(os.path.join(W,'plant.txt'))
for (L,s,b,U,N,D) in ints:
    w=word(b,L); x=Fraction(N,D) if s=='P' else Fraction(-N,D)
    ok = x.denominator==1 and orbit(x,3,L)[0] is not None
    print(f"(b) planted hit L={L} word {''.join(map(str,w))}: scanner says integer; exact x0={x}; verified cycle={ok}  -> caught={not ok}")
