import sys; sys.dont_write_bytecode=True
from math import gcd
L={'H':(1,0,0),'S':(2,1,1),'L':(3,2,5),'l':(3,2,9)}
def xw(w):
    k=u=C=0
    for ch in w:
        kk,uu,c=L[ch]; C=3**uu*C+c*2**k; k+=kk; u+=uu
    return C,2**k-3**u,k,u
C,D,k,u=xw(sys.argv[1]); g=gcd(C,D); Dp=D//g; a=C//g
r=(-a)%Dp; r0=r; m=d=0
while True:
    d+=1
    if r&1: m+=1; r=(r+Dp)//2
    else: r//=2
    if r==r0: break
print(f"word {sys.argv[1]} (Kb,U)=({k},{u}) D={D} reduced denom {Dp} tape ones/period {m}/{d}")
