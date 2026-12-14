# Build 379 E1 analysis: tables from scanner output, exact witness recomputation, heuristic integer count
import sys, math
from fractions import Fraction
from math import comb, gcd
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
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
