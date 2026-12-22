"""Build 589 S2: soft landings to N = NMAX from the 3^b walks.
Reads walk rows (b, n, K) from several files (533's b <= 80000, read-only, plus this build's), checks b = 0..NMAX are all present exactly once,
forms the landing pair (N, K) = (n + b, K) of each seed, and lists the softest landings eps = K - N log2 3 (60-digit arithmetic) with N <= NMAX.
The gate (491, PROVED): a positive integer landing on (N, K) with 3^N < 2^K < 5 * 3^N is 2^a 3^b with b < N, so every b < N <= NMAX is walked and
the list is COMPLETE for N <= NMAX.
usage: soft589.py NMAX OUT.txt OUT.json WALK1 [WALK2 ...]"""
import sys, json
from mpmath import mp, mpf, log
mp.dps = 60
NMAX = int(sys.argv[1]); out_txt, out_json = sys.argv[2], sys.argv[3]; files = sys.argv[4:]
L3 = log(3) / log(2); L5 = log(5) / log(2); out = []; say = lambda s: (print(s, flush=True), out.append(s))
rows = {}; dup = 0
for f in files:
    for l in open(f):
        b, n, K = map(int, l.split()); dup += b in rows; rows[b] = (n, K)
say(f'walk rows: {len(rows)} seeds from {len(files)} files, duplicates {dup}; b = 0..{NMAX} all present: {all(b in rows for b in range(NMAX + 1))}')
pairs = {}
for b, (n, K) in rows.items():
    if n + b <= NMAX: pairs.setdefault((n + b, K), []).append(b)
eps = {p: p[1] - p[0] * L3 for p in pairs}
ing = [p for p in pairs if 0 < eps[p] < L5]
say(f'landing pairs with N <= {NMAX}: {len(pairs)} ({len(ing)} inside the gate 0 < eps < log2 5)')
srt = sorted(pairs, key=lambda p: eps[p])
say('the 12 softest:')
for p in srt[:12]:
    bs = sorted(pairs[p]); say(f'    ({p[0]}, {p[1]})  eps = {mp.nstr(eps[p], 10)}  seeds b = {bs[:5]}{" ..." if len(bs) > 5 else ""} ({len(bs)})')
soft = [p for p in srt if eps[p] < mpf('0.0046') and p != (0, 0)]
say(f'non-trivial landings softer than 0.0046 with N <= {NMAX}: {soft}  -> unique (306, 485): {soft == [(306, 485)]}')
newp = sorted(p for p in pairs if p[0] > 80000)
say(f'landing pairs with 80000 < N <= {NMAX}: {len(newp)}; softest of them: ' + (f'{srt_new[0]} eps {mp.nstr(eps[srt_new[0]], 10)}' if (srt_new := sorted(newp, key=lambda p: eps[p])) else 'none'))
json.dump({'NMAX': NMAX, 'pairs': len(pairs), 'soft': [list(p) for p in soft], 'top12': [[p[0], p[1], str(eps[p])] for p in srt[:12]],
           'new': [[p[0], p[1], str(eps[p])] for p in srt_new[:12]]}, open(out_json, 'w'), indent=1)
open(out_txt, 'w').write('\n'.join(out) + '\n')
