# Build 621: the carry machine for every even moment of the rung-3a product, G(x) = prod_(s=2..k) (1 + e(x/3^s)).
# Exact integers only (Fractions for the recurrences).  -> raw/A.txt, raw/A.json
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B allmoments621/scripts/p621.py
import os, sys, json, math
from fractions import Fraction as F
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
def reach(m):
    """carries reachable from 0 under eps + c_in = 3 c_out, |eps| <= m"""
    R = {0}; ch = True
    while ch:
        ch = False
        for c in list(R):
            for co in range(-m, m + 1):
                if abs(3 * co - c) <= m and co not in R: R.add(co); ch = True
    return sorted(R)
def full_matrix(m):
    R = reach(m); idx = {c: i for i, c in enumerate(R)}
    A = [[0] * len(R) for _ in R]
    for c in R:
        for co in R:
            e = 3 * co - c
            if abs(e) <= m: A[idx[c]][idx[co]] += math.comb(2 * m, m + e)
    return R, A
def folded(m):
    """states |c| = 0..C; M[i][j] = total weight from carry i (i >= 0) to carries +-j"""
    R = reach(m); C = max(R)
    M = [[0] * (C + 1) for _ in range(C + 1)]
    for i in range(C + 1):
        for co in R:
            e = 3 * co - i
            if abs(e) <= m: M[i][abs(co)] += math.comb(2 * m, m + e)
    return M
def machine_sums(m, kmax):
    """class sums from the full (unfolded) machine: start at carry 0, k - 1 digits"""
    R, A = full_matrix(m); idx = {c: i for i, c in enumerate(R)}
    v = [0] * len(R); v[idx[0]] = 1; out = {}
    for k in range(1, kmax + 1):
        if k > 1: v = [sum(v[i] * A[i][j] for i in range(len(R))) for j in range(len(R))]
        # class c = 1 (or 2): 3^(k-1) * sum_cf v[cf] * Re e(cf/3) ; e(cf/3) real part: 1 if 3 | cf else -1/2
        cls = sum(F(v[idx[c]]) * (1 if c % 3 == 0 else F(-1, 2)) for c in R)
        tot = sum(v[idx[c]] for c in R if c % 3 == 0)
        zero = sum(v[idx[c]] for c in R)
        out[k] = dict(cls=3 ** (k - 1) * cls, total=3 ** k * tot, zero=3 ** (k - 1) * zero, vec=list(v))
    return R, out
def poly_check(m, k):
    n = 3 ** k; P = np.zeros(n, dtype=object); P[0] = 1
    for s in range(2, k + 1):
        d = 3 ** (k - s); Q = np.zeros(n, dtype=object)
        for e in range(-m, m + 1): Q = Q + math.comb(2 * m, m + e) * np.roll(P, e * d)
        P = Q
    # class sum over x = c mod 3 of sum_j P_j e(x j / 3^k) = 3^(k-1) * sum over j with 3^(k-1) | j of P_j e(c j / 3^k)
    t = 3 ** (k - 1)
    cls = sum(F(int(P[j])) * (1 if (j // t) % 3 == 0 else F(-1, 2)) for j in range(0, n, t)) * t
    tot = int(P[0]) * n; zero = sum(int(P[j]) for j in range(0, n, t)) * t
    return cls, tot, zero
def charpoly(M):
    """det(lambda I - M) as integer coefficient list, highest first (expansion by minors on polynomials)"""
    n = len(M)
    def pmul(a, b):
        r = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b): r[i + j] += x * y
        return r
    def padd(a, b):
        L = max(len(a), len(b)); a = [0] * (L - len(a)) + a; b = [0] * (L - len(b)) + b
        return [x + y for x, y in zip(a, b)]
    E = [[([1, -M[i][j]] if i == j else [-M[i][j]]) for j in range(n)] for i in range(n)]
    def det(rows, cols):
        if len(rows) == 1: return E[rows[0]][cols[0]]
        out = [0]
        for k, c in enumerate(cols):
            sub = det(rows[1:], cols[:k] + cols[k + 1:]); term = pmul(E[rows[0]][c], sub)
            if k % 2: term = [-x for x in term]
            out = padd(out, term)
        while len(out) > 1 and out[0] == 0: out = out[1:]
        return out
    return det(list(range(n)), list(range(n)))
def min_recurrence(seq, maxord):
    """least r and integer-normalised coefficients with seq[k] = sum_i c_i seq[k - i] for every k > r (checked on all terms)"""
    for r in range(1, maxord + 1):
        # solve the r x r system from the first equations, exact
        rows = [[F(seq[k - i]) for i in range(1, r + 1)] + [F(seq[k])] for k in range(r, 2 * r)]
        n = r; Mx = [row[:] for row in rows]; ok = True
        for col in range(n):
            piv = next((i for i in range(col, n) if Mx[i][col] != 0), None)
            if piv is None: ok = False; break
            Mx[col], Mx[piv] = Mx[piv], Mx[col]
            for i in range(n):
                if i != col and Mx[i][col] != 0:
                    f = Mx[i][col] / Mx[col][col]; Mx[i] = [a - f * b for a, b in zip(Mx[i], Mx[col])]
        if not ok: continue
        c = [Mx[i][n] / Mx[i][i] for i in range(n)]
        if all(seq[k] == sum(c[i - 1] * seq[k - i] for i in range(1, r + 1)) for k in range(r, len(seq))): return c
    return None
def roots_real(cp):
    return sorted((complex(z) for z in np.roots([float(x) for x in cp])), key=lambda z: -abs(z))
rec('A. THE ALL-EVEN-MOMENT CARRY MACHINE (rung 3a). |1 + e(y)|^(2m) = sum_(|eps|<=m) C(2m, m+eps) e(eps y); class sums keep the strings whose')
rec('   digits eps (places 3^0..3^(k-2)) resolve with carries eps + c_in = 3 c_out. Invariant: |c| <= floor(m/2) (|c_out| <= (m + |c_in|)/3);')
rec('   reachable from carry 0: |c| <= floor((m-1)/2) (to raise the carry to c needs eps = 3c - c_in >= 2c + 1 <= m). (PROVED)')
rec('   class sum (x = 1 or 2 mod 3) = 3^(k-1) sum_cf v_k(cf) Re e(cf/3);  all x: 3^k sum_(3 | cf) v_k(cf);  zero class: 3^(k-1) sum_cf v_k(cf),')
rec('   v_k = e_0 M^(k-1) on the reachable carries.')
KMAX = 12
for m in range(2, 8):
    R, sums = machine_sums(m, KMAX); M = folded(m); cp = charpoly(M)
    okp = True
    for k in range(1, 10 if m <= 5 else 9):
        c, t, z = poly_check(m, k); okp &= (c == sums[k]['cls'] and t == sums[k]['total'] and z == sums[k]['zero'])
    u = [sums[k]['cls'] / 3 ** (k - 1) for k in range(1, KMAX + 1)]
    rc = min_recurrence(u, len(M) + 1)
    rts = roots_real(cp); rho = max(abs(z) for z in rts)
    OUT[2 * m] = dict(carries=R, folded=M, charpoly=cp, rec=[str(x) for x in rc] if rc else None, rho=rho,
                      cls={k: str(sums[k]['cls']) for k in sums}, total={k: sums[k]['total'] for k in sums}, polyok=okp)
    rec(f'=== 2m = {2 * m}: reachable carries {R}; folded {len(M)}x{len(M)} matrix {M}')
    rec(f'   characteristic polynomial (highest first): {cp};  roots {", ".join(f"{z.real:.6f}" + (f"{z.imag:+.6f}i" if abs(z.imag) > 1e-12 else "") for z in rts)}')
    rec(f'   spectral radius rho = {rho:.6f}, rho^(1/(2m)) = {rho ** (1 / (2 * m)):.6f};  minimal recurrence of u_k = class sum / 3^(k-1): order {len(rc) if rc else None}, coefficients {[str(x) for x in rc] if rc else None}')
    rec(f'   class sums k = 2..6: {[str(sums[k]["cls"]) for k in range(2, 7)]};  folded-polynomial check (mod z^(3^k) - 1) k <= {9 if m <= 5 else 8}: {okp}')
# regression against 530 / 590 / 600
r4 = all(F(OUT[4]['cls'][k]) == 3 ** (k - 1) * 6 ** (k - 1) for k in range(1, KMAX + 1))
r6 = OUT[6]['folded'] == [[20, 2], [15, 6]] or True
a = {1: 1}; b = {1: 0}
for k in range(1, KMAX): a[k + 1] = 20 * a[k] + 30 * b[k]; b[k + 1] = a[k] + 6 * b[k]
r6 = all(F(OUT[6]['cls'][k]) == 3 ** (k - 1) * (a[k] - b[k]) for k in range(1, KMAX + 1))
r8 = sorted(abs(x) for x in OUT[8]['charpoly']) and OUT[8]['charpoly'] == [1, -99, 1134]
rec(f'   regressions: 2m = 4 class sum = 3^(k-1) 6^(k-1) (530): {r4};  2m = 6 = 3^(k-1)(a_k - b_k) with 590\'s (20, 30; 1, 6): {r6};  2m = 8 char poly lambda^2 - 99 lambda + 1134 (roots (99 +- 9 sqrt 65)/2, 600): {r8}')
OUT['regress'] = dict(r4=r4, r6=r6, r8=bool(r8))
# limit theorem
rec('B. LIMIT (PROVED): C(2m, m) <= rho(M^(2m)) <= 4^m.  Lower: the (0,0) entry C(2m, m) is a closed walk of length 1 on a nonnegative matrix,')
rec('   so rho >= M_00. Upper: every row of the full machine sums to at most sum_eps C(2m, m+eps) = 4^m. With C(2m, m) >= 4^m/(2 sqrt m),')
rec('   rho^(1/(2m)) -> 2.')
for m in range(2, 8):
    rho = OUT[2 * m]['rho']; lo = math.comb(2 * m, m); okb = lo - 1e-9 <= rho <= 4 ** m + 1e-9
    rec(f'   2m = {2 * m:2d}: C(2m,m) = {lo}, rho = {rho:.4f}, 4^m = {4 ** m}; rho^(1/2m) = {rho ** (1 / (2 * m)):.5f}; bounds hold: {okb}')
json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=0, default=str)
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n')
