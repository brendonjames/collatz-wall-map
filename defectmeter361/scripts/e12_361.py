#!/usr/bin/env python3
"""Build 361 E1.2: the B5 joint census.
(a) cells [c, c+1], c = 4..CMAX: real lifetime (Build 295 exact engine, B5 = 5 2 2), integer anchors (odd y0 whose depth-m shadow
    meets the cell) and their relay lengths;
(b) multiscale: real survivor density after m cuts on xi in [6, 518] (exact pieces) against the integer-shadow density 2 (2/5)^m;
(c) the record cell [108252, 108253]: anchors;  (d) the integers 31, 37, 61.
usage: e12_361.py CMAX MMAX"""
import sys, subprocess
from fractions import Fraction as F
sys.path.insert(0, '/mnt/project-files/defectmeter361/scripts')
from lib361 import SYSD, y_relay, Tube, tau_interval
CMAX, MMAX = int(sys.argv[1]), int(sys.argv[2])
S = SYSD['B5']; ENG = '/tmp/b361/agetube295'

def life(c, tmax=5 * 10 ** 6):
    o = subprocess.run([ENG, '5', '2', '2', str(c), str(c + 1), str(tmax), '0'], capture_output=True, text=True).stdout.split()
    return int(o[1]) if o[0] == 'EXTINCT' else None

def anchors(c):
    out = []
    for y in range(max(1, c - 4), c + 2):
        sig, zm = y_relay('B5', y)
        if not sig: continue
        lo, hi = tau_interval('B5', sig); z0 = y + S['mid']
        if z0 + hi >= c and z0 + lo <= c + 1: out.append((y, len(sig), z0 + lo, z0 + hi))
    return out

from collections import Counter
na = Counter(); longest = 0; outlive = 0; rows = []; Tmax = (0, 0)
for c in range(4, CMAX + 1):
    T = life(c); A = anchors(c); am = max((a[1] for a in A), default=0)
    na[len(A)] += 1; longest = max(longest, am)
    if T is None or T > am: outlive += 1
    if T is not None and T > Tmax[0]: Tmax = (T, c)
    rows.append((c, T, am, len(A)))
print(f"(a) B5 cells c = 4..{CMAX}: {len(rows)} cells")
print(f"    anchors per cell: {sorted(na.items())}; longest anchor relay {longest}; cells where the real tube outlives every anchor: {outlive} of {len(rows)}")
ts = sorted(r[1] for r in rows if r[1] is not None)
print(f"    real lifetime: min {ts[0]}, median {ts[len(ts) // 2]}, max {Tmax[0]} at c = {Tmax[1]}")
top = sorted(rows, key=lambda r: -(r[1] or 10 ** 9))[:8]
print("    deepest cells (c, T_real, longest anchor, anchors):", top)

print(f"(b) multiscale on xi in [6, 518]: real survivor density after m cuts vs integer-shadow density 2 (2/5)^m (y0 < 2^20 relaying >= m)")
Tb = Tube('B5', F(6, 4), F(518, 4)); L = 512
ycount = Counter()
for y in range(1, 1 << 20, 2):
    sig, _ = y_relay('B5', y, MMAX + 1); ycount[min(len(sig), MMAX + 1)] += 1
for m in range(1, MMAX + 1):
    Tb.cut()
    meas = sum(F(b - a, Tb.den) for a, b, _, _ in Tb.P) * 4 / S['r'] ** (-Tb.t) if False else sum(F(b - a, Tb.den) for a, b, _, _ in Tb.P) * 4 * S['r'] ** Tb.t
    real = float(meas) / L
    nrel = sum(v for k, v in ycount.items() if k >= m)
    ints = nrel * 2 * float(S['r']) ** m / (1 << 20)
    print(f"    m {m:2d}: real {real:.6f}  (4/5)^m {0.8 ** m:.6f}  integers relaying >= m: {nrel} (exact 2^(20-m) = {2 ** (20 - m)})  integer density {ints:.3e}  ratio {ints / real:.3e}  2^(1-m) {2.0 ** (1 - m):.3e}")
    Tb.advance()

print("(c) the record cell [108252, 108253] (xi_B5* = 108252.642333682934...)")
xs = F('108252.642333682934135227927238155186822053825321102429383616707194')
for y, m, lo, hi in anchors(108252):
    print(f"    anchor y0 = {y}: relays {m} steps, depth-{m} shadow [{float(lo):.6f}, {float(hi):.6f}], contains xi_B5*: {lo <= xs <= hi}")
print("(d) 31, 37, 61")
for y in (31, 37, 61):
    sig, zm = y_relay('B5', y)
    print(f"    y0 = {y}: relay {''.join('L' if s < 0 else 'l' for s in sig)} ({len(sig)} steps), stops at z = {zm} = {zm % 4} mod 4 (y = {zm - 2})")
