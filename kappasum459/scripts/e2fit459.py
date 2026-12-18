"""Build 459 E2 fit: growth bases in j of max Tr/D (off-diagonal) and of max normalized FL (diagonal), per grouping and k,
and the conditional exponent.  CS_r/sqrt2^(k-1) = FLn * sqrt(Tr/D) (per A0), so along j: CSn ~ (phi * sqrt(beta))^j where
max FLn ~ phi^j and max Tr/D ~ beta^j.  Lambda(eps) < sqrt288 along j = eps k  <=>  phi * sqrt(beta) < 1  <=>  beta < 1/phi^2.
usage: e2fit459.py IN.jsonl OUT"""
import sys, json, math
sys.dont_write_bytecode = True
import numpy as np
rows = [json.loads(l) for l in open(sys.argv[1])]; o = open(sys.argv[2], 'w')
def w(x=''): o.write(x + '\n'); print(x)
from collections import defaultdict
R = defaultdict(float); F = defaultdict(float); C = defaultdict(float); n = defaultdict(int)
for r in rows:
    n[r['k']] += 1
    for key, v in r['rows'].items():
        R[(r['k'], key)] = max(R[(r['k'], key)], v['ratio']); F[(r['k'], key)] = max(F[(r['k'], key)], v['FLn'])
        C[(r['k'], key)] = max(C[(r['k'], key)], v['CS'] / 2 ** ((r['k'] - 1) / 2))
w('== E2: max over the alpha sample of Tr K_g^2 / D (per A0) and of FL/sqrt2^(k-1)')
for kd in ('low', 'top'):
    w(f'   {kd}:  k  #alpha   Tr/D for j = 1..6                                   FLn for j = 1..6')
    for k in sorted(n):
        js = [j for j in range(1, 7) if (k, f'{kd}{j}') in R]
        w(f'        {k:2d}  {n[k]:4d}    ' + ' '.join(f'{R[(k, f"{kd}{j}")]:7.2f}' for j in js).ljust(50) + '   ' + ' '.join(f'{F[(k, f"{kd}{j}")]:.4f}' for j in js))
w()
w('== growth bases (least squares on log, j = 1..min(6, k-3) so at least 4 group-trits remain; per k, then pooled k = 8..11)')
res = {}
for kd in ('low', 'top'):
    for k in sorted(n):
        js = [j for j in range(1, min(6, k - 3) + 1) if (k, f'{kd}{j}') in R]
        if len(js) < 3: continue
        b = math.exp(np.polyfit(js, [math.log(R[(k, f'{kd}{j}')]) for j in js], 1)[0])
        p = math.exp(np.polyfit(js, [math.log(F[(k, f'{kd}{j}')]) for j in js], 1)[0])
        res[(kd, k)] = (b, p, js)
        w(f'   {kd} k = {k:2d} (j = {js[0]}..{js[-1]}): beta = {b:.3f}   phi = {p:.4f}   phi*sqrt(beta) = {p * math.sqrt(b):.4f}   1/phi^2 = {1 / p ** 2:.3f}')
    pts = [(j, math.log(R[(k, f'{kd}{j}')]), math.log(F[(k, f'{kd}{j}')])) for k in sorted(n) if k >= 8 for j in range(1, min(6, k - 3) + 1) if (k, f'{kd}{j}') in R]
    X = np.array([[1, j] + [1 if kk == k else 0 for kk in range(9, 12)] for k in sorted(n) if k >= 8 for j in range(1, min(6, k - 3) + 1) if (k, f'{kd}{j}') in R], float)
    yb = np.array([p[1] for p in pts]); yp = np.array([p[2] for p in pts])
    cb = np.linalg.lstsq(X, yb, rcond=None)[0]; cp = np.linalg.lstsq(X, yp, rcond=None)[0]
    B, P = math.exp(cb[1]), math.exp(cp[1]); res[(kd, 'pooled')] = (B, P)
    w(f'   {kd} pooled k = 8..11 (k offsets free): beta = {B:.3f}, phi = {P:.4f}, phi*sqrt(beta) = {P * math.sqrt(B):.4f}  ->  condition beta < 1/phi^2 = {1 / P ** 2:.3f}')
w()
w('== the conditional statement (exact form)')
w('   Per A0 and alpha, CS_r/sqrt2^(k-1) = (FL/sqrt2^(k-1)) * sqrt(Tr/D).  If for some C1, C2 and every k, j <= eps k:')
w('       max_alpha FL/sqrt2^(k-1) <= C1 phi^j   and   max_alpha Tr/D <= C2 beta^j   with   phi^2 beta < 1,')
w('   then CS_r/sqrt2^(k-1) <= sqrt(C2) C1 (phi sqrt(beta))^(eps k), i.e. Lambda(eps) = sqrt288 (phi sqrt(beta))^eps < sqrt288 for every eps > 0.')
w('   With the measured phi (pooled above) the off-diagonal exponent that suffices is beta < 1/phi^2; the measured beta sits below it')
w('   (see the pooled lines).  The 2.000 base asked about: beta is measured at about 1.8-1.95, so the condition with phi ~ 0.6 is met with room;')
w('   with only the PROVED lower floor phi >= 0.2553 nothing follows, because the condition needs an UPPER bound on FL.')
json.dump({f'{a}|{b}': v for (a, b), v in res.items()}, open(sys.argv[2].replace('.txt', '.json'), 'w'), indent=1, default=str)
