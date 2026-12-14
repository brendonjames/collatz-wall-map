#!/usr/bin/env python3
"""e2_390.py -- anatomy of Build 358's cone champions: how much of each word is spent shadowing a closed loop.
For every position, find the longest stretch that is periodic with letter-period p <= PMAX and covers >= 2 full laps.
Greedy left-to-right cover by the stretch covering the most letters.  Each stretch's lap word gets its periodic point,
integer or not, and its tape density.  Also: exact counts of laps of the B_5 4-cycles (31, 37, 61, all rotations)."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/lapleak390/scripts')
from loops390 import *

W32 = 'LllLlLllSLSlLllLSllLlSLllLHlSlSlllSLlSLLlHLLLlllSLLSLLllLLlLlLlSHLlLLlHLSllSSlLLlLllLlSlHLlSSl'
W5 = ('lLllllLLllLlHllHlLllLHLlllLLHlllLLHlLLLlLHHLLLlLHLlLLlLLlLlHlllHlLLlLHlLHLLllllLlLLLLHlLllLLlHHlllLLLLHlLLHLLLHLHlHLlLl'
      'HlHLlLLllLLlLLLLLLLlLLLHHLLHLHLLHllHHLLLHHHHLLlHLHLLHlHHHlLHHHHLLHLHLllHLLLlLHLLLLHLLlLLHLllllHLLHllllllLHlLHLLLHHllll'
      'LLllLllHlllllHLlHLLHHHHlLlHLHllHLLLLLLHLLLllHlLlLHlllLlLHHLLLHHHL')
W32B = 'LllLLSLlLSLLllLLlLlSLLlLHLLLHLLLSLSLLLlLLllSlSllSLllSllLSlSLSlLSllSLLSlSlSL'
W5B = ('LllLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLlLllLlllLlHlLllHllLLLlHLHLLLLLlHlLLLHHLLLLLLLlHlLLlHlHlLHLHLlHlHlll'
       'LHlLLLHllHlllLHLllllHlLHHLlHllLLLHLlHLlLlLHlLLlHLLlHHllLLHLLllHlLLlLHLlLllHlLlHLlLllLHLHllLLLHLHlLlHlLLHLHlLHLLHHlHLlHlLLlLHLLHLLHllLlHLHL')
W5_4 = 'LllLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLL'

def runs(word, PMAX=12):
    n = len(word); best = []
    i = 0
    while i < n:
        top = None
        for p in range(1, PMAX + 1):
            j = i + p
            while j < n and word[j] == word[j - p]: j += 1
            if j - i >= 2 * p and (top is None or j - i > top[1] - top[0]): top = (i, j, p)
        if top: best.append(top); i = top[1]
        else: i += 1
    return best

def primitive(s):
    for p in range(1, len(s) + 1):
        if len(s) % p == 0 and s[:p] * (len(s) // p) == s: return s[:p]

def report(name, word, LET, P, out):
    n = len(word); nl = sum(ch in 'Ll' for ch in word)
    rs = []
    for i, j, p in runs(word):
        K, U, C = compose(primitive(word[i:i + p]), LET)
        if 2 ** K > P ** U and any(ch != 'H' for ch in word[i:i + p]): rs.append((i, j, p))
    cov = sum(j - i for i, j, p in rs)
    out(f'== {name}: {n} letters, {nl} long; stretches that repeat a CONTRACTING loop (>= 2 laps, period <= 12, not pure H): {len(rs)}, covering {cov} letters ({100 * cov / n:.1f}%)')
    for i, j, p in rs:
        lap = primitive(word[i:i + p]); K, U, C = compose(lap, LET); D = 2 ** K - P ** U
        from math import gcd
        if D > 0:
            g = gcd(C, D); xs = f'x = {C // g}/{D // g}' + (' (INTEGER)' if D // g == 1 else '')
        else: xs = f'expanding lap (2^{K} < {P}^{U})'
        out(f'   letters {i:>3}..{j - 1:>3}: lap {lap!r} x {(j - i) / len(lap):.2f}, (Kb, U) = ({K}, {U}), {xs}')
    return rs

def cycle_laps(word, cyc, out):
    rot = {c[k:] + c[:k]: c for c in cyc for k in range(len(c))}
    tot = 0; i = 0; segs = []
    while i < len(word):
        hit = None
        for r in rot:
            j = i
            while word[j:j + len(r)] == r: j += len(r)
            if j - i >= 2 * len(r) and (hit is None or j > hit[1]): hit = (i, j, r)
        if hit: segs.append(hit); tot += (hit[1] - hit[0]) // len(hit[2]); i = hit[1]
        else: i += 1
    out(f'   exact laps of the 4-cycles {cyc} (runs of >= 2 consecutive laps): {tot} laps in {len(segs)} runs; '
        + ', '.join(f'{r!r} x{(j - i) // len(r)} at {i}' for i, j, r in segs))
    return tot

def main(outp):
    o = open(outp, 'w')
    def out(x=''): o.write(x + '\n'); print(x)
    for nm, wd, LET, P, step in [('B_{3,2} K = 25 champion (358)', W32, LET32, 3, step32), ('B_5 K = 13 champion (358)', W5, LET5, 5, step5),
                                  ('B_5 K = 4 champion (358)', W5_4, LET5, 5, step5),
                                  ('B_{3,2} K = 25 most-binges record (358)', W32B, LET32, 3, step32), ('B_5 K = 13 most-binges record (358)', W5B, LET5, 5, step5)]:
        K, U, C = compose(wd, LET)
        # the seed of the word, recomputed: r_W = least X following the word
        r = 0
        X = None
        for cand in [None]:
            pass
        report(nm, wd, LET, P, out)
        if P == 5:
            cycle_laps(wd, ['LLlH', 'lLLH', 'lllH'], out)
        else:
            cycle_laps(wd, ['lS', 'S'], out)
            for lap in ['LLS', 'LlS', 'lLS', 'llS']:
                c = sum(1 for k in range(len(wd)) if wd.startswith(lap * 2, k))
                out(f'   occurrences of 2 consecutive laps of the (8, 5) loop {lap!r} (any start): {c}')
        out()
    o.close()

main(sys.argv[1])
