#!/usr/bin/env python3
"""Build 487 verifier -> nafpoly487/raw/verify.txt only (scratch in /tmp/v487).  Run: python3 -I -B verify487.py [DIR]"""
import os, sys, re, json, random, itertools, subprocess
sys.dont_write_bytecode = True
D = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/nafpoly487'
sys.path.insert(0, D + '/scripts')
from reachauto487 import build, minimise, values
from fractions import Fraction as Fr
out = []; nok = nall = 0
def chk(name, ok, info=''):
    global nok, nall; nall += 1; nok += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name} {info}')
# 1. carry lemma, both directions, random vectors
random.seed(487); good = True
for _ in range(3000):
    n = random.choice([4, 6, 8, 10]); F = 2 ** n + 1
    d = [random.randint(-4, 4) for _ in range(n)]
    zero = sum(x * 2 ** i for i, x in enumerate(d)) % F == 0
    # search carries: c_{n-1} = k determines all (c_i = (d_i + c_{i-1}) / 2 with c_{-1} = -k)
    found = False
    for k in range(-5, 6):
        c = -k; ok = True
        for i in range(n):
            if (d[i] + c) % 2: ok = False; break
            c = (d[i] + c) // 2
        if ok and c == k: found = True
    good &= found == zero
chk('carry lemma: sum d_i 2^i == 0 mod 2^n+1  <=>  closed carry cycle (3000 random vectors, n = 4..10)', good)
# 2. automaton == brute force reach, small n, every r <= 4 and every single-o mask, plus any / mod3
def brute(n, r, mask):
    F = 2 ** n + 1; S = set()
    for t in itertools.combinations_with_replacement(range(2 * n), r):
        if (mask >> sum(x & 1 for x in t)) & 1: S.add(sum(pow(2, x, F) for x in t) % F)
    return len(S)
agree = True; cnt = 0
for r in range(1, 5):
    masks = [1 << o for o in range(r + 1)] + [(1 << (r + 1)) - 1, sum(1 << o for o in range(r + 1) if (o - 2 * (r + 1)) % 3 == 0)]
    for mask in masks:
        T, AA, s0 = minimise(*build(r, mask)); v = values(T, AA, s0, 6)
        for n in (4, 6, 8, 10, 12):
            if r == 4 and n == 12: continue
            agree &= v[n] == brute(n, r, mask); cnt += 1
chk('automaton count == brute-force reach (r = 1..4, every mask, n = 4..12)', agree, f'{cnt} cases')
# 3. the two headline polynomials and the full proof table
P31 = lambda n: 1 + Fr(n * (n * n - 2 * n - 4), 2); P4 = lambda n: 1 + Fr(n * (5 * n ** 3 - 32 * n * n - 32 * n + 512), 24)
chk('R_31(16) = 1761 and R_4,mod3(16) = 8193 from the stated polynomials', P31(16) == 1761 and P4(16) == 8193)
pr = json.load(open(D + '/raw/P0_proof_r5.json'))
chk('proof table: every (r <= 5, mask) row of 456 PROVED for all even n >= its start', all(v['proved'] for v in pr.values()) and len(pr) == 30, f'{len(pr)} rows')
chk('R_31 proved from n >= 8 and R_4,mod3 from n >= 8, with R(16) = 1761, 8193', pr['3:1']['n0'] == 8 and pr['4:mod3']['n0'] == 8 and pr['3:1']['R16'] == 1761 and pr['4:mod3']['R16'] == 8193)
chk('starting points are sharp: R_31(6) != P(6) and R_4,mod3(6) != P(6)', pr['3:1']['small']['6'] != P31(6) and pr['4:mod3']['small']['6'] != P4(6), f"{pr['3:1']['small']['6']} vs {P31(6)}; {pr['4:mod3']['small']['6']} vs {P4(6)}")
# independent re-proof of the two headline rows here (fresh automaton, recurrence bound)
for (r, mask, P, lab) in ((3, 2, P31, 'R_31'), (4, 18, P4, 'R_4,mod3')):
    T, AA, s0 = minimise(*build(r, mask)); K = len(T); L = K + r + 1
    v = values(T, AA, s0, 4 + L + 2)
    chk(f'{lab}: fresh automaton (K = {K}) equals the polynomial on {L + 2} consecutive even n from 8 (>= K + r + 1 needed)', all(v[n] == P(n) for n in range(8, 2 * (4 + L + 2) + 1, 2)))
C = open(D + '/raw/P0_cluster_r3.txt').read()
chk('flip-chain cluster model reproduces R_31 for n = 8..30', 'model == R_31 for every even n in [8, 30]: True' in C)
# 4. E2
J = open(D + '/raw/E2_jsets.txt').read()
N3 = (2 ** 16 + 1) * (2 ** 32 + 1)
J3 = set()
for t in itertools.combinations_with_replacement(range(64), 3):
    if sum(x & 1 for x in t) == 1: J3.add(sum(pow(2, x, N3) for x in t) % N3)
chk('clock-64 sets: |J3| = 16400, 641 alone saturated, |J2| = 16384, 6700417 alone 15297', len(J3) == 16400 and len({v % 641 for v in J3}) == 641 and len({v % (65537 * 641) for v in J3}) == 16384 and len({v % 6700417 for v in J3}) == 15297)
k12 = open(D + '/raw/E2_join_K12.txt').read(); k14 = open(D + '/raw/E2_join_K14.txt').read()
chk('456 regression: 65537 candidates 230,815,080 (K = 12) and 14,771,998,052 (K = 14)', 'after 65537: 230815080;' in k12 and 'after 65537: 14771998052;' in k14)
chk('641 lens: 3,362,414 (K = 12) and 214,426,198 (K = 14), cut 68.6x and 68.9x against 68.9 predicted', 'after 65537*641: 3362414;' in k12 and 'after 65537*641: 214426198;' in k14)
chk('6700417 lens: 0 (K = 12) and 48 (K = 14) candidates left', 'after 65537*641*6700417: 0;' in k12 and 'after 65537*641*6700417: 48;' in k14)
pl = open(D + '/raw/E2_plant1_K10.txt').read() + open(D + '/raw/E2_plant2_K12.txt').read()
chk('controls: both of 456 planted quadruples pass all three lenses', pl.count('passes all three lenses: yes') == 2)
os.makedirs('/tmp/v487', exist_ok=True)
subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', '/tmp/v487/join487', D + '/scripts/join487.c'], check=True)
r10 = subprocess.run(['/tmp/v487/join487', '10', D + '/raw/E2_J3_residues.txt'], capture_output=True, text=True).stdout
chk('K = 10 rerun: 65537 count = 456 archive (3,614,104)', 'after 65537: 3614104;' in r10, r10.splitlines()[-1][:90])
open(D + '/raw/verify.txt', 'w').write('\n'.join(out) + f'\n{nok}/{nall} PASS\n')
print('\n'.join(out)); print(f'{nok}/{nall} PASS')
