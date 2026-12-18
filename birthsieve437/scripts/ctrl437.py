#!/usr/bin/env python3
"""Lethal controls for birthsieve437.
 C1: the headroom chain IS the cell walk: T from M_1 = 9 - 6 e0, M_{n+1} = 3(min(M_n, 3 2^n) - e_n 2^{n+1}) equals the exact
     cell walk T_cell(h) for every h in [1, 2^16); and S_j = P(T > j) from the chain equals the exact count over h in [2^20, 2^21)
     (each residue mod 2^20 once, so the first 20 letters are exactly uniform) for j = 1..19.
 C2: the j-step glue law per integer: T(h) == T(F^j h) + j  <=>  R(F^j h) < H_j(h), exact Fractions, h in [1, 30000], j = 1..8.
 C3: the sieve against brute force: engine mode 0 histogram == brute histogram on [1000, 99999]; mode 1 (full glue accounting)
     Tmax/champion == brute, and hist + pruned + glued == range size; mode 2 record list == brute record list on [1, 99999].
 C4: lethal plants. (a) pruning x = 1 mod 3 (no parent, the illegal prune) must change some decade champion (d1..d7, brute);
     (b) the one-step glue threshold moved 3/4 -> 2/3 must disagree with the brute parent law;
     (c) c_open must reappear from the chain alone: S_j (4/3)^j at j = 120 within 1e-6 of 1.5510451884.
usage: ctrl437.py ENGINE_BIN"""
import sys, subprocess
sys.dont_write_bytecode = True
from fractions import Fraction as Fr
from collections import Counter
sys.path.insert(0, '/mnt/project-files/pastfuture385/scripts')
from pastfuture385 import T_cell, T_cell_word, Phi_lt_34
BIN = sys.argv[1]; ok = True
def word(k, n):
    w = []
    for _ in range(n): e = k & 1; w.append(e); k = (3 * k + e) >> 1
    return w
def T_chain(wd):
    M = None
    for n, e in enumerate(wd):
        M = 9 - 6 * e if n == 0 else 3 * (min(M, 3 << n) - e * (2 << n))
        if M <= 0: return n + 1
    return None
def Hj(wd, j):  # headroom of the first j letters (Fraction); <= 0 means dead
    H = None
    for e in wd[:j]:
        m = Fr(3, 2) if H is None else min(H, Fr(3, 2)); H = Fr(3, 2) * (m - e)
        if H <= 0: return H
    return H
def R_of(k):
    T, wd = T_cell_word(k); return sum(Fr(wd[s] * 2 ** s, 3 ** s) for s in range(T - 1))
F = lambda k: (3 * k + 1) // 2 if k & 1 else 3 * k // 2
# C1
bad = sum(T_chain(word(h, 400)) != T_cell(h) for h in range(1, 1 << 16))
cnt = Counter(min(T_cell(h), 21) for h in range(1 << 20, 1 << 21))
st = {None: Fr(1)}; badS = 0
for j in range(1, 20):
    ns = Counter()
    for u, p in st.items():
        m = Fr(3, 2) if u is None else min(u, Fr(3, 2))
        for e in (0, 1):
            h = Fr(3, 2) * (m - e)
            if h > 0: ns[h] += p / 2
    st = dict(ns); S = sum(st.values()); Sb = Fr(sum(v for t, v in cnt.items() if t > j), 1 << 20)
    badS += S != Sb
print(f'C1: chain T == cell-walk T on h < 2^16: {65535 - bad} of 65535; exact S_j over one full residue system mod 2^20: {19 - badS} of 19 j agree')
ok &= bad == 0 and badS == 0
# C2
bad = tot = 0
for h in range(1, 30001):
    Th = T_cell(h); wd = word(h, 12); k = h
    for j in range(1, 9):
        k = F(k); lhs = Th == T_cell(k) + j; H = Hj(wd, j)
        rhs = H > 0 and R_of(k) < H
        tot += 1; bad += lhs != rhs
print(f'C2: j-step glue law (R < H_j) vs direct T(h) == T(F^j h) + j: {tot - bad} of {tot} agree'); ok &= bad == 0
# C3
def eng(K0, K1, mode):
    out = subprocess.run([BIN, str(K0), str(K1), '1', str(mode), '0'], capture_output=True, text=True).stdout
    r = {'cand': []}
    for ln in out.split('\n'):
        f = ln.split()
        if not f: continue
        if f[0] == 'hist': r['hist'] = list(map(int, f[1:]))
        if f[0] == 'range': r['Tmax'] = int(f[6])
        if f[0] == 'champion': r['champ'] = int(f[1])
        if f[0] == 'mode': r['pr0'], r['glu'] = int(f[3]), int(f[5])
        if f[0] == 'CAND': r['cand'].append((int(f[1]), int(f[2])))
    return r
K0, K1 = 1000, 99999
Tb = {x: T_cell(x) for x in range(1, K1 + 1)}
hb = Counter(Tb[x] for x in range(K0, K1 + 1)); r0 = eng(K0, K1, 0)
h_ok = all(r0['hist'][t] == hb.get(t, 0) for t in range(len(r0['hist']))) and sum(r0['hist']) == K1 - K0 + 1
tm = max(hb); ch = min(x for x in range(K0, K1 + 1) if Tb[x] == tm)
r1 = eng(K0, K1, 1)
c1 = r1['Tmax'] == tm and r1['champ'] == ch and sum(r1['hist']) + r1['pr0'] + r1['glu'] == K1 - K0 + 1
recb = []; m = 0
for x in range(1, K1 + 1):
    if Tb[x] > m: recb.append((x, Tb[x])); m = Tb[x]
r2 = eng(1, K1, 2); rec2 = []; m = 0
for x, t in sorted(r2['cand']):
    if t > m: rec2.append((x, t)); m = t
print(f'C3: mode 0 histogram == brute on [{K0},{K1}]: {h_ok}; mode 1 Tmax/champ ({r1["Tmax"]}, {r1["champ"]}) == brute ({tm}, {ch}) and conservation: {c1}; '
      f'mode 2 records == brute records ({len(recb)} records): {rec2 == recb}')
ok &= h_ok and c1 and rec2 == recb
# C4
broke = 0
for d in range(1, 8):
    lo, hi = 10 ** (d - 1), 10 ** d - 1
    best = max(range(lo, hi + 1), key=lambda x: (Tb[x] if x <= K1 else T_cell(x), -x))
    bestp = max((x for x in range(lo, hi + 1) if x % 3 != 1), key=lambda x: (Tb[x] if x <= K1 else T_cell(x), -x))
    broke += best != bestp
print(f'C4a: illegal prune of x = 1 mod 3 changes the champion in {broke} of 7 decades (must be > 0)'); ok &= broke > 0
dis = 0
for x in range(2, 20001, 3):
    p = (2 * x - 1) // 3
    if p < 1: continue
    T, wd = T_cell_word(x); glue = T_cell(p) == T + 1
    dis += glue != (sum(Fr(wd[s] * 2 ** s, 3 ** s) for s in range(T - 1)) < Fr(2, 3))
    assert glue == Phi_lt_34(wd, T - 1)
print(f'C4b: threshold 2/3 in place of 3/4 disagrees with the parent law on {dis} integers (must be > 0); 3/4 agrees on all'); ok &= dis > 0
st = {None: Fr(1)}
for j in range(1, 121):
    ns = Counter()
    for u, p in st.items():
        mm = Fr(3, 2) if u is None else min(u, Fr(3, 2))
        for e in (0, 1):
            h = Fr(3, 2) * (mm - e)
            if h > 0: ns[h] += p / 2
    st = dict(ns)
v = float(sum(st.values()) * Fr(4, 3) ** 120)
print(f'C4c: c_open from the headroom chain alone: S_120 (4/3)^120 = {v:.10f} vs 1.5510451884 (|diff| {abs(v - 1.5510451884):.1e})'); ok &= abs(v - 1.5510451884) < 1e-6
print('CONTROLS', 'ALL PASS' if ok else 'FAILED')
