#!/usr/bin/env python3
"""Build 468 gate.  Writes raw/verify.txt only."""
import sys, os, re, subprocess
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
res = []
def chk(name, ok, extra=''):
    res.append((name, bool(ok))); print(f"[{'PASS' if ok else 'FAIL'}] {name} {extra}", flush=True)
def klines(fn): return [l.split(' bits ')[1].strip() + ' ' + l.split()[3] for l in open(fn) if l.startswith('K ')]
chk('E1: cap 0 at W = 1024 reproduces 431 (all 146 levels: L and bits identical)', klines(os.path.join(RAW, 'E1_W1024_peak_cap0.txt')) == klines('/mnt/project-files/cbeam431/raw/rep1024.txt'))
V = open(os.path.join(RAW, 'VERIFY_BEST_floors468.txt')).read()
n = len(open(os.path.join(RAW, 'BEST_floors468.txt')).read().splitlines())
chk('E1: every new floor certified by verify345 (ALL OK)', V.strip().endswith('ALL OK') and V.count('exact prefixes ok True  step L+1 leaves cone True') == n and n >= 100, f'{n} levels')
L150 = {f: int([l for l in open(os.path.join(RAW, f)) if l.startswith('K 150 ')][0].split()[3]) for f in ('E1_W65536_peak_cap0.txt', 'E1_W65536_mean_cap0.txt')}
chk('E1: W = 65,536 peak beam L(150) = 23,264 > 431 best 23,203', L150['E1_W65536_peak_cap0.txt'] == 23264)
caps = {}
for f in os.listdir(RAW):
    m = re.match(r'E1_W(\d+)_(peak|mean)_cap(\d+)\.txt', f)
    if m: caps[(int(m.group(1)), m.group(2), int(m.group(3)))] = int([l for l in open(os.path.join(RAW, f)) if l.startswith('K 150 ')][0].split()[3])
chk('E1: under every cap 2/4 (W = 1024, 4096) the mean gauge beats the peak gauge', all(caps[(W, 'mean', c)] > caps[(W, 'peak', c)] for W in (1024, 4096) for c in (2, 4)))
chk('E1: caps 2..16 all end below the uncapped peak beam at W = 1024', all(caps[(1024, g, c)] < caps[(1024, 'peak', 0)] for g in ('peak', 'mean') for c in (2, 4, 8, 16)))
# tree census
T = {}
for l in open(os.path.join(RAW, 'E2_tree_exact.txt')):
    p = l.split(); T[int(p[1])] = (int(p[5]), int(p[7]))
cen = {}
for l in open('/mnt/project-files/b32cone433/raw/E1_census_B32.txt'):
    p = l.split()
    if p[0] == 'B': cen[int(p[1])] = (int(p[3]), int(p[5]))
chk('E2: tape tree = 433 brute-force census (Tmax and least champion) for B = 16..32', all(T[B] == cen[B] for B in range(16, 33)))
FL = [(3 ** u).bit_length() - 1 for u in range(600)]
def walk(X):
    y, U, Kb, t = X, 0, 0, 0
    while True:
        if y % 2 == 0: y2, dK, dU = y // 2, 1, 0
        elif y % 4 == 1: y2, dK, dU = (3 * y + 1) // 4, 2, 1
        elif y % 8 == 3: y2, dK, dU = (9 * y + 5) // 8, 3, 2
        else: y2, dK, dU = (9 * y + 9) // 8, 3, 2
        if Kb + dK > FL[U + dU]: return t
        y, Kb, U, t = y2, Kb + dK, U + dU, t + 1
chk('E2: independent Python walk of every champion B = 33..max gives the reported T, champion < 2^B', all(walk(T[B][1]) == T[B][0] and T[B][1] < 2 ** B for B in T if B > 32), f'max B = {max(T)}')
chk('E2: Tmax never decreases with B', all(T[B][0] >= T[B - 1][0] for B in T if B - 1 in T))
o = subprocess.run(['/tmp/tree468', '32', '0', '1'], capture_output=True, text=True).stdout.split()
chk('CONTROL (lethal): forcing h = 0 on the whole tape loses the B = 32 record (26)', o and int(o[5]) < 26, ' '.join(o[:8]))
TH = open(os.path.join(RAW, 'E2_theta.txt')).read()
fam = [int(x) for x in re.findall(r'families by pairs = (\d+)', TH)]
chk('E2b: parent->child pairs alone reproduce 433 D = 1 family counts (36, 38, 45, 36, 35)', fam == [36, 38, 45, 36, 35])
chk('E2b: first letter in the cone is forced to L/l and L/l images are disjoint mod 9', 'H alive? False  S alive? False  L/l alive? True' in TH and 'mod 9: [4]; l-images mod 9: [0]' in TH)
H = open(os.path.join(RAW, 'harness.txt')).read() if os.path.exists(os.path.join(RAW, 'harness.txt')) else ''
chk('harness selftest passed', 'SELFTEST PASSED' in H)
npass = sum(ok for _, ok in res)
with open(os.path.join(RAW, 'verify.txt'), 'w') as f:
    for nn, ok in res: f.write(f"[{'PASS' if ok else 'FAIL'}] {nn}\n")
    f.write(f'{npass}/{len(res)} PASS\n')
print(f'{npass}/{len(res)} PASS')
