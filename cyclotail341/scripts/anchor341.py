"""Build 341 E2: chasing 2^8's class.  n = 8 mod ord72 is the only class (n >= 5) where the L = 72 fold allows weight < 38.
Lift that class through other moduli: for each lift n = 8 + ord72*u mod lcm(ord72, ord_L), bound S3(2^n mod 3^L - 1);
every lift except the one containing n = 8 itself should need large weight, pushing a low-weight counterexample to n = 8 mod lcm."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__)); from lib341 import *
o72 = ord2(factor_3L(72))[0]
base_mod = o72; base_n = 8
for L in (54, 108):
    oL = ord2(factor_3L(L))[0]; M = 3**L - 1; lc = lcm(base_mod, oL); lifts = lc // base_mod
    print(f'L = {L}: ord = {oL}; lcm with current modulus {base_mod} = {lc}; lifts = {lifts}', flush=True)
    if lifts > 30_000_000: print('  too many lifts, stop'); break
    step = pow(2, base_mod, M); X = pow(2, base_n + lc, M)   # representative n >= 5
    best = []; 
    for u in range(lifts):
        s = S3fast(X, L); n = (base_n + base_mod * u) % lc
        best.append((s, n)); X = X * step % M
    best.sort()
    print(f'  smallest S3 over lifts: {best[:4]}  (the n = 8 lift has S3 {S3(256)})', flush=True)
    others = [b for b in best if b[1] != 8 % lc]
    print(f'  => n = 8 mod {base_mod} and n != 8 mod {lc}  forces wt3 >= {others[0][0]}', flush=True)
    base_mod = lc
