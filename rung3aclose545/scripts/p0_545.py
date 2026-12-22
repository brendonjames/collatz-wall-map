"""Build 545 P0: the intermediate-scale unrolling identity, and pointwise checks of the lattice cap.
(1) R_d(w + s 3^r) = sum_{|sigma| = r} W_sigma(w) R_(d-r)(w_sigma + s) for w in [-1, 0], any integer s, 1 <= r <= d  (exact recursion, floats);
(2) at random lattice points theta = w + s 3^r (3 not dividing s, 9 <= r <= d - 1), F_(d+1)(theta; u) / lam^(d+1) against E1's kappa_lat;
(3) the identity FAILS if the shift is not a multiple of 3 at some step (control: s 3^r + 1).
usage: p0_545.py E1.json OUT.txt"""
import sys, json, math, random
from fractions import Fraction as Fr
from functools import lru_cache
E = json.load(open(sys.argv[1])); LAM = E['lam']; KAP = E['kap']
# exact rational arguments (Fractions), reduced exactly by the periods (3 for the weights, 3^d for R_d) before any float is taken
a = lambda y: abs(2 * math.cos(math.pi * float(y % 3) / 3)); b = lambda y: abs(2 * math.cos(math.pi * float((y - 2) % 3) / 3))
def R(d, y):
    if d == 0: return 1.0
    y = y % 3 ** d
    return a(y) * R(d - 1, y / 3) + b(y) * R(d - 1, (y - 2) / 3)
def paths(w, r):
    """window paths of length r from w: list of (weight, endpoint)"""
    L = [(1.0, w)]
    for _ in range(r):
        L = [(wt * a(y), y / 3) for wt, y in L] + [(wt * b(y), (y - 2) / 3) for wt, y in L]
    return L
def F(d, th, u): return a(th) * R(d, th / 3) + b(th) * R(d, (th - 2) / 3 - u * 3 ** (d - 1))
out = []; say = lambda s: (print(s, flush=True), out.append(s))
random.seed(545); worst = 0.0; n = 0
for _ in range(5000):
    d = random.randint(2, 10); r = random.randint(1, d); s = random.randint(-3 ** (d + 1), 3 ** (d + 1)); w = -Fr(random.randrange(10**9), 10**9)
    lhs = R(d, w + s * 3 ** r); rhs = sum(wt * R(d - r, ys + s) for wt, ys in paths(w, r))
    worst = max(worst, abs(lhs - rhs) / max(1.0, abs(lhs))); n += 1
say(f'P0 (1) unrolling identity: {n} random (d, r, s, w) tuples, d = 2..10: max relative discrepancy {worst:.2e}  ({"PASS" if worst < 1e-11 else "FAIL"})')
# control: non-multiple-of-3 shift breaks the weights
random.seed(5451); bad = 0
for _ in range(500):
    d = random.randint(3, 9); r = random.randint(1, d); s = random.choice([1, 2, 4, 5]); w = -Fr(random.randrange(10**9), 10**9)
    lhs = R(d, w + s * 3 ** r + 1); rhs = sum(wt * R(d - r, ys + s + Fr(1, 3 ** r)) for wt, ys in paths(w, r))
    bad += abs(lhs - rhs) > 1e-9 * max(1, lhs)
say(f'P0 control: shift s 3^r + 1 (not a multiple of 3 at step 1), naive unrolling: {bad}/500 tuples disagree (must be most)')
# (2) pointwise lattice values (exact recursion), d = 10..13
random.seed(5452); best = 0.0; arg = None; cnt = 0
for _ in range(600):
    d = random.randint(10, 12); r = random.randint(9, d - 1); s = random.choice([x for x in range(-30, 31) if x % 3]); u = random.choice((1, 2))
    w = random.choice([-Fr(random.randrange(10**9), 10**9), Fr(0), Fr(-1), Fr(-1, 2), Fr(-1, 10**6), Fr(-1) + Fr(1, 10**6)])
    v = F(d, w + s * 3 ** r, u) / LAM ** (d + 1); cnt += 1
    if v > best: best, arg = v, (d, r, s, u, float(w))
say(f'P0 (2) {cnt} lattice points theta = w + s 3^r (3 not dividing s), d = 10..12: max F/lam^(d+1) = {best:.6f} at (d, r, s, u, w) = {arg}; certified cap {KAP:.6f}: {"PASS" if best <= KAP else "FAIL"}')
open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
