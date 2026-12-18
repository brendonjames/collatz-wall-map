#!/usr/bin/env python3
"""Build 466 gate.  Compiles sieve466.c into /tmp, cross-checks it against brute force, re-reads the raw files.
Writes raw/verify.txt only."""
import sys, os, re, json, subprocess, itertools, math
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
res = []
def chk(name, ok, extra=''):
    res.append((name, bool(ok))); print(f"[{'PASS' if ok else 'FAIL'}] {name} {extra}", flush=True)
BIN = '/tmp/sieve466_verify'
subprocess.run(['gcc', '-O3', '-o', BIN, os.path.join(HERE, 'sieve466.c')], check=True)
def sieve(m, L, U, d):
    o = subprocess.run([BIN, str(m), str(L), str(U), str(d)], capture_output=True, text=True).stdout
    return {int(l.split()[1]): int(l.split()[3]) for l in o.splitlines() if l.startswith('d ')}, [l for l in o.splitlines() if l.startswith('GAP')][0]
def brute(m, L, U, dmax):
    D = abs(2 ** L - m ** U); words = []
    for pos in itertools.combinations(range(L), U):
        N = 0
        for k in pos: N = m * N + 2 ** k
        words.append((pos, N % D))
    seen = {d: 0 for d in range(1, dmax + 1)}
    by = {}
    for pos, r in words: by.setdefault(r, []).append(pos)
    for r, lst in by.items():
        for a, b in itertools.combinations(lst, 2):
            d = sum(abs(x - y) for x, y in zip(a, b))
            if d <= dmax: seen[d] += 1
    return seen
# 1. sieve = brute force on every small slice (existence of a collision at each d <= 5)
cases = [(m, L, U) for m in (3, 5, 7) for L in range(4, 15) for U in range(2, L - 1) if 2 ** L != m ** U and abs(2 ** L - m ** U) > 1]
cases = [c for c in cases if math.comb(c[1], c[2]) <= 3000]
bad = []
for m, L, U in cases:
    s, _ = sieve(m, L, U, 5); b = brute(m, L, U, 5)
    for d in range(1, 6):
        if (s.get(d, 0) > 0) != (b[d] > 0): bad.append((m, L, U, d, s.get(d), b[d]))
chk(f'sieve = brute force (collision exists at d, d <= 5) on {len(cases)} small slices of 3x+1, 5x+1, 7x+1', not bad, str(bad[:3]))
# 2. the four 428 slices
for (m, L, U, want) in [(3, 8, 5, 'GAP d0 = 3'), (3, 19, 12, 'GAP d0 = 5'), (3, 27, 17, 'GAP d0 > 5'), (5, 30, 13, 'GAP d0 > 5')]:
    _, g = sieve(m, L, U, 5)
    chk(f'428 slice ({L}, {U}) on {m}x+1: sieve says "{g}" (428 exhaustive: 3, 5, 7, 9)', g.startswith(want), g)
# 3. d = 1 never, d = 2 algebra
E1 = json.load(open(os.path.join(RAW, 'E1_sieve.json')))
chk('E1: d = 1 collisions only on the trivial |D| = 1 slices', all(r['hits'].get('1', 0) == 0 for r in E1 if r['D'] > 1), f'{len(E1)} slices')
chk('E1: the sieve finds d = 2 only where the algebra allows it', not [r for r in E1 if r['d2_sieve'] > 0 and not r['d2_alg']])
chk('E1: d = 2 collisions only on tiny slices (L <= 7, |D| <= 17)', all(r['L'] <= 7 and r['D'] <= 17 for r in E1 if r['d2_sieve'] > 0))
chk('E1: for every slice with L >= 9 (to L = 65) the d = 2 ALGEBRA has no candidate at all, so d0 >= 3 is proved there', all(not r['d2_alg'] for r in E1 if r['L'] >= 9), str(sum(1 for r in E1 if r['L'] >= 9)) + ' slices')
chk('E1: every slice with L >= 20 has d0 > 4 (d0 > 5 up to L = 40)', all(('> 5' in r['gap'] if r['L'] <= 40 else '> 4' in r['gap']) for r in E1 if r['L'] >= 20))
chk('E1: slices covered reach L = 65 on both rings', max(r['L'] for r in E1 if r['m'] == 3) >= 64 and max(r['L'] for r in E1 if r['m'] == 5) >= 60)
# 4. lethal control: drop realizability -> (8, 5) gets a fake d = 2 candidate that brute force refutes
D = 13; alg = [(a, b) for a in range(1, 5) for b in range(1, 7) for s in (1, -1) if (3 ** a + s * 2 ** b) % D == 0]
chk('CONTROL (lethal): without the realizability filter, (8, 5) would claim d0 = 2; brute force has 0 pairs at d = 2', alg and brute(3, 8, 5, 2)[2] == 0, f'algebra candidates {alg}')
# 5. E2 regression: the L <= 34 band reproduces 428
Y = json.load(open(os.path.join(RAW, 'E2_yardstick38.json')))
c3p = Y['3P']['L<=34']
chk('E2: L <= 34 band reproduces 428 (3x+1 P: coin 3.572, calibrated 0.868)', abs(c3p['coin'] - 3.572) < 2e-3 and abs(c3p['cal'] - 0.868) < 2e-3, f"{c3p['coin']:.4f} {c3p['cal']:.4f}")
c = {k: Y[k]['L<=34']['coin'] for k in ('3N', '5P', '5N')}
chk('E2: L <= 34 coin column reproduces 428/379 on 3x+1 N 2.106, 5x+1 P 3.595, 5x+1 N 0.746', abs(c['3N'] - 2.106) < 2e-3 and abs(c['5P'] - 3.595) < 2e-3 and abs(c['5N'] - 0.746) < 2e-3, str({k: round(v, 4) for k, v in c.items()}))
chk('E2: 3x+1 runs to L = 40, the other rings to L = 38', 'L=40' in Y['3P'] and 'L=38' in Y['5P'] and 'L=38' in Y['17N'])
H = open(os.path.join(RAW, 'harness.txt')).read() if os.path.exists(os.path.join(RAW, 'harness.txt')) else ''
chk('harness selftest passed', 'SELFTEST PASSED' in H)
npass = sum(ok for _, ok in res)
with open(os.path.join(RAW, 'verify.txt'), 'w') as f:
    for n, ok in res: f.write(f"[{'PASS' if ok else 'FAIL'}] {n}\n")
    f.write(f'{npass}/{len(res)} PASS\n')
print(f'{npass}/{len(res)} PASS')
