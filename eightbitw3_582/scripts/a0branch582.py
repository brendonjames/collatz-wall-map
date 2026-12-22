#!/usr/bin/env python3
"""a0branch582.py -- Build 582: the a = 0 branch of EIGHT-bit weight 3, after 550's seven-bit version (a0branch550.py, read only).
    1 + 2^f1 + ... + 2^f7 = 3^a + 3^b + 3^c,  1 <= f1 < ... < f7,  0 <= a <= b <= c.
With a = 0 one bit must be 2^0 (the right side 1 + 3^b + 3^c is odd; every other bit is even); strip it:
    2^g + 2^h + 2^i + 2^j + 2^k + 2^l + 2^m = 3^b + 3^c,  1 <= g < ... < m,  0 <= b <= c  (repeated trits allowed, as in the censuses).
Pins (PROVED, by hand; the verifier re-derives them by brute force):
  g in {1, 2}: 3^b (1 + 3^(c-b)) has 2-part 2 (c - b even) or 4 (c - b odd).
  mod 3, b >= 1: each 2^x is +-1, the right side is 0: 7 - 2 #odd = 0 mod 3, i.e. #odd in {2, 5}.
  mod 3, b = 0:  the right side is 1 + 3^c = 1: 7 - 2 #odd = 1 mod 3, i.e. #odd in {0, 3, 6}  (own pass, the cell b = 0 pinned).
Threshold T = 24 (2-adic log mod 2^24, cells b mod 2^22), as in 550.
  stage A: h >= 24 (6 free)   B: h <= 23 < i (5 free)   C: i <= 23 < j (4 free)   D: j <= 23 < k (3 free)   E: k <= 23 < l (2 free)
  stage F: l <= 23 < m (1 free)   box: m <= 23, exact enumeration.
Each sieve job runs sieve582 (= 550's sieve verbatim: locks 65537, 257, 5, 17, 41, 193; clock 480; 97 + 414721; 23041; 241).
usage: a0branch582.py BIN OUTDIR [stages, default ABCX]   (X = the exact box)"""
import sys, os, subprocess, itertools, time
sys.dont_write_bytecode = True
BIN = sys.argv[1]; MM = 5 * 17 * 257 * 65537; T = 24
out = sys.argv[2]; os.makedirs(out, exist_ok=True); want = sys.argv[3] if len(sys.argv) > 3 else 'ABCX'
B0 = os.environ.get('SIEVE_BONLY') == '0'
SUF = '_b0' if B0 else ''
ODD = (0, 3, 6) if B0 else (2, 5)
log = open(out + f'/E1_a0_branch{SUF}.txt', 'a')
def w(x=''): log.write(x + '\n'); log.flush(); print(x, flush=True)
def mask_for(fixed, nf):
    of = sum(x & 1 for x in fixed); return sum(1 << n for n in range(nf + 1) if (n + of) in ODD)
def line(tag, E, m): return f'{tag} {m} {E % (1 << T)} {E % MM} {E % 41} {E % 193} {E % 97} {E % 414721} {E % 23041} {E % 241}\n'
for nf, stage in ((6, 'A'), (5, 'B'), (4, 'C'), (3, 'D'), (2, 'E'), (1, 'F')):
    if stage not in want: continue
    nfix = 6 - nf; jobs = []
    for g in (1, 2):
        for rest in itertools.combinations(range(g + 1, T), nfix):
            fixed = (g,) + rest; E = sum(1 << x for x in fixed); m = mask_for(fixed, nf)
            if m == 0: continue
            jobs.append(('F' + '_'.join(map(str, fixed)), E, m))
    t0 = time.time()
    r = subprocess.run([BIN, '2', str(nf), str(T), '0', '-1', 'batch'], input=''.join(line(t, E, m) for t, E, m in jobs),
                       capture_output=True, text=True, check=True, env=dict(os.environ)).stdout
    J = [l for l in r.splitlines() if l.startswith('JOB')]; S = [l for l in r.splitlines() if 'STATE' in l]
    tot = {}
    for l in J:
        f = l.split(':')[1].split()
        for k, v in zip(f[0::2], f[1::2]): tot[k] = tot.get(k, 0) + int(v)
    w(f'stage {stage}{" (b = 0 pass, odd count 0, 3 or 6)" if B0 else ""}: {nf} free, {len(jobs)} slices, {time.time() - t0:.1f} s; totals ' + ' '.join(f'{k} {v}' for k, v in tot.items()))
    for l in J:
        if ' c23041 0 ' not in l: w('  ' + l)
    open(out + f'/E1_a0_states_{stage}{SUF}.txt', 'w').write(''.join(l + '\n' for l in S))
    w(f'  stage {stage}: {len(S)} states pass 241 (written to E1_a0_states_{stage}{SUF}.txt)')
if 'X' in want and not B0:
    hits = []; n = 0
    for g in (1, 2):
        for rest in itertools.combinations(range(g + 1, T), 6):
            n += 1; N = (1 << g) + sum(1 << x for x in rest); d = []; v = N
            while v: d.append(v % 3); v //= 3
            if sum(d) == 2: hits.append((N, (g,) + rest, sorted(t for t, x in enumerate(d) for _ in range(x))))
    w(f'box: exact enumeration of {n} seven-bit numbers with g in (1, 2), top bit <= 23: {len(hits)} weight-2 hits (3^b + 3^c with 0 <= b <= c)')
    for N, e, z in hits: w(f'  {N + 1} = 2^0 + ' + ' + '.join(f'2^{x}' for x in e) + ' = 3^0 + ' + ' + '.join(f'3^{t}' for t in z))
