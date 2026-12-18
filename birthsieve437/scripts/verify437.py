#!/usr/bin/env python3
"""Build gate for birthsieve437. usage: verify437.py   (needs /tmp/b437/bs and /tmp/b437/glue, rebuilt here if missing)"""
import sys, subprocess, os
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; B = f'{PF}/birthsieve437'; R = f'{B}/raw'; S = f'{B}/scripts'
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []
def ck(ok, m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
def run(a, **k): return subprocess.run(a, capture_output=True, text=True, env=env, **k).stdout
os.makedirs('/tmp/b437', exist_ok=True)
subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', '/tmp/b437/bs', f'{S}/birthsieve437.c'], check=True)
subprocess.run(['gcc', '-O3', '-march=native', '-o', '/tmp/b437/glue', f'{S}/glue437.c'], check=True)
p0 = open(f'{R}/P0_freeze.txt').read()
live = run(['python3', '-I', '-B', f'{S}/p0_437.py'])
ck(live == p0, 'P0 live rerun reproduces raw/P0_freeze.txt byte for byte')
rows = [l for l in p0.split('\n') if l.strip()[:2].strip().isdigit() and 'True' in l]
ck(len(rows) == 10 and all(l.split()[3] == 'True' and l.split()[-1] == 'True' for l in rows), 'P0: freeze k = 2..200 holds for all 10 primes < 62')
ck(p0.count('predicted coefficient') == 8 and p0.count(': True') >= 18, 'P0: 8 tensor boxes match the predicted single top monomial')
S_ = {int(l.split()[0]): int(l.split()[4]) for l in rows}
ck(S_ == {3: 1, 5: 3, 11: 1, 13: 9, 19: 10, 29: 14, 37: 17, 53: 27, 59: 33, 61: 9}, 'P0: S_p table as reported')
full = open(f'{R}/E1_decades_full.txt').read(); bench = open(f'{R}/E1_bench_lazy.txt').read()
ck(full.count('IDENTITY range-legal: Tmax True champ True') == 15 and full.count('IDENTITY record-legal: records True') == 15,
   'E1: decades 1..15 range and record identity (full accounting)')
ck(all(f'conservation hist+pruned+glued+ovf = {9 * 10 ** (d - 1)} vs {9 * 10 ** (d - 1)}' in full for d in range(1, 16)), 'E1: exact conservation d1..15')
ck('d16   IDENTITY range-legal: Tmax True champ True' in bench and 'd16   IDENTITY record-legal: records True' in bench
   and '9850069454682037, 137' in bench, 'E1: decade 16 identity, champion 9850069454682037 (137)')
sl = open(f'{R}/E1_d17_slice.txt').read()
ck('mode 0: Tmax 136 champ 14775104182023056' in sl and 'mode 2: Tmax 126 champ 14759684991325453' in sl and 'CAND(T>=134) []' in sl,
   'E1: d17 slice: straggler 136 found plainly, dropped as glued by the record sieve')
r = run(['/tmp/b437/bs', '1000000000', '9999999999', '200', '1', '1'])
ck('Tmax 77' in r and 'champion 5328275054' in r, 'E1 live: decade 10 range-legal reproduces (77, 5328275054)')
e2 = open(f'{R}/E2_glue.txt').read()
ck('j = 25: g = G/S in [0.57908237, 0.57908422]' in e2 and '385-style number (P geometric, whole past glues): 0.464782' in e2,
   'E2: g_25 bracket and the 385 prediction 0.464782')
lv = run(['python3', '-I', '-B', f'{S}/e2_437.py', '/tmp/b437/glue', '30', '/tmp/b437/e2v.txt'])
ck('check G_1 = 1/2 + (1/2) P(R < 3/4): 0.6907874588 vs 0.6907874588' in lv, 'E2 live (depth 30): G_1 identity')
ct = run(['python3', '-I', '-B', f'{S}/ctrl437.py', '/tmp/b437/bs']); ck('CONTROLS ALL PASS' in ct, 'lethal controls C1-C4')
h = run(['python3', '-I', '-B', f'{PF}/harness294/blindspot_harness.py', '--selftest']); ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = run(['python3', '-I', '-B', f'{PF}/reposync411/scripts/namescan411.py', f'{B}/build437.md']); ck('NAME SCAN CLEAN' in n, 'namescan411 on build437.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
