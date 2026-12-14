#!/usr/bin/env python3
"""Build 389 planted controls for the split sieve.  A plant is a synthetic right side V = 1 + sum of 7 DISTINCT powers
3^x whose residues mod 31104 copy a ghost state's pattern, with some exponents lifted (x = r + 31104 t, t >= 1) and the
last lifted exponent chosen 2-adically so that 2^20 | V.  Then V plays the role of Q 2^i (i = v2(V) >= 20).
V is stored as its exponent list (it has tens of millions of digits); the sieve reduces it mod each modulus.
The sieve must keep the plant's own split alive.  usage: plant389.py OUT.json"""
import sys, json, random
L7 = 31104
def plant(F, E, lifted_idx, seed, a1):
    random.seed(seed)
    xs = []; tt = []
    for k, r in enumerate(F):
        if k in lifted_idx[:-1]:
            t = random.randrange(1, 50); xs.append(r + L7 * t); tt.append(t)
        elif k not in lifted_idx: xs.append(r)
    # last lifted slot: r + 31104 t with 3^x == -(rest) (mod 2^42): search t over 2^33 lifts of the 2-adic log
    r = F[lifted_idx[-1]]
    rest = 1 + sum(3 ** x for x in list(E) + xs)
    MODQ = 2 ** 20
    target = (-rest) % MODQ
    # 3^(r + 31104 t) = 3^r * u^t with u = 3^31104 == 1 (mod 2^9): solve for t mod 2^11 bit by bit
    u = pow(3, L7, MODQ); base = pow(3, r, MODQ)
    if base % 2 ** 9 != target % 2 ** 9: return None, None
    t = 0
    for b in range(11):
        if base * pow(u, t, 2 ** (b + 10)) % 2 ** (b + 10) != target % 2 ** (b + 10): t += 1 << b
    if base * pow(u, t, MODQ) % MODQ != target: return None, None
    if t == 0: t = 2 ** 11
    xs.append(r + L7 * t); tt.append(t)
    assert len(set(list(E) + xs)) == len(E) + len(xs)
    return list(E) + xs, tt
out = []
F65 = [5, 6, 15, 15, 17, 18]; F683 = [5, 6, 10, 13, 13, 14, 15]
for (F, E, a1, lifted, seed, mres, ires) in [(F683, [], 1, [3], 1, 11, 15), (F683, [], 1, [2, 4], 2, 11, 15),
                                          (F683, [], 1, [0, 3, 6], 3, 31093, 26), (F65, [4], 0, [2, 5], 4, 6, 23)]:
    for sd in range(seed, seed + 2000):
        X, tt = plant(F, E, lifted, sd, a1)
        if X: break
    out.append([['M', a1, mres, 31104], E, ires, F, X, tt])
    print('plant', F, 'lifted slots', lifted, 'seed', sd, 'exponents', X, 't', tt)
json.dump({'states': out}, open(sys.argv[1], 'w'))
