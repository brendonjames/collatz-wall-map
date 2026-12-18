"""Build 492 P0/E1: where the forbidden gaps come from.
For every forbidden gap D = p + 1 <= 199,600 (463's exact list), p is a 1 of g; q1 = the previous 1, L1 = p - q1 - 1.
  SEEDED  : L1 + 1 is itself forbidden, so offset L1 + 2 is impossible for every r (463, PROVED) and p + 1 is forced.
  PARTIAL : I_L1 is only partly covered and r_q1 sits in the uncovered part.
  (A two-step miss would need L1 = 1 with both neighbours failing; I_1 is fully covered, so none can occur.)
Also re-derives the whole forbidden list to 199,600 from the two-neighbour rule on exact intervals (463 checked to 59,000).
The interval engine (cut / events / IL / inside) is 463's rule463.py, copied unchanged.
usage: python3 -I -B decomp492.py ONES RTOP F463_JSON OUT"""
import sys, json, bisect
from fractions import Fraction as F
H = F(3, 2)
def cut(I, x, side):
    lo, lc, hi, hc = I
    if side in ('lt', 'le'):
        if x < hi: hi, hc = x, side == 'le'
        elif x == hi: hc = hc and side == 'le'
    else:
        if x > lo: lo, lc = x, side == 'ge'
        elif x == lo: lc = lc and side == 'ge'
    if lo < hi or (lo == hi and lc and hc): return (lo, lc, hi, hc)
    return None
def events(I0):
    ev = []; stack = [(I0, H, F(0), H, 1)]
    while stack:
        I, a, b, mu, i = stack.pop()
        x = (2 - b) / a
        A = cut(I, x, 'lt')
        if A: stack.append((A, H * a, H * b, min(H * mu, H), i + 1))
        if mu <= 1: ev.append((I, i + 1)); continue
        x1 = (1 - b) / a
        C = cut(I, x1, 'le')
        if C: ev.append((C, i + 1))
        Rm = cut(I, x1, 'gt')
        if Rm:
            A1 = cut(Rm, (3 - b) / a, 'lt')
            if A1: stack.append((A1, H * a, H * (b - 1), min(H * (mu - 1), H), i + 1))
    return ev
def IL(L):
    lo = 1 + F(2, 3) ** (L + 1); hi = min(1 + F(2, 3) ** L, H)
    return (lo, True, hi, hi == H)
AMBIG = [0]
def inside_box(I, rlo, rhi):
    """r is known to lie in [rlo, rhi). Return True/False if decided, else count an ambiguity and return None."""
    lo, lc, hi, hc = I
    if rlo == rhi:                                     # exact point (only q = 0, r = 3/2)
        return (lo < rlo or (lc and lo == rlo)) and (rlo < hi or (hc and rlo == hi))
    if rlo > lo and rhi <= hi and (rhi < hi or hc): return True     # strictly inside
    if rhi <= lo or rlo >= hi: return False
    if rhi <= hi and rlo >= lo and lo < rlo: return True
    AMBIG[0] += 1; return None
def covered(EV, L, o, rlo, rhi):
    for I, oo in EV[L]:
        if oo == o:
            v = inside_box(I, rlo, rhi)
            if v: return True
    return False
def share(EV, L, o):
    ivs = sorted([(I[0], I[2]) for I, oo in EV[L] if oo == o]); tot = F(0); cur = None
    for a, b in ivs:
        if cur and a <= cur[1]: cur = (cur[0], max(cur[1], b))
        else:
            if cur: tot += cur[1] - cur[0]
            cur = (a, b)
    if cur: tot += cur[1] - cur[0]
    lo, _, hi, _ = IL(L); return tot / (hi - lo)
def main(ones_path, rtop_path, jpath, out):
    ones = [int(x) for x in open(ones_path)]; ones = [q for q in ones if q < 200000]
    rt = {}
    for line in open(rtop_path):
        q, v = line.split(); rt[int(q)] = int(v)
    Fl = json.load(open(jpath))['forb']; Fs = set(Fl)
    L = []
    def say(s): L.append(s); print(s, flush=True)
    oneset = set(ones)
    say(f'forbidden gaps from 463: {len(Fl)} values, max {max(Fl)}; every one is p + 1 with p a 1 of g: {all((d - 1) in oneset for d in Fl)}')
    runs = [ones[k] - ones[k - 1] - 1 for k in range(1, len(ones))]
    LMAX = max(runs); say(f'1s of g below 200000: {len(ones)}; longest zero run {LMAX}')
    EV = {l: events(IL(l)) for l in range(1, LMAX + 1)}
    sh = {l: share(EV, l, l + 2) for l in range(1, LMAX + 1)}
    say('covered share of I_L (offset L + 2): ' + ', '.join(f'{l}:{float(s):.4f}' for l, s in sh.items()))
    # 1. full re-derivation of F from the rule
    idx = {q: k for k, q in enumerate(ones)}
    pred = set(); bad = []
    two = 2 ** 256
    for k in range(1, len(ones)):
        p = ones[k]
        if p + 1 > 199600: break
        q1 = ones[k - 1]; L1 = p - q1 - 1
        r1 = (F(rt[q1], two), F(rt[q1] + 1, two)) if q1 else (H, H)
        cov = covered(EV, L1, L1 + 2, *r1)
        if not cov and L1 == 1 and k >= 2:
            q2 = ones[k - 2]; L2 = q1 - q2 - 1
            cov = covered(EV, L2, L2 + 4, F(rt[q2], two), F(rt[q2] + 1, two))
        if not cov: pred.add(p + 1)
    target = {d for d in Fl if d >= 2}
    say(f'rule re-derivation for all p + 1 in [2, 199600]: predicted {len(pred)}, 463 list {len(target)}, '
        f'missing {sorted(target - pred)}, extra {sorted(pred - target)}, undecided interval tests {AMBIG[0]}')
    # 2. mechanism of each forbidden gap
    prev = {ones[k]: ones[k - 1] for k in range(1, len(ones))}
    mech = {}
    for d in Fl:
        p = d - 1
        if p == 0: mech[d] = ('base', None); continue
        L1 = p - prev[p] - 1
        mech[d] = ('seeded', L1) if (L1 + 1) in Fs else ('partial', L1)
    def tally(lo, hi):
        c = {'seeded': 0, 'partial': 0, 'base': 0}
        for d, (m, _) in mech.items():
            if lo <= d < hi: c[m] += 1
        return c
    say('mechanism by range [lo, hi): seeded / partial / base, seeded share')
    for lo, hi in [(1, 10), (10, 100), (100, 1000), (1000, 10000), (10000, 100000), (100000, 199601), (1, 199601)]:
        c = tally(lo, hi); n = sum(c.values())
        say(f'  [{lo}, {hi}): {c["seeded"]} / {c["partial"]} / {c["base"]}  seeded share {c["seeded"] / n if n else 0:.4f}  (n = {n})')
    say('by run class L1: runs of exactly L1 zeros ending at a 1 p (p + 1 <= 199600), forbidden count, covered share of I_L1')
    from collections import Counter
    runs_end = Counter(); forb_by = Counter()
    for k in range(1, len(ones)):
        p = ones[k]
        if p + 1 > 199600: break
        l = p - ones[k - 1] - 1; runs_end[l] += 1
        if (p + 1) in Fs: forb_by[l] += 1
    for l in sorted(runs_end):
        tag = 'SEEDED (L+1 forbidden)' if (l + 1) in Fs else ('partial' if 0 < sh[l] < 1 else ('fully covered' if sh[l] == 1 else 'zero cover'))
        say(f'  L1={l:2d}: runs {runs_end[l]:6d}  forbidden {forb_by[l]:5d}  rate {forb_by[l] / runs_end[l]:.4f}  uncovered share {float(1 - sh[l]):.4f}  {tag}')
    seeded_all = all(forb_by[l] == runs_end[l] for l in runs_end if (l + 1) in Fs)
    covered_none = all(forb_by[l] == 0 for l in runs_end if sh[l] == 1)
    say(f'every seeded-class run is forbidden: {seeded_all}; no fully-covered-class run is forbidden: {covered_none}')
    json.dump({'mech': {str(d): m for d, m in mech.items()}, 'runs_end': dict(runs_end), 'forb_by': dict(forb_by)}, open(out.replace('.txt', '.json'), 'w'))
    open(out, 'w').write('\n'.join(L) + '\n')
if __name__ == '__main__':
    main(*sys.argv[1:5])
