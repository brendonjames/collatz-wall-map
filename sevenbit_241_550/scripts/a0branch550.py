#!/usr/bin/env python3
"""a0branch550.py -- Build 550: the a = 0 branch of SEVEN-bit weight 3, after 486's five-bit version (a0branch486.py, read only).
With a = 0 one of the seven bits must be 2^0 (the right side 1 + 3^b + 3^c is odd, the other bits are even); strip it:
    2^g + 2^h + 2^i + 2^j + 2^k + 2^l = 3^b + 3^c,  1 <= g < h < ... < l,  0 <= b <= c  (repeated trits allowed, as in 528's census).
The sieve cells run b over every residue mod 2^22 (so b = c is inside); b = 0 changes the mod 3 pin, so it gets its own pass
(env SIEVE_BONLY=0: only the cell b = 0, odd count in {1, 4}).
Pins (PROVED, by hand), for b >= 1:
  g in {1, 2}: the 2-part of 3^b (1 + 3^(c-b)) is 2 (c - b even) or 4 (c - b odd).
  mod 3: each 2^x is +-1 and the right side is 0, so (#even - #odd) = 6 - 2 #odd = 0 mod 3, i.e. #odd in {0, 3, 6}.
Threshold T = 24 (2-adic log mod 2^24, cells b mod 2^22).
  stage A: h >= 24 (5 free)   B: h <= 23 < i (4 free)   C: i <= 23 < j (3 free)   D: j <= 23 < k (2 free)
  stage E: k <= 23 < l (1 free)   stage F: l <= 23, exact enumeration.
Each sieve job runs sieve550 (locks 65537, 257, 5, 17, 41, 193; joint clock 32; lift to 480; 97 + 414721; 23041; 241).
usage: a0branch550.py OUTDIR [stages, default ABCDE]"""
import sys, os, subprocess, itertools, time
sys.dont_write_bytecode = True
BIN = '/tmp/sieve550'; MM = 5 * 17 * 257 * 65537; T = 24
out = sys.argv[1]; os.makedirs(out, exist_ok=True); want = sys.argv[2] if len(sys.argv) > 2 else 'ABCDEF'
SUF = '_b0' if os.environ.get('SIEVE_BONLY') == '0' else ''
log = open(out + f'/E3_a0_branch{SUF}.txt', 'a')
def w(x=''): log.write(x + '\n'); log.flush(); print(x, flush=True)
B0 = os.environ.get('SIEVE_BONLY') == '0'   # the b = 0 pass: six bits = 1 + 3^c, mod 3 gives #odd in {1, 4}
ODD = (1, 4) if B0 else (0, 3, 6)
def mask_for(fixed, nf):
    of = sum(x & 1 for x in fixed); return sum(1 << n for n in range(nf + 1) if (n + of) in ODD)
def line(tag, E, m): return f'{tag} {m} {E % (1 << T)} {E % MM} {E % 41} {E % 193} {E % 97} {E % 414721} {E % 23041} {E % 241}\n'
for nf, stage in ((5, 'A'), (4, 'B'), (3, 'C'), (2, 'D'), (1, 'E')):
    if stage not in want: continue
    nfix = 5 - nf; jobs = []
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
    w(f'stage {stage}{" (b = 0 pass, odd count 1 or 4)" if B0 else ""}: {nf} free, {len(jobs)} slices, {time.time() - t0:.1f} s; totals ' + ' '.join(f'{k} {v}' for k, v in tot.items()))
    for l in J:
        if ' c23041 0 ' not in l: w('  ' + l)
    open(out + f'/E3_a0_states_{stage}{SUF}.txt', 'w').write(''.join(l + '\n' for l in S))
    w(f'  stage {stage}: {len(S)} states pass 241 (written to E3_a0_states_{stage}{SUF}.txt)')
if 'F' in want:
    hits = []; n = 0
    for g in (1, 2):
        for rest in itertools.combinations(range(g + 1, T), 5):
            n += 1; N = (1 << g) + sum(1 << x for x in rest); d = []; v = N
            while v: d.append(v % 3); v //= 3
            if sum(d) == 2 and max(d) <= 2: hits.append((N, (g,) + rest, sorted(t for t, x in enumerate(d) for _ in range(x))))
    w(f'stage F: exact enumeration of {n} six-bit numbers with g in (1, 2), top bit <= 23: {len(hits)} weight-2 hits (3^b + 3^c with 0 <= b <= c: two 1-digits or one 2-digit in base 3)')
    for N, e, z in hits: w(f'  {N + 1} = 2^0 + ' + ' + '.join(f'2^{x}' for x in e) + ' = 3^0 + ' + ' + '.join(f'3^{t}' for t in z))
