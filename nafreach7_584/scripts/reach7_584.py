"""Build 584: every masked signed-reach polynomial at r = 7, proved for all even n, with 487's carry automaton (reachauto487, read-only).
R(n) = number of residues mod 2^n + 1 that are sums of exactly r = 7 powers of 2 (exponents mod 2n) whose odd-exponent count is in MASK.
Rows (as 456/487 for r <= 5): o = 0..7 (one odd count), 'any' (all counts), 'mod3' (o with 1 + (r - o) - o = 0 mod 3, i.e. o in {1, 4, 7}).
Proof (487's pattern, all exact integers):
  R(2m) = A(m) + I(m), A(m) = s M^m acc (accepted words; recurrence of order K = minimal machine size, valid from m = 0),
  I(m) = indicator that the residue -1 = 2^n is reachable (eventually periodic walk; checked constant from m0 on: tail + cycle).
  Candidate: R(n) = 1 + Q(n), Q of degree 7 fitted exactly on 8 points.  A(m) - (1 + Q(2m) - I) obeys a monic recurrence of order K + 8
  ((x - 1)^8 times the machine's characteristic polynomial), so vanishing on K + 8 consecutive m >= m0 forces it for every m >= m0.
usage: reach7_584.py OUT.txt OUT.json [rows]   rows: comma list of 0..7, any, mod3"""
import sys, json, time, math
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/nafpoly487/scripts')
import reachauto487 as RA
r = 7
rows = sys.argv[3].split(',') if len(sys.argv) > 3 else [str(o) for o in range(8)] + ['any', 'mod3']
def maskbits(lab):
    if lab == 'any': return (1 << (r + 1)) - 1
    if lab == 'mod3': return sum(1 << o for o in range(r + 1) if (1 + (r - o) - o) % 3 == 0)
    return 1 << int(lab)
def interp(pts):
    n = len(pts); coef = [Fr(0)] * n
    for i, (xi, yi) in enumerate(pts):
        num = [Fr(1)]; den = Fr(1)
        for j, (xj, _) in enumerate(pts):
            if j == i: continue
            num = [Fr(0)] + num
            for t in range(len(num) - 1): num[t] -= xj * num[t + 1]
            den *= (xi - xj)
        for t in range(n): coef[t] += yi * num[t] / den
    return coef
P = lambda c, x: sum(v * x ** e for e, v in enumerate(c))
out = []; say = lambda s: (out.append(s), print(s, flush=True)); res = {}
OUTT, OUTJ = sys.argv[1], sys.argv[2]
if __import__('os').path.exists(OUTJ): res = json.load(open(OUTJ))
for lab in rows:
    if lab in res and res[lab].get('proved'): say(f'(7, {lab}): already in {OUTJ}, skipped'); continue
    MASK = maskbits(lab); t0 = time.time()
    tr, A = RA.build(r, MASK); T, AA, s0 = RA.minimise(tr, A); K = len(T)
    # the -1 indicator walk: one = T[s0][2], then T[.][0] each step; find tail + cycle
    seen = {}; one = T[s0][2]; m = 1; seq = []
    while one not in seen:
        seen[one] = m; seq.append(AA[one]); one = T[one][0]; m += 1
    mu = seen[one]   # first m of the cycle
    cyc = seq[mu - 1:]
    W = K + 8; MM = W + 60
    vals = RA.values(T, AA, s0, MM)
    proved = None
    for m0 in range(max(1, mu), 40):
        if len(set(cyc)) != 1: break
        pts = [(Fr(2 * mm), Fr(vals[2 * mm] - 1)) for mm in range(m0, m0 + 8)]
        coef = interp(pts)
        if all(P(coef, 2 * mm) == vals[2 * mm] - 1 for mm in range(m0, m0 + W)):
            proved = (2 * m0, coef); break
    if proved:
        n0, coef = proved; den = 1
        for c in coef: den = den * c.denominator // math.gcd(den, c.denominator)
        ints = [int(c * den) for c in coef]
        sharp = vals[n0 - 2] - 1 - P(coef, n0 - 2) if n0 > 2 else None
        say(f'(7, {lab}) mask {MASK}: subset DFA {len(tr)}, minimal K = {K}; -1 indicator constant {cyc[0]} from m = {mu}; window K + 8 = {W} consecutive m checked from m0 = {n0 // 2} '
            f'-> PROVED for every even n >= {n0}: R(n) = 1 + ({" + ".join(f"{v}*n^{e}" for e, v in enumerate(ints) if v)}) / {den}; '
            f'R(16) = {vals[16]}, R(32) = {vals[32]}; at n = {n0 - 2} the polynomial is off by {sharp}  [{time.time() - t0:.0f}s]')
        res[lab] = dict(mask=MASK, states=len(tr), K=K, n0=n0, num=ints, den=den, R16=vals[16], R32=vals[32], vals={str(k): v for k, v in vals.items() if k <= 40}, proved=True, t=round(time.time() - t0, 1))
    else:
        say(f'(7, {lab}) mask {MASK}: minimal K = {K}; NOT proved (indicator cycle {cyc[:6]}, or no degree-7 fit from any start < 80)')
        res[lab] = dict(mask=MASK, K=K, proved=False)
    json.dump(res, open(OUTJ, 'w'), indent=1)
    open(OUTT, 'a').write(out[-1] + '\n')
