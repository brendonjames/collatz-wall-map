"""Build 447 P0 + E2 (exact integers / Fractions).
P0a: every periodic letter word w (length p <= 12) has a unique rational fixed point y*_w = -C_w/(9^p - 8^p) in [-9, -5];
     the 2-adic class of y following w^n for n periods is y*_w mod 2^(3pn)  (checked for n = 1, 2, 3): so no positive integer
     follows a periodic (or eventually periodic) word forever.
P0b: exact min y over words of length K with exactly / at most s switches (raw/P0_switch.txt, from freecarry447 switch),
     against the PROVED floor  y + 9 >= (8/9)^(K - l) * 8^l,  l = ceil(K / (s + 1)).
E2:  anatomy of the record minimisers m_K (K <= 44): letter runs, switch count, run lengths vs 2-adic budget at each handoff.
Writes raw/P0.txt, raw/E2.txt, raw/p0e2.json."""
import json, math, itertools
from fractions import Fraction as F
def step(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
E = {'L': 5, 'Lp': 9}
out = {}; L = []
# P0a
nw = 0; bad = 0; lo = F(0); hi = F(-100)
for p in range(1, 13):
    for w in itertools.product((5, 9), repeat=p):
        # composite affine map y -> (9^p y + C)/8^p
        a, c = F(1), F(0)
        for e in w: a, c = a*F(9, 8), (c*9 + e)/8   # y -> (9y+e)/8 applied after current
        ystar = c/(1 - a)     # fixed point: y = a y + c
        nw += 1
        if not (-9 <= ystar <= -5): bad += 1
        lo = min(lo, ystar); hi = max(hi, ystar)
        # 2-adic check: y* is a 2-adic integer (odd denominator); its residue mod 2^(3p n) follows w^n
        num, den = ystar.numerator, ystar.denominator
        assert den % 2 == 1
        for n in (1, 2, 3):
            M = 1 << (3*p*n); r = (num * pow(den, -1, M)) % M
            z = r; ok = True
            for e in list(w)*n:
                want = 3 if e == 5 else 7
                if z % 8 != want: ok = False; break
                z = (9*z + e)//8
            if not ok: bad += 1
L.append(f'P0a: {nw} periodic words (p <= 12): fixed point in [-9,-5] and 2-adic class check for 1..3 periods: {nw*4 - bad}/{nw*4} pass; '
         f'range of fixed points [{float(min(lo, hi)):.4f}, {float(max(lo,hi)):.4f}]')
out['P0a'] = {'words': nw, 'fail': bad}
# P0b
SW = {}
for l in open('raw/P0_switch.txt'):
    t = l.split(); K = int(t[1]); SW[K] = [int(x) if x != '-' else None for x in t[2:]]
L.append('P0b: exact min y over K-letter words with at most s switches, and the proved floor (8/9)^(K-l) 8^l - 9, l = ceil(K/(s+1)):')
viol = 0; rows = []
for K in sorted(SW):
    cum = None; line = []
    for s in range(K):
        v = SW[K][s]; cum = v if cum is None else (min(cum, v) if v is not None else cum)
        l = -(-K // (s + 1)); floor = F(8, 9)**(K - l) * 8**l - 9
        if cum < floor: viol += 1
        rows.append((K, s, cum, float(floor)))
        if s in (0, 1, 2, 3, 5, 8) or s == K - 1: line.append(f's<={s}: {cum} (log2 {math.log2(cum):.2f}; floor log2 {math.log2(max(float(floor), 1)):.2f})')
    if K in (8, 12, 16, 20, 24): L.append(f'  K={K}: ' + '; '.join(line))
L.append(f'  floor violations: {viol} of {len(rows)} (K <= 24, all s)')
# slope of the exact s-switch minimum in K at fixed s
for s in (0, 1, 2, 3, 4, 6):
    pts = [(K, math.log2(r[2])) for r in rows for K in [r[0]] if r[1] == s and K >= 12]
    if len(pts) >= 2:
        sl = (pts[-1][1] - pts[0][1]) / (pts[-1][0] - pts[0][0])
        L.append(f'  at most {s} switches: log2(min y) grows {sl:.3f} bits per step for K = 12..24 (proved floor slope {3/(s+1) - (1 - 1/(s+1))*math.log2(9/8):.3f})')
out['P0b'] = {'viol': viol, 'n': len(rows)}
# E2: records
rec = {}
for f in ('raw/E1_ladder_K1_34.txt', 'raw/E1_ladder_K35plus.txt'):
    for l in open(f):
        t = l.split()
        if t[0] == 'K': rec[int(t[1])] = int(t[3])
L.append('E2: record minimisers m_K and their free orbits (letters L = 3 mod 8, P = 7 mod 8)')
E2 = []
for K in sorted(rec):
    y = rec[K]; word = []; z = y
    while z % 4 == 3: word.append('L' if z % 8 == 3 else 'P'); z = step(z)
    runs = [len(list(g)) for _, g in itertools.groupby(word)]
    E2.append({'K': K, 'm': y, 'free': len(word), 'runs': runs})
    if K % 4 == 0 or K >= 38:
        L.append(f'  K={K}: m_K={y} (log2 {math.log2(y):.2f}, {math.log2(y)/K:.3f} bits/step), free {len(word)}, switches {len(runs)-1}, runs {runs}')
ks = sorted(rec); X = [k for k in ks if k >= 10]; Y = [math.log2(rec[k]) for k in X]
n = len(X); mx = sum(X)/n; my = sum(Y)/n; sl = sum((x-mx)*(y-my) for x, y in zip(X, Y))/sum((x-mx)**2 for x in X)
L.append(f'  fit log2 m_K = {sl:.4f} K {my - sl*mx:+.3f} over K = 10..{max(ks)}  (417: 2.017 K - 1.2 over K <= 34)')
allruns = [r for e in E2 if e['K'] >= 20 for r in e['runs']]
L.append(f'  K >= 20 records: mean run length {sum(allruns)/len(allruns):.3f}, mean switches per step {sum(len(e["runs"])-1 for e in E2 if e["K"]>=20)/sum(e["free"] for e in E2 if e["K"]>=20):.3f}')
# handoff budget: at each switch the new run length l = floor(v2(y + e_new)/3); bits "spent" 3l vs value growth
from collections import Counter
cnt = Counter(allruns); L.append('  run-length histogram (K >= 20 records): ' + ', '.join(f'{k}:{cnt[k]}' for k in sorted(cnt)))
L.append('  per-step accounting: each free step needs 3 fresh 2-adic bits pinned while the value only grows log2(9/8) = 0.170 bits;'
         ' a positive y supplies log2 y bits once, so K <= log2(y)/(3 - 0.17*...) is what a single run would allow; the measured 2.0 bits/step')
L.append('  means handoffs refund about 1 bit per step: the cofactor 9^a u + 1 re-randomises the low bits at each switch.')
out['E2'] = E2; out['fit'] = [sl, my - sl*mx]
json.dump(out, open('raw/p0e2.json', 'w'), indent=1, default=str)
txt = '\n'.join(L); print(txt)
open('raw/P0.txt', 'w').write('\n'.join(l for l in L if l.startswith(('P0', '  K=', '  floor', '  at most'))) + '\n')
open('raw/E2.txt', 'w').write('\n'.join(l for l in L if not l.startswith(('P0',)) ) + '\n')
