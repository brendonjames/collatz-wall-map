"""Achievable gaps via live-window remainders (exact Fractions).  A window started at u
has remainder r = (3/2 - partial sum)(3/2)^len; it starts at r = 3/2, updates
r -> (3/2)(r - e), crosses when r <= 0, and can never cross once r >= 3 (drop it).
The start-0 window must stay live (r < 3): that is 'tau_0 can still exceed 3/2'.
State = (r0, sorted remainders of other live windows); identical states merged.
Cross-checks gapset430.py (word tree) on the shared range."""
import sys
from fractions import Fraction as F
sys.dont_write_bytecode=True
JMAX=int(sys.argv[1])
H=F(3,2)
front={(H,()):1}   # state -> number of words (multiplicity)
ach={}; width=[]
for i in range(JMAX):
    nf={}
    for (r0,ws),mult in front.items():
        for e in (0,1):
            nr0=H*(r0-e)
            if nr0>=3: continue
            nws=[H*(r-e) for r in ws]+[H*(H-e)]   # windows incl. the one starting at i
            if nr0<=0 or any(r<=0 for r in nws):
                ach[i+1]=ach.get(i+1,0)+mult; continue
            st=(nr0,tuple(sorted(r for r in nws if r<3)))
            nf[st]=nf.get(st,0)+mult
    front=nf; width.append(len(front))
forb=[j for j in range(1,JMAX+1) if j not in ach]
print("JMAX",JMAX,"max frontier states",max(width))
print("forbidden:",forb)
print("count_forbidden",len(forb))
