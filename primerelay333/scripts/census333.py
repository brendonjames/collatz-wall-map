#!/usr/bin/env python3
"""P0 censuses, exact.
 P0.1  all 0 <= i < j <= N with 2^i + 2^j in C_5 (base-5 digits in {0,1}); also 2^n in C_5 (one bit) for n <= N.
 P0.2  all i < j < k <= N with 2^i + 2^j + 2^k = 3^a + 3^b (a < b), with NO use of the i-pin (all i scanned).
 Filter: low base-q digits from residues mod q^L in numpy int64 (sums stay < 2^63), then exact big-int confirmation."""
import sys, numpy as np, time
sys.set_int_max_str_digits(0)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
def digits(n, q):
    d = []
    while n: d.append(n % q); n //= q
    return d
t0 = time.time()
# ---------- P0.1
q, L = 5, 26; M = q ** L
P2 = np.array([pow(2, e, M) for e in range(N + 1)], dtype=np.int64)
out = []
one = [n for n in range(N + 1) if set(digits(2 ** n, 5)) <= {0, 1}]
for i in range(N):
    v = P2[i] + P2[i + 1:]                      # < 2M < 2^63
    ok = np.ones(v.shape, bool); x = v % M
    for _ in range(L):
        d = x % 5; ok &= (d <= 1); x //= 5
    for jj in np.nonzero(ok)[0]:
        j = i + 1 + int(jj); val = 2 ** i + 2 ** j; dg = digits(val, 5)
        if set(dg) <= {0, 1}:
            ex = [e for e, c in enumerate(dg) if c]; out.append((i, j, val, len(ex), sum(e % 2 for e in ex), ex))
print(f"P0.1 base-5 two-bit census, 0 <= i < j <= {N}: {len(out)} values  ({time.time()-t0:.1f}s)")
print(f"  one-bit 2^n in C_5, n <= {N}: n in {one}")
print("  i    j   value            w  o(odd exps)  5-exponents")
for i, j, val, w, o, ex in out:
    print(f"  {i:<4} {j:<4} {val:<16} {w}  {o}            {ex}")
# ---------- P0.2 (filter run by census3bit333.c over ALL i < j < k <= N, no pin; survivors confirmed here exactly)
sol = []; cand = 0
for l in open(sys.argv[2]):
    if not l.startswith('C '): continue
    i, j, k = map(int, l.split()[1:]); cand += 1; val = 2 ** i + 2 ** j + 2 ** k; dg = digits(val, 3)
    if set(dg) <= {0, 1} and sum(dg) == 2:
        ex = [e for e, c in enumerate(dg) if c]; sol.append((i, j, k, ex[0], ex[1], val))
    elif set(dg) <= {0, 1}: print(f"  (filter survivor {i},{j},{k} = {val} has ternary weight {sum(dg)}, not 2)")
sol.sort()
print(f"P0.2 three-bit weight-2 census, all 0 <= i < j < k <= {N}: {len(sol)} solutions from {cand} filter survivors")
print("  i  j   k    a  b   value")
for s_ in sol: print("  %d  %-3d %-4d %d  %-3d %d" % s_)
print("  i-pin check (i in {1,2}, i = 1 iff b - a even):", all(s_[0] in (1, 2) and (s_[0] == 1) == ((s_[4] - s_[3]) % 2 == 0) for s_ in sol))
