"""Certificate for Delta != 12, 15: the complete alive word tree to depth 16.
Every word listed with status: ALIVE (no window crossed, start-0 can still exceed 3/2),
CROSS@j (first crossing at length j), or DEAD (start 0 can no longer reach 3/2)."""
import sys
from fractions import Fraction as F
sys.dont_write_bytecode=True
H=F(3,2); D=int(sys.argv[1])
front=['']
def windows_cross(w):
    j=len(w)
    for u in range(j):
        if sum(F(int(w[s]))*F(2,3)**(s-u) for s in range(u,j))>=H: return True
    return False
def s0(w): return sum(F(int(c))*F(2,3)**s for s,c in enumerate(w))
for i in range(D):
    nf=[]
    for w in front:
        for b in '01':
            x=w+b; j=len(x)
            if not s0(x)+3*F(2,3)**j>H: print(f"{j:2d} DEAD   {x}"); continue
            if windows_cross(x): print(f"{j:2d} CROSS  {x}"); continue
            print(f"{j:2d} ALIVE  {x}"); nf.append(x)
    front=nf
