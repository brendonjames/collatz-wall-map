"""Build 623: every masked signed-reach polynomial at r = 8, proved for all even n (584's proof pattern, one degree up).
R(n) = number of residues mod 2^n + 1 that are sums of exactly r = 8 powers of 2 (exponents mod 2n) whose odd-exponent count is in MASK.
Rows: o = 0..8, 'any', 'mod3' (o with 1 + (r - o) - o = 0 mod 3 -> the trivial 1 + term convention of 584: 1 + (8 - o) - o = 9 - 2o = 0 mod 3, o in {0, 3, 6}).
The subset machine does not depend on MASK (only acceptance does), so it is built ONCE and every row reuses it.
Proof: A(m) = s M^m acc obeys a recurrence of order K (minimal machine size); the -1 indicator is constant from m0 on (checked: tail + cycle);
R(n) - 1 - Q(n) with Q of degree 8 then obeys a recurrence of order K + 9, so K + 9 consecutive zeros from m0 force it for every m >= m0.
Imports minimise() and values() from nafpoly487/scripts/reachauto487.py (read-only; no bytecode written).
usage: reach8_623.py OUT.txt OUT.json [rows]"""
import sys, os, json, time, math, itertools
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'nafpoly487', 'scripts'))
import reachauto487 as RA
r = 8
def build_all(r):
    CB = r + 1
    def step(state, bit, par):
        k, c, t, o = state; res = []
        for p in range(r - t + 1):
            for q in range(r - t - p + 1):
                x = p - q - bit + c
                if x % 2: continue
                c2 = x // 2
                if abs(c2) > CB: continue
                res.append((k, c2, t + p + q, o + (p + q) * par))
        return res
    starts = frozenset((k, -k, 0, 0) for k in range(-r, r + 1))
    idx = {starts: 0}; Q = [starts]; trans = []; i = 0
    while i < len(Q):
        S = Q[i]; row = []
        for b0, b1 in itertools.product((0, 1), repeat=2):
            S1 = set()
            for s in S: S1.update(step(s, b0, 0))
            S2 = set()
            for s in S1: S2.update(step(s, b1, 1))
            S2 = frozenset(S2)
            if S2 not in idx: idx[S2] = len(Q); Q.append(S2)
            row.append(idx[S2])
        trans.append(row); i += 1
    # per state: the set of odd counts o at which it accepts (c == k, t == r)
    accset = [frozenset(o for (k, c, t, o) in S if c == k and t == r) for S in Q]
    return trans, accset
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
if __name__ == '__main__':
    OUTT, OUTJ = sys.argv[1], sys.argv[2]
    rows = sys.argv[3].split(',') if len(sys.argv) > 3 else [str(o) for o in range(r + 1)] + ['any', 'mod3']
    res = json.load(open(OUTJ)) if os.path.exists(OUTJ) else {}
    t0 = time.time(); tr, accset = build_all(r); tb = time.time() - t0
    print(f'subset machine r = {r}: {len(tr)} states in {tb:.0f}s', flush=True)
    res['_machine'] = dict(states=len(tr), build_s=round(tb, 1))
    for lab in rows:
        if lab in res and res[lab].get('proved'): continue
        MASK = maskbits(lab); t1 = time.time()
        A = [any((MASK >> o) & 1 for o in s) for s in accset]
        T, AA, s0 = RA.minimise(tr, A); K = len(T)
        seen = {}; one = T[s0][2]; m = 1; seq = []
        while one not in seen:
            seen[one] = m; seq.append(AA[one]); one = T[one][0]; m += 1
        mu = seen[one]; cyc = seq[mu - 1:]
        W = K + r + 1; vals = RA.values(T, AA, s0, W + 60)
        proved = None
        for m0 in range(max(1, mu), 50):
            if len(set(cyc)) != 1: break
            pts = [(Fr(2 * mm), Fr(vals[2 * mm] - 1)) for mm in range(m0, m0 + r + 1)]
            coef = interp(pts)
            if all(P(coef, 2 * mm) == vals[2 * mm] - 1 for mm in range(m0, m0 + W)):
                proved = (2 * m0, coef); break
        if proved:
            n0, coef = proved; den = 1
            for c in coef: den = den * c.denominator // math.gcd(den, c.denominator)
            ints = [int(c * den) for c in coef]
            sharp = vals[n0 - 2] - 1 - P(coef, n0 - 2) if n0 > 2 else None
            line = (f'(8, {lab}) mask {MASK}: minimal K = {K}; -1 indicator constant {cyc[0]} from m = {mu}; window K + 9 = {W} consecutive m from m0 = {n0 // 2} '
                    f'-> PROVED for every even n >= {n0}: R(n) = 1 + ({" + ".join(f"{v}*n^{e}" for e, v in enumerate(ints) if v)}) / {den}; '
                    f'R(16) = {vals[16]}, R(32) = {vals[32]}; at n = {n0 - 2} the polynomial is off by {sharp}  [{time.time() - t1:.0f}s]')
            res[lab] = dict(mask=MASK, K=K, n0=n0, num=ints, den=den, R16=vals[16], R32=vals[32], vals={str(k): v for k, v in vals.items() if k <= 44}, sharp=str(sharp), proved=True)
        else:
            line = f'(8, {lab}) mask {MASK}: minimal K = {K}; NOT proved (indicator cycle {cyc[:6]}, or no degree-8 fit from any start < 100)'
            res[lab] = dict(mask=MASK, K=K, proved=False)
        print(line, flush=True); open(OUTT, 'a').write(line + '\n')
        json.dump(res, open(OUTJ, 'w'), indent=1)
