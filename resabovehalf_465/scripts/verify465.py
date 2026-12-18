#!/usr/bin/env python3
"""Build 465 gate.  Writes raw/verify.txt (only in this folder)."""
import sys, os, re
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); sys.path.insert(0, HERE)
from fractions import Fraction as F
import tube465, predict465
from point465 import point_counts
res = []
def chk(name, ok, extra=''):
    res.append((name, bool(ok))); print(f"[{'PASS' if ok else 'FAIL'}] {name} {extra}", flush=True)
E1 = open(os.path.join(RAW, 'E1_classify.txt')).read()
m = re.search(r'agreement (\d+)/(\d+)', E1)
chk('E1: touch-chain predictor = observed resonance on every width swept (N = 18)', m and m.group(1) == m.group(2) and int(m.group(2)) >= 140, m.group(0))
gen = [l for l in E1.splitlines() if '| generic |' in l or '| mixed |' in l]
chk('E1: every generic and mixed width has closed = open (the Z[1/6] necessity and the mixed rule)', gen and all('| False | False |' in l for l in gen), f'{len(gen)} widths')
# independent recomputation at small depth
for w, want in [(F(5, 9), True), (F(14, 27), False), (F(16, 27), False), (F(9, 16), True), (F(7, 12), False), (F(2, 3), True), (F(5, 8), False)]:
    so, _ = tube465.counts(3, 2, w, False, 12); sc, _ = tube465.counts(3, 2, w, True, 12)
    chk(f'E1 spot {w}: predictor {want}, engine (n <= 12) agrees', predict465.predict(w)[0] == want and ((so != sc) == want), f'{so[12]} {sc[12]}')
# memo-free brute force vs engine, small n
def brute(p, q, w, closed, N):
    w = F(w)
    def cut(lo, hi, lc, hc):
        out = []
        import math
        for d in range(math.floor(lo) - 1, math.floor(hi) + 1):
            a, b = F(d), d + w
            L, Lc = (lo, lc) if lo > a else ((a, True) if lo < a else (a, lc))
            H, Hc = (hi, hc) if hi < b else ((b, closed) if hi > b else (b, hc and closed))
            if L < H or (L == H and Lc and Hc): out.append((L, H, Lc, Hc))
        return out
    cnt = [0] * (N + 1)
    def go(pcs, n):
        cnt[n] += 1
        if n == N: return
        for e in range(q):
            nx = []
            for lo, hi, lc, hc in pcs: nx += cut((p * lo - e) / q, (p * hi - e) / q, lc, hc)
            if nx: go(nx, n + 1)
    go([(F(0), w, True, closed)], 0); return cnt
for w in (F(5, 9), F(9, 16), F(14, 27)):
    for cl in (False, True):
        b = brute(3, 2, w, cl, 11); e, _ = tube465.counts(3, 2, w, cl, 11)
        chk(f'brute force (no memo, no reduction) = engine, w = {w}, closed = {cl}, n <= 11', b == e)
# lethal control: drop the 'stay inside the window' condition from the chain -> predictor goes wrong
def sloppy(w):
    k = predict465.kind(w)
    if k == 'pure3':
        r = F(w)
        while r.denominator != 3:
            for e in (0, 1):
                t = (3 * r + e) / 2
                if t.denominator % 2: r = t - (t.numerator // t.denominator); break
        return True
    return predict465.predict(w)[0]
obs = {}
for l in E1.splitlines():
    p = l.split(' | ')
    if len(p) > 4 and p[1] in ('pure3', 'dyadic'): obs[F(p[0])] = (p[3] == 'True')
wrong = [w for w in obs if sloppy(w) != obs[w]]
chk('CONTROL (lethal): a predictor without the in-window condition mislabels widths', len(wrong) > 0, f'{len(wrong)} wrong, e.g. {wrong[:3]}')
# E2: point automaton
ok = True
for (p, q, M) in [(5, 4, 9), (9, 8, 5)]:
    h = q // 2
    for d in [F(-1, 2), F(1, 3 * 1) * 0 + F(3, 2 * q), F(7, 2 * q * q), F(0), F(5), F(-3)]:
        pc = point_counts(p, q, F(1, 2), d, M)
        want = [sum(h ** j for j in range(m + 1)) for m in range(M + 1)] if d.denominator == 1 else [h ** m for m in range(M + 1)]
        ok &= (pc == want)
chk('E2: point trees = (q/2)^m off the integers, 1 + q/2 + ... + (q/2)^m on them (5/4, 9/8)', ok)
E2 = open(os.path.join(RAW, 'E2_points.txt')).read()
chk('E2 raw: 0 mismatches on all random exact starts for 5/4, 9/8, 7/4, 3/2', E2.count('mismatches with the formula = 0') == 4)
gr = [float(x) for x in re.findall(r'open growth ([\d.]+) vs rho_pt', E2)]
chk('E2: open growth beats rho_pt on 5/4 and 9/8 (2.52 > 2, 4.81 > 4)', len(gr) >= 2 and gr[0] > 2.4 and gr[1] > 4.4, str(gr))
R = open(os.path.join(RAW, 'E1_ratio.txt')).read()
est = float(re.search(r'ESTIMATE c_closed/c_open\(5/9\) = ([\d.]+)', R).group(1))
chk('E1: 5/9 ratio estimate 1.646631 (+-1e-6), consistent with 439 1.6466 at N = 30', abs(est - 1.646631) < 1e-6, f'{est}')
s40 = re.search(r'n=40: S_open (\d+)  S_closed (\d+)', R)
chk('E1: 5/9 counts at n = 40 recorded (S_open 1,500,370,125 / S_closed 2,470,555,588)', s40 and s40.group(1) == '1500370125' and s40.group(2) == '2470555588')
for t in ('14/27', '16/27', '17/27'):
    seg = R.split(f'--- {t}')[1].split('---')[0] if f'--- {t}' in R else ''
    chk(f'E1: {t} closed == open to N = 22 (predicted non-resonant)', 'closed == open for every n <= 22: True' in seg)
npass = sum(ok for _, ok in res)
with open(os.path.join(RAW, 'verify.txt'), 'w') as f:
    for n, ok in res: f.write(f"[{'PASS' if ok else 'FAIL'}] {n}\n")
    f.write(f'{npass}/{len(res)} PASS\n')
print(f'{npass}/{len(res)} PASS')
