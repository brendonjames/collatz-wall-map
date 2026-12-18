"""Detour anatomy: every alive word = greedy prefix g[0..q-1] + a deviation at q.
For each deviation point q, follow ALL continuations (exact), record the depths j where
some continuation first crosses, and how long the detour can stay alive.
Overshoot (g_q = 0, put 1): crosses at once -> Delta = q+1.
Undershoot (g_q = 1, put 0): record its crossing set J(q) and lifetime."""
import sys
from fractions import Fraction as F
sys.dont_write_bytecode=True
JMAX=int(sys.argv[1]); H=F(3,2)
# greedy states
r=H; ws=[]; G=[]; states=[]
for i in range(JMAX+1):
    states.append((r,tuple(ws))); e=1 if r>=1 else 0; G.append(e)
    r=H*(r-e); ws=[x for x in (H*(w-e) for w in ws+[H]) if x<3]
def step(st,e):
    r0,ws=st; nr0=H*(r0-e)
    if nr0>=3: return 'dead'
    nws=[H*(w-e) for w in ws]+[H*(H-e)]
    if nr0<=0 or any(w<=0 for w in nws): return 'cross'
    return (nr0,tuple(sorted(w for w in nws if w<3)))
allJ={}; life=[]
for q in range(JMAX):
    e=1-G[q]; s=step(states[q],e)
    J=set(); front={s} if s not in ('dead','cross') else set()
    if s=='cross': J.add(q+1)
    d=q+1; last=q+1
    while front and d<JMAX:
        nf=set()
        for st in front:
            for b in (0,1):
                t=step(st,b)
                if t=='cross': J.add(d+1); last=d+1
                elif t!='dead': nf.add(t)
        front=nf; d+=1
        if front: last=d
    for j in J: allJ.setdefault(j,[]).append(q)
    if G[q]==1: life.append((last-q,q,sorted(J)))
forb=[j for j in range(1,JMAX) if j not in allJ]
print("forbidden (detour method):",forb)
print("undershoot detours: max lifetime",max(l[0] for l in life),"; lifetime histogram",sorted(set(l[0] for l in life)))
print("undershoot crossing offsets j-q observed:",sorted(set(j-q for _,q,J in life for j in J)))
print("examples:",life[:8])
