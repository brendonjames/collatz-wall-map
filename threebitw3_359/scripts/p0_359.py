#!/usr/bin/env python3
"""P0 for Build 359.
 P0.1a sync: the three-bit values of Build 308's census (k <= 5000, all {0,1}-ternary) with ternary weight 3.
 P0.1b own census: every 0 <= i < j < k <= KMAX with 2^i + 2^j + 2^k a sum of three distinct powers of 3
       (filter: low 40 ternary digits in {0,1} with at most 3 ones, then exact).
 P0.1c the hand pins, checked numerically: i = 0; a = v3(1 + 2^j + 2^k); a >= 1 => j, k even; the mod-8 class of 1 + 2^j + 2^k
       against 3 + 2o (o = number of odd exponents among a, b, c).
 P0.2 base-4 control: 1 + 2^j + 2^k = 4^a + 4^b + 4^c."""
import sys, itertools
KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
out = []
def P(s=''): print(s); out.append(s)
def tern(n):
    d = []
    while n: d.append(n % 3); n //= 3
    return d
def is3(n):
    d = tern(n); return all(x < 2 for x in d) and sum(d) == 3
P("P0.1a Build 308 census rows (mahlerfunc308/raw/E1_b3_w3_5000.txt) with ternary weight 3:")
rows = []
for l in open('/mnt/project-files/mahlerfunc308/raw/E1_b3_w3_5000.txt'):
    p = l.split()
    if p and p[0] == 'S':
        i, j, k = map(int, p[1:4]); v = 2 ** i + 2 ** j + 2 ** k; d = tern(v)
        assert all(x < 2 for x in d)
        if sum(d) == 3: rows.append((i, j, k, v, [e for e, x in enumerate(d) if x]))
for r in rows: P(f"   i={r[0]} j={r[1]} k={r[2]}  value {r[3]} = sum 3^{r[4]}")
P(f"   {len(rows)} rows")
P(f"P0.1b own census, all 0 <= i < j < k <= {KMAX} (filter mod 3^40, then exact):")
M = 3 ** 40; p2 = [pow(2, e, M) for e in range(KMAX + 1)]
def low_ok(r):
    ones = 0
    for _ in range(40):
        d = r % 3
        if d == 2: return False
        ones += d
        if ones > 3: return False
        r //= 3
    return True
sols = []
for k in range(2, KMAX + 1):
    for j in range(1, k):
        for i in range(0, j):
            if i > 0: break          # parity pin (proved below); the full i-loop for k <= 60 is done separately
            r = (p2[i] + p2[j] + p2[k]) % M
            if low_ok(r) and is3(2 ** i + 2 ** j + 2 ** k): sols.append((i, j, k))
full = []
for k in range(2, 61):
    for j in range(1, k):
        for i in range(j):
            if is3(2 ** i + 2 ** j + 2 ** k): full.append((i, j, k))
for s in sols:
    v = 2 ** s[0] + 2 ** s[1] + 2 ** s[2]; P(f"   (i, j, k) = {s}: {v} = sum 3^{[e for e, x in enumerate(tern(v)) if x]}")
P(f"   i = 0 census to k <= {KMAX}: {len(sols)} solutions; unrestricted i census to k <= 60: {full}")
P("P0.1c pins on the census solutions:")
for i, j, k in sols:
    v = 1 + 2 ** j + 2 ** k; ex = [e for e, x in enumerate(tern(v)) if x]; a = ex[0]; o = sum(e % 2 for e in ex)
    va = 0; t = v
    while t % 3 == 0: t //= 3; va += 1
    P(f"   j={j} k={k}: a={a} = v3 {va}; j, k parity ({j % 2}, {k % 2}); value mod 8 = {v % 8}, 3 + 2o = {(3 + 2 * o) % 8} (o = {o})")
P("P0.2 base-4 control: 1 + 2^j + 2^k = 4^a + 4^b + 4^c, j < k <= 60")
fam = [(j, k) for k in range(2, 61) for j in range(1, k) if all(x < 2 for x in (lambda n: [(n >> (2 * t)) & 3 for t in range(40)])(1 + 2 ** j + 2 ** k)) and bin(1 + 2 ** j + 2 ** k).count('1') == 3]
P(f"   {len(fam)} solutions; all have j, k even: {all(j % 2 == 0 and k % 2 == 0 for j, k in fam)}; count = C(30, 2) = {30 * 29 // 2} (j, k even in [2, 60])")
P("   the infinite family 1 + 4^b + 4^c: a = 0 always (the bottom '1' is 4^0).")
if len(sys.argv) > 2: open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
