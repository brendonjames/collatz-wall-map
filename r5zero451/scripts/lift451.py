"""Build 451 E2 (light): lift Build 420's zero-sector witnesses from clock 4608 to clock 18432 and test every lift on all
18432 lenses (exact modular powers).  Lenses at 18432: the 14 odd lenses of 4608 plus 12289 (ord3 512) and 147457 (ord3 18432),
and the 2-adic lens mod 2^13 (3-clock 2^11 | 18432).  The left side 2^9(2^a - 1) is read with a as a residue mod 18432
(every odd lens has ord_p(2) | 18432); the 2-adic lens reads -512 (a >= 1458)."""
import itertools, json
E = 18432
ODD = [5, 7, 13, 17, 19, 37, 73, 97, 193, 257, 577, 769, 1153, 18433, 12289, 147457]
for p in ODD: assert pow(3, E, p) == 1 and pow(2, E, p) == 1
LENS = ODD + [1 << 13]
def ok(a, X, C):
    for m in LENS:
        lhs = (-512) % m if m == 8192 else (pow(2, a + 9, m) - 512) % m
        s = sum(pow(3, x, m) * (pow(3, c, m) - 1) for x, c in zip(X, C)) % m
        if s != lhs % m: return False
    return True
W = {0: ((0, 3464, 2040), (1464, 3456, 3144)), 1152: ((4176, 3744, 869), (1152, 4032, 4032))}
out = {}
for a0, (X0, C0) in W.items():
    # sanity: the 4608 witness passes the 4608 lenses
    surv = []
    for a in [a0 + 2304 * k for k in range(8)]:  # every a mod 18432 in the class (at 4608 the class is a mod 2304)
        for kx in itertools.product(range(4), repeat=3):
            X = tuple(x + 4608 * k for x, k in zip(X0, kx))
            for kc in itertools.product(range(4), repeat=3):
                C = tuple(c + 4608 * k for c, k in zip(C0, kc))
                if ok(a, X, C): surv.append((a, X, C))
    out[a0] = surv
    print(f'class a = {a0} mod 2304: lifts of the 4608 witness tested on all 18432 lenses: {len(surv)} survive', surv[:3])
json.dump({str(k): v for k, v in out.items()}, open('raw/E2_lift18432.json', 'w'))
