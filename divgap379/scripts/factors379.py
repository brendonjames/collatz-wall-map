# Build 379: factor table |2^L - m^U| for 1<=L<=Lmax, 0<=U<=L (exact, sympy factorint)
import sys
from sympy import factorint
m=int(sys.argv[1]); Lmax=int(sys.argv[2]); out=sys.argv[3]
with open(out,'w') as f:
    for L in range(1,Lmax+1):
        for U in range(0,L+1):
            D=abs(2**L-m**U)
            fa=factorint(D)
            # self-check
            P=1
            for p,e in fa.items(): P*=p**e
            assert P==D
            f.write(f"{L} {U} {len(fa)} "+" ".join(f"{p} {e}" for p,e in sorted(fa.items()))+"\n")
print("ok",m,Lmax)
