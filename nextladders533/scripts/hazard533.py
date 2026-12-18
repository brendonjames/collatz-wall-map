#!/usr/bin/env python3
"""Build 533 E2 analysis: exact level-1 hazard of the tie tube by POST-SEAM age a = t - m*, for each m*, from the exhaustive counts
(raw/E2_tie_m*.txt).  Bins of 8 ages.  Reports rate, excess over 1/8, and the scale sigma = sqrt(p(1-p)/visits) (not sampling noise here:
the counts are exact; sigma only says how big a deviation is relative to a coin with the same number of visits).
Onset = first post-seam bin whose rate exceeds 1/8 + 3 sigma AND stays above 1/8 in the next bin.
usage: hazard533.py RAWDIR OUT.txt OUT.json"""
import sys, json, glob, os, math
sys.dont_write_bytecode = True
raw = sys.argv[1]; out = []; say = lambda s: (print(s, flush=True), out.append(s))
res = {}
for f in sorted(glob.glob(os.path.join(raw, 'E2_tie_m*.txt')), key=lambda p: int(p.split('_m')[1].split('.')[0])):
    lines = open(f).read().splitlines(); M = int(lines[0].split()[1]); cnt = int(lines[0].split('count')[1].split()[0])
    lv1 = [tuple(map(int, x.split('/'))) for x in lines[1].split()[2:]]
    esc = list(map(int, lines[4].split()[1:]))
    bins = {}
    for t, (v, u) in enumerate(lv1):
        a = t - M; b = a // 8 if a >= 0 else -1 - ((-a - 1) // 8)
        bv, bu = bins.get(b, (0, 0)); bins[b] = (bv + v, bu + u)
    rows = []
    for b in sorted(bins):
        v, u = bins[b]
        if v == 0: continue
        r = u / v; s = math.sqrt(0.125 * 0.875 / v); rows.append((b * 8, v, u, r, (r - 0.125) / s))
    onset = None
    for i, (a, v, u, r, z) in enumerate(rows):
        if a >= 0 and z > 3 and i + 1 < len(rows) and rows[i + 1][3] > 0.125: onset = a; break
    cens = esc[-1]; mean = sum(t * h for t, h in enumerate(esc)) / cnt
    res[M] = dict(count=cnt, rows=rows, onset=onset, censored=cens, mean_escape=mean)
    say(f'm* = {M}: {cnt} integers z0, mean escape {mean:.4f}, censored {cens}; level-1 hazard onset (post-seam age bin start): {onset}')
    say('   post-seam age bin: rate (excess sigma)  ' + '  '.join(f'{a:+d}:{r:.4f}({z:+.1f})' for a, v, u, r, z in rows if -16 <= a <= 96 and v >= 1000))
onsets = {M: r['onset'] for M, r in res.items()}
say(f'onset by m*: {onsets}')
json.dump({str(M): r for M, r in res.items()}, open(sys.argv[3], 'w'), indent=1)
open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
