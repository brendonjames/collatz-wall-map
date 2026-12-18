#!/usr/bin/env python3
"""Build 533 P0/E1: (a) list every gate pair (N, K), N <= NMAX, with 3^N < 2^K < 5 * 3^N (exact integer test near the boundary);
(b) read the 3^b walk (b, n, K) and form each seed's landing pair (N, K) = (n + b, K) (multiplying by 2^a shifts nothing, 441/491);
(c) by the gate (491, PROVED) a positive integer landing on a gate pair is 2^a 3^b with b < N, so (b) is the COMPLETE list of landings on gate pairs with N <= NMAX;
(d) report the softest landings (eps = K - N log2 3, 60-digit arithmetic) and whether (306, 485) is the unique non-trivial one below 0.0015.
usage: pairs533.py WALK NMAX OUT.txt OUT.json"""
import sys, json
from mpmath import mp, mpf, log
sys.dont_write_bytecode = True
mp.dps = 60
walk, NMAX = sys.argv[1], int(sys.argv[2]); out = []; say = lambda s: (print(s, flush=True), out.append(s))
L3 = log(3) / log(2); L5 = log(5) / log(2)
# (a) gate pairs
gate = 0; gate_exact_checks = 0
for N in range(0, NMAX + 1):
    lo = int(mp.floor(N * L3)) + 1; hi = int(mp.floor(N * L3 + L5))
    for K in range(lo, hi + 1):
        x = K - N * L3
        if x < mpf('1e-30') or L5 - x < mpf('1e-30'):      # too close to call in floating point: decide in exact integers
            gate_exact_checks += 1
            if not (3 ** N < 2 ** K < 5 * 3 ** N): continue
        gate += 1
say(f'(a) gate pairs (N, K) with N <= {NMAX} and 3^N < 2^K < 5 * 3^N: {gate} (exact-integer tie-breaks needed: {gate_exact_checks})')
# (b) landings
rows = [tuple(map(int, l.split())) for l in open(walk)]
rows.sort(); bmax = rows[-1][0]
pairs = {}
for b, n, K in rows:
    N = n + b
    if N <= NMAX: pairs.setdefault((N, K), []).append(b)
say(f'(b) walk: b = 0..{bmax} ({len(rows)} seeds 3^b); distinct landing pairs with N <= {NMAX}: {len(pairs)}')
eps = {p: p[1] - p[0] * L3 for p in pairs}
ingate = [p for p in pairs if 0 < eps[p] < L5]
say(f'(c) landing pairs inside the gate (0 < eps < log2 5): {len(ingate)} of {len(pairs)}; landing pairs outside it: {len(pairs) - len(ingate)} (those need a factor x\' >= 5, so other seeds can share them)')
srt = sorted(pairs, key=lambda p: eps[p])
say('(d) the 15 softest landing pairs (eps ascending):')
for p in srt[:15]:
    bs = pairs[p]
    say(f'    ({p[0]}, {p[1]})  eps = {mp.nstr(eps[p], 8)}  seeds 3^b, b = {bs[:6]}{" ..." if len(bs) > 6 else ""} ({len(bs)})')
soft = [p for p in srt if eps[p] < mpf('0.0015') and p != (0, 0)]
say(f'    non-trivial landing pairs with eps < 0.0015: {soft}  -> (306, 485) unique: {soft == [(306, 485)]}')
nxt = [p for p in srt if p not in ((0, 0), (306, 485))][0]
say(f'    next softest after (306, 485): ({nxt[0]}, {nxt[1]}) eps = {mp.nstr(eps[nxt], 8)}, ratio to (306, 485): {mp.nstr(eps[nxt] / eps[(306, 485)], 6)}')
# how soft is the gate in general: best rational approximations below NMAX (the pairs with smallest eps among ALL gate pairs)
best = []; bestv = mpf(1)
for N in range(1, NMAX + 1):
    K = int(mp.floor(N * L3)) + 1; x = K - N * L3
    if x < bestv: bestv = x; best.append((N, K, x))
say('    record-soft gate pairs (smallest eps so far), N <= NMAX: ' + ', '.join(f'({N}, {K}) {mp.nstr(x, 4)}{" LANDED" if (N, K) in pairs else ""}' for N, K, x in best[-8:]))
json.dump(dict(NMAX=NMAX, gate=gate, npairs=len(pairs), ingate=len(ingate), softest=[[p[0], p[1], float(eps[p]), pairs[p][:8]] for p in srt[:30]],
               unique306=soft == [(306, 485)], nxt=[nxt[0], nxt[1], float(eps[nxt])], records=[[N, K, float(x), (N, K) in pairs] for N, K, x in best]), open(sys.argv[4], 'w'), indent=1)
open(sys.argv[3], 'w').write('\n'.join(out) + '\n')
