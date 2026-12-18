#!/usr/bin/env python3
"""Build 466 P0/E1 driver.
P0 (d = 2 reduction): two words at swap distance 2 either move ONE one by two places (Delta N = +-3 m^a 2^b) or two ones by one
place each (Delta N = m^(a2) 2^(b1) (+-m^alpha +- 2^beta), alpha = index gap >= 1, beta = position gap >= 1).  With gcd(D, 2m) = 1:
   d = 2 collision possible  =>  |D| | 3   or   |D| | m^alpha +- 2^beta  for some 1 <= alpha <= U-1, 1 <= beta <= L-2.
This scans all (alpha, beta) in O(U L) per slice.
E1: runs the exact realizable-structure sieve (sieve466.c) on every slice (L, U) with L = floor or ceil of U log2 m, L <= LMAX.
usage: e1_466.py SIEVE_BINARY"""
import sys, os, math, subprocess, time, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
SV = sys.argv[1]
out = open(os.path.join(RAW, 'E1_sieve.txt'), 'w')
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n'); out.flush()
def d2_candidates(m, L, U):
    D = abs(2 ** L - m ** U); hits = []
    if 3 % D == 0: hits.append(('3', 0, 0))
    for al in range(1, U):
        for be in range(1, L - 1):
            for sg in (1, -1):
                v = m ** al + sg * 2 ** be
                if v % D == 0: hits.append((('+' if sg > 0 else '-'), al, be))
    return D, hits
res = []
for m, LMAX, UMAX in [(3, 65, 41), (5, 65, 27)]:
    P(f'=== {m}x+1: slices L = floor/ceil(U log2 {m}), L <= {LMAX}')
    P('  L   U  side  |D|                       d=2 algebra (|D| | 3 or m^a +- 2^b)     sieve DMAX   result      wall')
    for U in range(1, UMAX + 1):
        x = U * math.log2(m)
        for L in sorted({math.floor(x), math.ceil(x)}):
            if L < 2 or L > LMAX or L < U: continue
            D = 2 ** L - m ** U
            if D == 0: continue
            Dabs, h2 = d2_candidates(m, L, U)
            dmax = 5 if L <= 40 else 4
            t = time.time()
            o = subprocess.run([SV, str(m), str(L), str(U), str(dmax)], capture_output=True, text=True).stdout
            wall = time.time() - t
            gap = [l for l in o.splitlines() if l.startswith('GAP')][0]
            dl = {int(l.split()[1]): int(l.split()[3]) for l in o.splitlines() if l.startswith('d ')}
            ex2 = [l for l in o.splitlines() if l.startswith('d 2 ')][0]
            P(f'{L:3d} {U:3d}  {"P" if D > 0 else "N"}  {Dabs:<24d}  {str(h2[:3]) if h2 else "none":<38s}  {dmax}   {gap:<26s} {wall:6.1f}s')
            res.append(dict(m=m, L=L, U=U, D=Dabs, side='P' if D > 0 else 'N', d2_alg=len(h2) > 0, d2_sieve=dl.get(2, 0), gap=gap, dmax=dmax, hits=dl))
json.dump(res, open(os.path.join(RAW, 'E1_sieve.json'), 'w'), indent=0)
# consistency: the sieve can only find d = 2 where the algebra allows it
bad = [r for r in res if r['d2_sieve'] > 0 and not r['d2_alg']]
P(f'consistency: slices where the sieve finds d = 2 but the algebra forbids it: {len(bad)}')
P(f'slices with any d = 2 collision: {[(r["m"], r["L"], r["U"]) for r in res if r["d2_sieve"] > 0]}')
P(f'slices where the d = 2 algebra has a candidate but no realizable pair: {[(r["m"], r["L"], r["U"]) for r in res if r["d2_alg"] and r["d2_sieve"] == 0]}')
