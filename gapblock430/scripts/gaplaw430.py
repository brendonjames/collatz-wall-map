"""Exact joint law of (T_cell, Delta) under uniform parity bits (= uniform k0 mod 2^n).
Phase 1: crossing-free words, state = live windows (age, remainder r), r -> (3/2)(r - e),
  a window crosses when r <= 0, is dropped once r >= 3.  Count words per state exactly.
Phase 2: at the first crossing (time n = T_cell), Delta = largest age of any window that
  EVER crosses; earlier-started live windows are followed with uniform bits for up to
  L more steps (unresolved mass reported; it is < 2^-L times the live mass).
Outputs P(T_cell=n, Delta=j) as exact rationals (floats printed), the conditional law
  pi_n(j) = P(Delta=j | T_cell=n), c_open fits and E[(3/4)^Delta]."""
import sys, json
from fractions import Fraction as F
from functools import lru_cache
sys.dont_write_bytecode=True
N=int(sys.argv[1]); L=int(sys.argv[2]); H=F(3,2)
@lru_cache(maxsize=None)
def phase2(wins, best, steps):
    """wins: tuple of (age, r) live, all ages > best. returns dict best_age->prob, plus 'open'."""
    if not wins: return {best:F(1)}
    if steps==0: return {('open',best):F(1)}
    out={}
    for e in (0,1):
        nb=best; nw=[]
        for a,r in wins:
            r2=H*(r-e)
            if r2<=0: nb=max(nb,a)
            elif r2<3: nw.append((a,r2))
        nw=tuple(sorted((a,r) for a,r in nw if a>nb))
        for k,v in phase2(nw,nb,steps-1).items(): out[k]=out.get(k,0)+v/2
    return out
D={():1}; joint={}; nstates=[]
for n in range(N):
    nd={}
    for st,c in D.items():
        for e in (0,1):
            wins=[(a+1,H*(r-e)) for a,r in st]+[(1,H*(H-e))]
            cr=[a for a,r in wins if r<=0]
            live=[(a,r) for a,r in wins if 0<r<3]
            if cr:
                best=max(cr)
                rest=tuple(sorted((a,r) for a,r in live if a>best))
                for k,v in phase2(rest,best,L).items():
                    joint[(n+1,k)]=joint.get((n+1,k),0)+F(c,2**(n+1))*v
            else:
                key=tuple(sorted(live)); nd[key]=nd.get(key,0)+c
    D=nd; nstates.append(len(D))
print("phase-1 states per depth:",nstates)
op=sum(v for (n,k),v in joint.items() if isinstance(k,tuple))
print("unresolved (open) mass:",float(op))
surv=1-sum(v for v in joint.values())
print(f"P(T_cell > {N}) = {float(surv):.10g};  times (4/3)^N = {float(surv*F(4,3)**N):.8f}")
res={}
for n in range(10,N+1):
    tot=sum(v for (m,k),v in joint.items() if m==n)
    pi={k:v/tot for (m,k),v in joint.items() if m==n and not isinstance(k,tuple)}
    E=sum(F(3,4)**k*p for k,p in pi.items())
    res[n]=(float(E),sum(k*p for k,p in pi.items()))
    if n in (10,15,20,25,30,35,40,45,50,55,60) and n<=N:
        print(f"n={n}: E[(3/4)^Delta | T_cell=n] = {float(E):.8f}  mean Delta = {float(sum(k*p for k,p in pi.items())):.5f}  pi(2..16) = {[round(float(pi.get(j,0)),5) for j in range(2,17)]}")
# T* survival
for t in (20,30,40):
    if t+20<=N:
        pt=sum(v for (n,k),v in joint.items() if not isinstance(k,tuple) and n-k>t)+surv   # T*>t
        print(f"P(T*>{t})*(4/3)^{t} ~ {float(pt*F(4,3)**t):.6f}   (cells with T_cell>N counted as T*>t)")
json.dump({str(k):float(v) for k,v in joint.items() if not isinstance(k[1],tuple)},open(sys.argv[3],'w'))
