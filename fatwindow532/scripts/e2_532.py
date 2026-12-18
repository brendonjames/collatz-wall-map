#!/usr/bin/env python3
"""Build 532 E2: the exact forbidden-gap list F up to DMAX (default 10^6) from the two-neighbour rule.
Engine: 492's decomp492.py (itself 463's interval engine) loaded read-only from its source text; g in exact integers (492's recursion).
Precision is dynamic: every remainder r_q (q a 1 of g) is first boxed to 256 bits; any interval test the box cannot decide is
re-done with a BITS2-bit box (default 4096) for that q only.  A test still undecided after that is reported (none expected).
usage: e2_532.py DMAX OUT.txt OUT.json [BITS2]"""
import sys, json, time, types
from fractions import Fraction as F
from collections import Counter
sys.dont_write_bytecode = True
import gmpy2
from gmpy2 import mpz
DMAX = int(sys.argv[1]); outp, jp = sys.argv[2], sys.argv[3]; BITS2 = int(sys.argv[4]) if len(sys.argv) > 4 else 4096
src = open('/mnt/project-files/greedyrise492/scripts/decomp492.py').read().split("if __name__ == '__main__':")[0]
eng = types.ModuleType('eng492'); exec(compile(src, 'decomp492.py', 'exec'), eng.__dict__)
out = []; say = lambda s: (print(s, flush=True), out.append(s))
t0 = time.time()
def run_g(NMAX, want, bits):
    """ones (all 1-positions < NMAX) and floor(r_q 2^bits) for q in want"""
    N = mpz(3); P = mpz(2); ones = []; top = {}
    for t in range(NMAX):
        if N >= P:
            ones.append(t)
            if want is None or t in want:
                sh = (t + 1) - bits; top[t] = int(N >> sh) if sh >= 0 else int(N << -sh)
            N -= P
        N *= 3; P <<= 1
    return ones, top
ones, top = run_g(DMAX + 1, None, 256)
say(f'g to {DMAX + 1} letters: {len(ones)} ones ({time.time() - t0:.0f} s)')
runs = [ones[k] - ones[k - 1] - 1 for k in range(1, len(ones))]; LMAX = max(runs)
EV = {l: eng.events(eng.IL(l)) for l in range(1, LMAX + 1)}
sh = {l: eng.share(EV, l, l + 2) for l in range(1, LMAX + 1)}
say(f'longest zero run {LMAX}; covered share of I_L (offset L + 2): ' + ', '.join(f'{l}:{float(s):.4f}' for l, s in sh.items() if s < 1))
def decide(k, tops, bits):
    p = ones[k]; q1 = ones[k - 1]; L1 = p - q1 - 1; two = 2 ** bits
    a0 = eng.AMBIG[0]
    r1 = (F(tops[q1], two), F(tops[q1] + 1, two)) if q1 else (eng.H, eng.H)
    cov = eng.covered(EV, L1, L1 + 2, *r1)
    if not cov and L1 == 1 and k >= 2:
        q2 = ones[k - 2]; L2 = q1 - q2 - 1
        cov = eng.covered(EV, L2, L2 + 4, F(tops[q2], two), F(tops[q2] + 1, two))
    return cov, eng.AMBIG[0] > a0
pred = set(); undecided = []
for k in range(1, len(ones)):
    p = ones[k]
    if p + 1 > DMAX: break
    cov, amb = decide(k, top, 256)
    if amb and not cov: undecided.append(k); continue
    if not cov: pred.add(p + 1)
say(f'pass 1 (256-bit boxes): {len(pred)} forbidden, {len(undecided)} cases with an undecided interval test ({eng.AMBIG[0]} undecided tests)')
still = 0
if undecided:
    want = {ones[k - 1] for k in undecided} | {ones[k - 2] for k in undecided if k >= 2}
    _, top2 = run_g(DMAX + 1, want, BITS2)
    for k in undecided:
        cov, amb = decide(k, top2, BITS2)
        if amb and not cov: still += 1
        elif not cov: pred.add(ones[k] + 1)
say(f'pass 2 ({BITS2}-bit boxes on those q only): still undecided {still}')
Fl = sorted(pred | ({1} if 1 in set(json.load(open('/mnt/project-files/detour17_463/raw/E1_scan_2e5.json'))['forb']) else set()))   # the base gap 1, as in 463's list
old = json.load(open('/mnt/project-files/detour17_463/raw/E1_scan_2e5.json'))['forb']
olds = {d for d in old if d >= 2}; news = {d for d in Fl if 2 <= d <= 199600}
say(f'agreement with 463 / 492 on [2, 199600]: {news == olds} (463: {len(olds)}, here {len(news)})')
Fs = set(Fl); oneset = set(ones); prev = {ones[k]: ones[k - 1] for k in range(1, len(ones))}
mech = {}
for d in Fl:
    p = d - 1
    if p == 0: mech[d] = ('base', 0); continue
    L1 = p - prev[p] - 1; mech[d] = ('seeded', L1) if (L1 + 1) in Fs else ('partial', L1)
say(f'F up to {DMAX}: {len(Fl)} values; per letter {len(Fl) / DMAX:.6f}')
say('by decade: seeded / partial / base, seeded share, two-zero (L1 = 2) share')
for lo, hi in [(10, 100), (100, 1000), (1000, 10 ** 4), (10 ** 4, 10 ** 5), (10 ** 5, 10 ** 6 + 1), (1, DMAX + 1)]:
    c = Counter(m for d, (m, l) in mech.items() if lo <= d < hi); n = sum(c.values()); two_ = sum(1 for d, (m, l) in mech.items() if lo <= d < hi and l == 2)
    if n: say(f'  [{lo}, {hi}): {c["seeded"]} / {c["partial"]} / {c["base"]}   seeded {c["seeded"] / n:.4f}   two-zero {two_ / n:.4f}   (n = {n})')
byL = Counter(l for d, (m, l) in mech.items() if d > 1)
say('by run class L1: ' + ', '.join(f'{l}:{byL[l]}' for l in sorted(byL)))
newseed = sorted({l for d, (m, l) in mech.items() if m == 'seeded'})
say(f'seeding classes that occur: L1 in {newseed} (L1 + 1 in F)')
json.dump(dict(DMAX=DMAX, F=Fl, undecided1=len(undecided), undecided2=still, agree463=news == olds, LMAX=LMAX), open(jp, 'w'))
say(f'time {time.time() - t0:.0f} s')
open(outp, 'w').write('\n'.join(out) + '\n')
