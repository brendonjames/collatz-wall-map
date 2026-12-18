"""P0 (Build 432): the one-step shared-shift covariance of two neighbouring pieces, in closed form, and where it flips sign.
Tube (p, q, a), lambda = p/q, one open gap of width 1/p per unit period.  Shared shift u uniform on [0,1) (phase-averaged
version of the common digit).  For stretched pieces L = [0, A], R = [A+S, A+S+B]:
  loss_X(u) = |X + u  intersect  gaps|,  E loss = |X|/p,
  Cov(loss_L, loss_R) = int_L int_R f(y - x) dy dx,   f(d) = |G cap (G - d)| - 1/p^2 = max(0, 1/p - ||d||) - 1/p^2.  (PROVED)
Thin pieces: sign = sign f(S): positive iff ||S|| < 1/p - 1/p^2.  Bands for S in [0,1): bite [0, b), seesaw [b, 1-b], resonance (1-b, 1),
b = 1/p - 1/p^2.  Pre-stretch flip into resonance: s_flip = (1 - b)/lambda.
Finite pieces: exact piecewise-quadratic integral (Fractions); sister pairs born flanking a gap (space 1/p -> 1/q one step later),
lengths and space both grow by lambda per uncut step: first age at which the covariance turns positive."""
import sys
from fractions import Fraction as F
sys.dont_write_bytecode=True
def make(p):
    P=F(1,p)
    def f(d):
        r=d-(d.numerator//d.denominator); n=min(r,1-r); return max(F(0),P-n)-P*P
    # exact double integral via breakpoints: integrate g(d)=w(d) f(d), w = overlap-length of {y-x}: trapezoid on [S, S+A+B]
    def cov(A,S,B):
        lo,hi=S,S+A+B; m1,m2=S+min(A,B),S+max(A,B)
        def w(d):
            if d<=lo or d>=hi: return F(0)
            if d<=m1: return d-lo
            if d<=m2: return min(A,B)
            return hi-d
        # breakpoints of f: k, k +- P (and k +- 1/2 irrelevant: f linear between k+P and k+1-P? f const there) ; of w: lo,m1,m2,hi
        bps={lo,m1,m2,hi}
        k0=lo.numerator//lo.denominator-1
        for k in range(k0,int(hi)+2):
            for c in (F(k),F(k)+P,F(k)-P):
                if lo<c<hi: bps.add(c)
        bps=sorted(bps); tot=F(0)
        for x0,x1 in zip(bps,bps[1:]):   # integrand is a product of two linear pieces: Simpson exact for quadratics
            xm=(x0+x1)/2; tot+=(x1-x0)*(w(x0)*f(x0)+4*w(xm)*f(xm)+w(x1)*f(x1))/6
        return tot
    return f,cov
out=[]
def say(s): print(s); out.append(s)
for name,p,q,atoms in (('B32',9,8,[F(5,72),F(7,36),F(23,72),F(4,9)]),('B5',5,4,[F(3,20),F(2,5)])):
    lam=F(p,q); b=F(1,p)-F(1,p*p); f,cov=make(p)
    say(f"== {name}: p={p} q={q} lambda={lam}; bite band ||S|| < b = {b} = {float(b):.5f}; resonance S mod 1 > {1-b} ; s_flip = (1-b)/lambda = {(1-b)/lam} = {float((1-b)/lam):.5f}")
    # sanity: Var of a thin piece and the identity sum over a full period
    say(f"   check: integral of f over one period = {sum((f(F(i,1000)+F(1,2000)) for i in range(1000)),F(0))/1000} (midpoint sum; exact value 0)")
    # sister pairs: age j>=1: S_j = lambda^(j-1)/q, A_j = lambda^j lL, B_j = lambda^j lR  (uncut idealisation)
    for i,lL in enumerate(atoms):
        for lR in atoms[i:]:
            row=[]; first=None; cum=F(0)
            for j in range(1,40):
                S=lam**(j-1)/q; A=lam**j*lL; B=lam**j*lR
                if A+S+B>3: break
                c=cov(A,S,B); row.append(c)
                if c>0 and first is None: first=j
                if first is None: cum+=c
            say(f"   sisters {str(lL):>5},{str(lR):>5}: signs by age 1..{len(row)}: {''.join('+' if c>0 else ('-' if c<0 else '0') for c in row)}   first positive age = {first}   footprint at birth lambda(lL+lR)+1/q = {float(lam*(lL+lR)+F(1,q)):.4f}")
    # thin-pair flip age from the birth space 1/q
    j=1
    while lam**(j-1)/q<=1-b: j+=1
    say(f"   thin pair (lengths -> 0): space crosses into resonance at age {j}")
open('/mnt/project-files/pairchain432/raw/P0_kernel.txt','w').write('\n'.join(out)+'\n')
