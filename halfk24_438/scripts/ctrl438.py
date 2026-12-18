#!/usr/bin/env python3
"""Lethal controls for halfk24_438.
 C1: the mirror k -> -1 - k commutes with F(k) = ceil(3k/2) and flips every letter (k in [-5000, 5000]); and
     T(2^B u) = B + T(3^B u) for all u odd |u| < 200, B < 12, both signs.
 C2: the transfer model's anchor: C(1/2) = N_n(1/2)/(3/2)^n -> c_open = 1.5510451884 (n = 50, |diff| < 1e-6); the exact
     node counts of the transfer DFS equal 387's for weights 1..9.
 C3: engines: count438 (K = 12) reproduces 387's nodes(w) and the class-count table agrees with 388 (m <= 60);
     k23_438 with no deadline at K = 12 reproduces 387's H_max(w).
 C4: lethal plants. (a) a snapshot shifted by 3^a + 2 instead of 3^a must break the node counts;
     (b) taking the odd core as u instead of 3^B u must break T(k0) = B + T(core) on some decade champion;
     (c) the frozen-edge prediction must fail at the coin scale: at rho = 1/4 the m = 40..60 rate must be far from rho^c*.
usage: ctrl438.py COUNT_BIN K23_BIN"""
import sys, subprocess
sys.dont_write_bytecode = True
from fractions import Fraction as Fr
sys.path.insert(0, '/mnt/project-files/pastfuture385/scripts')
from pastfuture385 import T_cell
CB, KB = sys.argv[1], sys.argv[2]; ok = True
F = lambda k: (3 * k + 1) // 2 if k & 1 else 3 * k // 2
bad = sum(F(-1 - k) != -1 - F(k) or ((-1 - k) & 1) == (k & 1) for k in range(-5000, 5001))
bad2 = 0
for u in list(range(1, 200, 2)) + list(range(-199, 0, 2)):
    for B in range(12): bad2 += T_cell(2 ** B * u) != B + T_cell(3 ** B * u)
print(f'C1: mirror commutes and flips letters on 10001 integers: {bad == 0}; T(2^B u) = B + T(3^B u) on 2400 cases: failures {bad2}'); ok &= bad == 0 and bad2 == 0
memo = {}
def N(x, n):
    if n == 0: return 1
    if (x, n) in memo: return memo[(x, n)]
    v = N(min(3 * x, Fr(1)) / 2, n - 1) + (N((3 * x - 1) / 2, n - 1) if 3 * x > 1 else 0); memo[(x, n)] = v; return v
c = float(Fr(N(Fr(1, 2), 50)) / Fr(3, 2) ** 50)
def nodes_dfs(shift, KM=9):
    cnt = [0] * (KM + 1)
    def walk(k, B, t):
        st = []
        while True:
            D = 1 << (t + 1); e = k & 1; st.append((k, B))
            if e and 3 * B <= D: return t + 1, st
            B = min(3 * B - (D if e else 0), D); k = (3 * k + e) >> 1; t += 1
    def dfs(w, k, B, t, tb):
        T, st = walk(k, B, t)
        for m in range(tb + 1, T):
            cnt[w] += 1
            if w == KM: continue
            km, Bm = st[m - t]; D = 1 << (m + 1); kc = km + 3 ** m + shift; e = kc & 1
            if e and 3 * Bm <= D: continue
            Bc = min(3 * Bm - (D if e else 0), D); dfs(w + 1, (3 * kc + e) >> 1, Bc, m + 1, m)
    dfs(1, 1, 1, 0, 0); return cnt[1:]
REF = [3, 9, 36, 154, 477, 1409, 4255, 13017, 38972]
good = nodes_dfs(0) == REF
print(f'C2: C(1/2) at n = 50: {c:.10f} vs c_open 1.5510451884 (|diff| {abs(c - 1.5510451884):.1e}); transfer DFS node counts = 387: {good}')
ok &= abs(c - 1.5510451884) < 1e-6 and good
out = subprocess.run([CB, '12', '0', '6'], capture_output=True, text=True).stdout
nw = {int(l.split()[1]): int(l.split()[5]) for l in out.split('\n') if l.startswith('w ')}
REF12 = REF + [116442, 349547, 1050671]
nm = {}
for l in out.split('\n'):
    if l.startswith('N '): _, m, w, v = l.split(); nm[(int(m), int(w))] = int(v)
b388 = 0; n388 = 0
for l in open('/mnt/project-files/halfsteer388/raw/P0_counts_m60.txt'):
    f = l.split()
    if f[0] == 'N' and int(f[2]) <= 12: n388 += 1; b388 += nm.get((int(f[1]), int(f[2])), 0) != sum(map(int, f[3:6]))
out2 = subprocess.run([KB, '12', '0', '8'], capture_output=True, text=True).stdout
H = [int(l.split()[7]) for l in out2.split('\n') if l.startswith('w ')]
c3 = [nw[w] for w in range(1, 13)] == REF12 and b388 == 0 and H == [4, 10, 22, 36, 47, 66, 74, 86, 96, 114, 117, 127]
print(f'C3: count438 nodes(w <= 12) = 387: {[nw[w] for w in range(1, 13)] == REF12}; class table vs 388: {n388 - b388}/{n388}; k23_438 H_max(w <= 12) = 387: {H == [4, 10, 22, 36, 47, 66, 74, 86, 96, 114, 117, 127]}')
ok &= c3
broken = nodes_dfs(2, 7) != REF[:7]
print(f'C4a: snapshot shifted by 3^a + 2 breaks the node counts: {broken} ({nodes_dfs(2, 7)})'); ok &= broken
br = 0
for k0 in [4, 12152, 9547742, 396683704, 5328275054, 62715017180782, 14775104182023056]:
    B = (k0 & -k0).bit_length() - 1; u = k0 >> B
    br += T_cell(k0) != B + T_cell(u)
print(f'C4b: core taken as u (not 3^B u) breaks T(k0) = B + T(core) on {br} of 7 even champions (must be > 0)'); ok &= br > 0
import math
NM = {}
for l in open('/mnt/project-files/halfk24_438/raw/E1_Nmw_W18.txt'):
    if l.startswith('N '): _, m, w, v = l.split(); NM.setdefault(int(m), {})[int(w)] = int(v)
Z = lambda m, r: sum(v * r ** w for w, v in NM[m].items())
r = 0.25; rate = math.exp((math.log(Z(60, r)) - math.log(Z(40, r))) / 20)
print(f'C4c: at rho = 1/4 (coin regime) the m = 40..60 rate {rate:.4f} is far from rho^c* = {r ** 0.083687:.4f}: {abs(rate - r ** 0.083687) > 0.05}')
ok &= abs(rate - r ** 0.083687) > 0.05
print('CONTROLS', 'ALL PASS' if ok else 'FAILED')
