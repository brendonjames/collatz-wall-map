"""Build 402 P0 + E2 (exact integers).
P0.1 the two merge notions, and the link:
  (a) affine merge: U_p(t) = #distinct (k(r), c(r)), c(r) = T^t(r), over r < 2^t; brute force over r (t <= 16) = state propagation;
  (b) residual bit-function merge: for prefix length rho, the function u -> (P_rho, ..., P_(rho+h-1)) of the upper bits u < 2^h, counted
      over the 2^rho prefixes.  PROVED: two prefixes give the same function for ALL horizons iff they have the same (k, c) (the parity-word
      map is a bijection of Z_2, so equal futures force p^k u + c = p^k' u + c' for all u).  At finite h the count can only be smaller.
  (c) 348's 51% / 0.7% is a third notion: T^s(x) = T^s(x + 2^k) for some s <= 64 (x < 2^16).  Reproduced here.
E2 fixed-(t, k) slices at t = 20: distinct c among the C(t, k) prefixes with k odd steps, against random occupancy of the attainable
  range (c in [cmin, cmax], c != 0 mod p for k >= 1): ratio observed / random.  < 1 = collisions beyond pigeonhole."""
import sys, math, json
from math import comb
sys.dont_write_bytecode = True
RAW = '/mnt/project-files/adjmerge402/raw'
out = []; say = lambda s: (out.append(s), print(s, flush=True))
def T(x, p, s=1): return (p * x + s) // 2 if x & 1 else x // 2
def states(p, t, s=1):
    S = {(0, 0)}
    for _ in range(t):
        N = set()
        for k, c in S:
            for x in (c, c + p ** k):
                N.add((k, x // 2) if x % 2 == 0 else (k + 1, (p * x + s) // 2))
        S = N
    return S
# P0.1 (a)
for p in (3, 5):
    for t in (8, 12, 16):
        brute = set()
        for r in range(2 ** t):
            x, k = r, 0
            for _ in range(t):
                if x & 1: k += 1
                x = T(x, p)
            brute.add((k, x))
        assert brute == states(p, t)
    say(f'P0.1a p = {p}: brute force over r < 2^t equals the distinct-state propagation at t = 8, 12, 16')
# P0.1 (b)
for p in (3, 5, 7, 9, 17):
    rho = 10; U = len(states(p, rho)); row = []
    S = sorted(states(p, rho))
    for h in (2, 4, 6, 8, 10):
        funcs = set()
        for k, c in S:
            f = []
            for u in range(2 ** h):
                x = p ** k * u + c; w = 0
                for j in range(h):
                    w |= (x & 1) << j; x = T(x, p)
                f.append(w)
            funcs.add(tuple(f))
        row.append(len(funcs))
    say(f'P0.1b p = {p:2d}, prefix length 10: affine states U = {U} ({1 - U/1024:.1%} merged); distinct residual bit functions at horizon h = 2,4,6,8,10: {row}')
    assert row[-1] <= U
# P0.1 (c)
for p in (3, 5):
    for k in (0, 8):
        died = 0
        for x in range(2 ** 16):
            a, b = x, x + 2 ** k; seen = {}
            ok = False
            A = [a]; B = [b]
            for _ in range(64): A.append(T(A[-1], p)); B.append(T(B[-1], p))
            if any(A[s_] == B[s_] for s_ in range(65)): died += 1
        say(f'P0.1c p = {p}, flip bit {k}: orbits of x and x + 2^{k} are equal at the same step within 64 steps (the wave death of 348) for {died}/65536 = {died/65536:.1%} of x < 2^16')
# E2
for p in (3, 5, 7, 9, 17):
    t = 20; S = states(p, t); byk = {}
    for k, c in S: byk.setdefault(k, []).append(c)
    rows = []
    for k in sorted(byk):
        cs = byk[k]; n = comb(t, k); d = len(cs); lo, hi = min(cs), max(cs)
        bins = (hi - lo + 1) if k == 0 else max(1, (hi - lo + 1) * (p - 1) // p)
        exp_d = bins * (1 - math.exp(-n / bins))
        rows.append((k, n, d, lo, hi, bins, exp_d))
    tot_d = sum(r[2] for r in rows); tot_e = sum(r[6] for r in rows)
    say(f'E2 p = {p:2d}, t = 20: distinct states {tot_d}, random-occupancy expectation {tot_e:.0f}, ratio {tot_d/tot_e:.4f}')
    for k, n, d, lo, hi, bins, e in rows:
        if k in (2, 4, 6, 8, 10, 12, 14, 16):
            say(f'    k = {k:2d}: prefixes {n:7d}, distinct c {d:7d} ({d/n:.3f} of prefixes), range [{lo}, {hi}] -> {bins} admissible bins; random expects {e:.0f}; observed/random {d/e:.4f}')
open(f'{RAW}/P0_E2.txt', 'w').write('\n'.join(out) + '\n')
