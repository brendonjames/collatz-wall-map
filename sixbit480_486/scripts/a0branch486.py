#!/usr/bin/env python3
"""a0branch486.py -- closes the a = 0 branch of six-bit weight 3:  2^g + 2^h + 2^i + 2^j + 2^k = 3^b + 3^c  (b < c, b >= 1).
Pins: g in {1, 2} (2-part of 3^b (1 + 3^(c-b)) is 2 or 4);  mod 3: odd count among {g, h, i, j, k} is 1 or 4.
Threshold T = 24 (so the genuine 4,785,156 = 2^2 + 2^10 + 2^16 + 2^19 + 2^22 = 3^7 + 3^14 sits inside the finite part).
  stage A: h >= 24          (E = 2^g, 4 free)        stage B: h <= 23 < i   (3 free)
  stage C: i <= 23 < j      (2 free)                 stage D: j <= 23 < k   (1 free)
  stage E: k <= 23: exact enumeration.
Each sieve job: cells b mod 2^22, c forced by the 2-adic log mod 2^24; locks 65537, 257, 5, 17, 41, 193 alone, joint clock 32,
lift to 480, refine 97 + 414721, then 23041; surviving states go to refine486.py.
usage: a0branch486.py OUTDIR"""
import sys, os, subprocess, itertools, time
sys.dont_write_bytecode = True
BIN = '/tmp/sieve486'; MM = 5 * 17 * 257 * 65537; T = 24
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
log = open(out + '/E2_a0_branch.txt', 'w')
def w(x=''): log.write(x + '\n'); log.flush(); print(x, flush=True)
def mask_for(fixed, nf):
    of = sum(x & 1 for x in fixed); return sum(1 << n for n in range(nf + 1) if n + of in (1, 4))
def line(tag, E, m): return f'{tag} {m} {E % (1 << T)} {E % MM} {E % 41} {E % 193} {E % 97} {E % 414721} {E % 23041}\n'
grand = {}
allstates = []
for nf, stage in ((4, 'A'), (3, 'B'), (2, 'C'), (1, 'D')):
    nfix = 4 - nf; jobs = []
    for g in (1, 2):
        for rest in itertools.combinations(range(g + 1, T), nfix):
            fixed = (g,) + rest; E = sum(1 << x for x in fixed); m = mask_for(fixed, nf)
            if m == 0: continue
            jobs.append(('F' + '_'.join(map(str, fixed)), E, m))
    t0 = time.time()
    r = subprocess.run([BIN, '2', str(nf), str(T), '0', '-1', 'batch'], input=''.join(line(t, E, m) for t, E, m in jobs), capture_output=True, text=True, check=True).stdout
    J = [l for l in r.splitlines() if l.startswith('JOB')]; S = [l for l in r.splitlines() if 'STATE' in l]
    tot = {}
    for l in J:
        f = l.split(':')[1].split()
        for k, v in zip(f[0::2], f[1::2]): tot[k] = tot.get(k, 0) + int(v)
    w(f'stage {stage}: {nf} free, {len(jobs)} slices, {time.time() - t0:.1f} s; totals ' + ' '.join(f'{k} {v}' for k, v in tot.items()))
    for l in J:
        if ' ref 0 ' not in l: w('  ' + l)
    for l in S: w('  ' + l); allstates.append(l)
    grand[stage] = tot
open(out + '/E2_a0_states.txt', 'w').write(''.join(l.split(' ', 1)[1] + '\n' for l in allstates))
# stage E: exact enumeration, all five exponents <= 23
hits = []
for g in (1, 2):
    for rest in itertools.combinations(range(g + 1, T), 4):
        N = (1 << g) + sum(1 << x for x in rest); d = []; v = N
        while v: d.append(v % 3); v //= 3
        if max(d) == 1 and sum(d) == 2 and d[0] == 0: hits.append((N, (g,) + rest, [t for t, x in enumerate(d) if x]))
w(f'stage E: exact enumeration of {sum(len(list(itertools.combinations(range(g + 1, T), 4))) for g in (1, 2))} five-bit numbers with g in (1, 2), top bit <= 23: {len(hits)} weight-2 hits')
for N, e, z in hits: w(f'  {N + 1} = 1 + ' + ' + '.join(f'2^{x}' for x in e) + ' = 3^0 + ' + ' + '.join(f'3^{t}' for t in z))
w(f'states left for the greedy refiner: {len(allstates)}')
