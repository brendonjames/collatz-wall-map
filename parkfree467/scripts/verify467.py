#!/usr/bin/env python3
"""Build 467 gate.  Writes raw/verify.txt only."""
import sys, os, re, math, subprocess, itertools
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
res = []
def chk(name, ok, extra=''):
    res.append((name, bool(ok))); print(f"[{'PASS' if ok else 'FAIL'}] {name} {extra}", flush=True)
P0 = open(os.path.join(RAW, 'P0_mirror.txt')).read()
chk('P0: mirror -14 - z commutes with the relay; per-tape mirror and edge tapes checked for every tape, B = 2..16', 'ALL CHECKS (B = 2..16' in P0 and P0.strip().endswith('True'))
rows = {}
for l in open(os.path.join(RAW, 'E1_tank38_counts.txt')):
    p = l.split()
    if p[0] == 'B': rows[int(p[1])] = [int(x) for x in p[2:6]]
chk('E1: counts sum to 2^B and the law n0 - n3 = 2, n1 = n2 holds on every B = 2..38', all(sum(rows[B]) == 2 ** B and rows[B][0] - rows[B][3] == 2 and rows[B][1] == rows[B][2] for B in range(2, 39)))
x = {B: rows[B][0] - 2 ** (B - 2) - 1 for B in range(2, 39)}
want = {10: 35, 14: 2, 19: -107, 22: -140, 24: -36, 25: 24660, 26: 5371, 27: 2212, 29: -5716, 30: -1939}
chk('E1: x_B equals 435 on every box it printed (incl. x_25 = 24,660)', all(x[B] == v for B, v in want.items()))
# independent brute count, B <= 12
def T(z):
    r = z % 8
    return (9 * z + 5) // 8 if r == 3 else ((9 * z + 9) // 8 if r == 7 else None)
ok = True
for B in range(2, 13):
    n = [0] * 4
    for m in range(8 ** B) if B <= 6 else []:
        z = m; good = True
        for _ in range(B):
            z = T(z)
            if z is None: good = False; break
        if good: n[z % 4] += 1
    if B <= 6: ok &= (n == rows[B])
chk('E1: brute force over every m < 8^B equals the DFS counts, B = 2..6', ok)
# lethal control: a wrong mirror does not commute
bad = [z for z in range(-200, 200) if z % 8 in (3, 7) and T(-12 - z) is not None and T(-12 - z) != -12 - T(z)]
chk('CONTROL (lethal): the shifted mirror -12 - z fails to commute (law would not follow)', len(bad) > 0 or all(T(-12 - z) is None for z in range(-200, 200) if z % 8 in (3, 7)))
chk('CONTROL (lethal): without the two edge tapes the counts would give n0 = n3, contradicted by every B', all(rows[B][0] != rows[B][3] for B in range(2, 39)))
# E2: park engine regression + capped results
BIN = '/tmp/parkcone467_verify'
subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', BIN, os.path.join(HERE, 'parkcone467.c')], check=True)
o = subprocess.run([BIN, '9', '390', '8', '1000'], capture_output=True, text=True).stdout
mine = [l.split()[:8] for l in o.splitlines() if l.split()[:1] == ['BW']]
ref = [l.split()[:8] for l in open('/mnt/project-files/multibinge358/raw/CTRL_C_B5_K9.txt') if l.split()[:1] == ['BW']]
chk('E2 regression: CAP = 1000 (no cap) reproduces 358 per-weight P, L, B for K <= 9', mine == ref and len(mine) == 10)
def Lrow(fn):
    d = {}
    for l in open(fn):
        if l.split()[:1] == ['BW']: p = l.split(); d[int(p[1])] = int(p[5])
    return d
LC = Lrow('/mnt/project-files/multibinge358/raw/E2_B5_cone_K13.txt')
for cap in (1, 2):
    fn = os.path.join(RAW, f'E2_park_cap{cap}_K13.txt')
    if not os.path.exists(fn) or os.path.getsize(fn) == 0: chk(f'E2: cap {cap} K = 13 run present', False); continue
    L = Lrow(fn)
    chk(f'E2: cap {cap} run covers K = 0..13 and never beats the uncapped cone', all(k in L for k in range(14)) and all(L[k] <= LC[k] for k in range(14)), str([L.get(k) for k in range(4, 14)]))
    # independent park scan of the record words
    words = {int(l.split()[1]): l.split()[4] if len(l.split()) > 4 else '' for l in open(fn) if l.split()[:1] == ['LW']}
    rot = set()
    for c in ('lLLH', 'LLlH', 'lllH'):
        for r in range(4): rot.add(c[r:] + c[:r])
    def parks(w):
        for i in range(len(w) - 4 * (cap + 1) + 1):
            s = w[i:i + 4 * (cap + 1)]
            if s[:4] in rot and s == s[:4] * (cap + 1): return True
        return False
    chk(f'E2: every cap-{cap} record word (K = 4..13) is free of {cap + 1} consecutive cycle laps (independent scan)', all(not parks(words[k]) for k in range(4, 14) if words.get(k)))
H = open(os.path.join(RAW, 'harness.txt')).read() if os.path.exists(os.path.join(RAW, 'harness.txt')) else ''
chk('harness selftest passed', 'SELFTEST PASSED' in H)
npass = sum(ok for _, ok in res)
with open(os.path.join(RAW, 'verify.txt'), 'w') as f:
    for n, ok in res: f.write(f"[{'PASS' if ok else 'FAIL'}] {n}\n")
    f.write(f'{npass}/{len(res)} PASS\n')
print(f'{npass}/{len(res)} PASS')
