#!/usr/bin/env python3
"""Build 386 controls C1-C5 + harness selftest."""
import sys, subprocess
from fractions import Fraction as F
out = open(sys.argv[1], "w")
def w(s): out.write(s); out.flush()

def cword(k, n, num=3, den=2):        # ceiling ring parity word: eps = k mod 2 (2-adic for Fractions), k -> (num k + eps)/den
    o = []
    for _ in range(n):
        if isinstance(k, F): e = (k.numerator * pow(k.denominator, -1, 2)) % 2
        else: e = k % 2
        o.append(e); k = (num * k + e) / den if isinstance(k, F) else (num * k + e) // den
    return o

w("== C1 4/2: k -> ceil(4k/2) = 2k. Does the complement -1 - k flip the parity word?\n")
bad = 0
for k in range(-2000, 2001):
    a = cword(k, 20, 4, 2); b = cword(-1 - k, 20, 4, 2)
    if any(x + y != 1 for x, y in zip(a, b)): bad += 1
w(f"  words with eps(-1-k) = 1 - eps(k) at all 20 steps: {4001 - bad} of 4001 (the flip dies at step 1: 2(-1-k) = -2 - 2k != -1 - 2k)\n")
w(f"  and 3/2 for comparison: {sum(1 for k in range(-2000, 2001) if all(x + y == 1 for x, y in zip(cword(k, 40), cword(-1 - k, 40))))} of 4001\n")

w("\n== C2 odd relay u -> (3u + sigma)/2, sigma = -1 (u = 1 mod 4), +1 (u = 3 mod 4); mirror -u. Everything lives; Xi sees the sign anyway\n")
def odd_relay_len(u, cap=200):
    n = 0
    while n < cap and u % 2 == 1:
        s = -1 if u % 4 == 1 else 1; u = (3 * u + s) // 2; n += 1
    return n
alive_pos = sum(1 for u in range(1, 4001, 2) if odd_relay_len(u) == 200); alive_neg = sum(1 for u in range(-3999, 0, 2) if odd_relay_len(u) == 200)
def Xi_c2(u, m=200):
    tau = F(0); x = u
    for s in range(m):
        sg = -1 if x % 4 == 1 else 1; tau += F(2, 3) ** (s + 1) * F(sg, 2); x = (3 * x + sg) // 2
    return u + tau
signs = [(u, float(Xi_c2(u, 60))) for u in (1, 3, 5, 7, -1, -3, -5, -7)]
w(f"  odd u in [1, 3999] living 200 steps: {alive_pos} of 2000; odd u in [-3999, -1]: {alive_neg} of 2000\n")
w(f"  Xi_60(u): {[(u, round(x, 6)) for u, x in signs]}; Xi_60(-u) = -Xi_60(u) on odd |u| < 400: "
  f"{all(Xi_c2(-u, 60) == -Xi_c2(u, 60) for u in range(1, 400, 2))}\n")
w("  so a mirror-odd quantity that reads the sign perfectly can sit on a system where both signs live forever: sign is not survival.\n")

w("\n== C3 ghost pairs under the mirrors\n")
def b32w(y, n):
    o = []
    for _ in range(n):
        if isinstance(y, F): r = (y.numerator * pow(y.denominator, -1, 8)) % 8
        else: r = y % 8
        if r not in (3, 7): o.append('x'); break
        e = 5 if r == 3 else 9; o.append(e); y = (9 * y + e) / 8 if isinstance(y, F) else (9 * y + e) // 8
    return o
w(f"  B32: -5 word {b32w(-5, 8)}, mirror -14-(-5) = {-14 + 5} word {b32w(-9, 8)}\n")
w(f"  ceiling: 0 word {cword(0, 12)}, mirror -1 word {cword(-1, 12)}\n")
a = cword(F(-9, 19), 18); b = cword(F(-10, 19), 18)
w(f"  ceiling: -9/19 word {''.join(map(str, a))}, mirror -1 - (-9/19) = -10/19 word {''.join(map(str, b))}, complement: {all(x + y == 1 for x, y in zip(a, b))}\n")

w("\n== C4 5x+1 cycles 13, 17 and the 5x-1 negative mirrors\n")
T5p = lambda x: x // 2 if x % 2 == 0 else (5 * x + 1) // 2
T5m = lambda x: x // 2 if x % 2 == 0 else (5 * x - 1) // 2
def orbit_cycle(T, x0, cap=200):
    seen = []; x = x0
    while x not in seen and len(seen) < cap: seen.append(x); x = T(x)
    return seen[seen.index(x):] if x in seen else None
for x0 in (13, 17):
    c = orbit_cycle(T5p, x0); cm = orbit_cycle(T5m, -x0)
    w(f"  5x+1 cycle through {x0}: {c}; 5x-1 cycle through {-x0}: {cm}; negation matches: {sorted(-v for v in c) == sorted(cm)}\n")
w(f"  T_(5x-1)(x) = -T_(5x+1)(-x) on [-10^4, 10^4]: failures {sum(1 for x in range(-10**4, 10**4 + 1) if T5m(x) != -T5p(-x))}\n")

w("\n== C5 harness selftest\n")
r = subprocess.run([sys.executable, "-I", "/mnt/project-files/harness294/blindspot_harness.py", "--selftest"], capture_output=True, text=True)
tail = (r.stdout + r.stderr).strip().split("\n")
w(f"  exit code {r.returncode}; last line: {tail[-1]}\n")
