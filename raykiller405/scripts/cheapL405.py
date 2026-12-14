"""Build 405: lift cost of every modulus 3^L - 1 (L <= 160) relative to the current residue modulus (371's Mod, and Mod after L = 60).
Orders from complete factorizations of the cyclotomic pieces (sympy factorint; every factor re-checked by the order test below)."""
import json, math, sys
from sympy import factorint, cyclotomic_poly, divisors, primefactors
Mod = 39790525525565592960
o60 = 441727494120; Mod60 = Mod // math.gcd(Mod, o60) * o60
rows = []
for L in range(2, 161):
    f = {}
    for d in divisors(L):
        for p, e in factorint(int(cyclotomic_poly(d, 3)), limit=None).items(): f[p] = f.get(p, 0) + e
    o = 1
    for p, e in f.items():
        if p == 2: continue
        lam = (p - 1) * p**(e - 1); op = lam
        for q in primefactors(lam):
            while op % q == 0 and pow(2, op // q, p**e) == 1: op //= q
        o = o * op // math.gcd(o, op)
    odd = (3**L - 1); 
    while odd % 2 == 0: odd //= 2
    if pow(2, o, odd) != 1: print("ORDER FAIL", L, f); continue
    F0 = o // math.gcd(Mod, o); F1 = o // math.gcd(Mod60, o)
    rows.append((L, o, F0, F1))
    if F0 <= 10**7 or F1 <= 10**7: print(f'L = {L:3d}: o_L = {o}, lifts over 371 Mod: {F0}, over Mod*o60: {F1}', flush=True)
json.dump(rows, open('/mnt/project-files/raykiller405/raw/P0_cheapL.json', 'w'))
