# Build 600 Rung 3a: the 8th character moment of G(x) = prod_(s=2..k) (1 + e(x/3^s)) over x mod 3^k, exactly.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B milestone600/scripts/octic600.py -> raw/M.txt, raw/M.json
# Method A (carry machine): |1 + e(y)|^8 = (2 + e(y) + e(-y))^4 = sum_(|eps| <= 4) C(8, 4 + eps) e(eps y), weights 1, 8, 28, 56, 70, 56, 28, 8, 1.
#   A class x = c mod 3 (c = 1, 2) keeps the strings with m = sum_s eps_s 3^(k-s) in {0, +-3^(k-1)} (|m| <= 4 (3^(k-1) - 1)/2 < 2 3^(k-1)).
#   Reading digits from the bottom with carries c in {-1, 0, 1} (eps + c_in = 3 c_out; |eps + c| <= 5 < 6, so no carry reaches +-2):
#     from 0:  eps = 0 -> 0 (70),  eps = +-3 -> +-1 (8 each);   from +1: eps = -1 -> 0 (56), eps = 2 -> +1 (28), eps = -4 -> -1 (1).
#   a = weight ending at carry 0, b = ending at +1 (= ending at -1 by the symmetry eps -> -eps):  (a, b) -> (70 a + 112 b, 8 a + 29 b).
#   Full sum S = 3^k a_k, class sum C = 3^(k-1) (a_k - b_k) (e(1/3) + e(-1/3) = -1), zero class Z = 3^(k-1) (a_k + 2 b_k).
# Method B (independent, exact Python integers): P(z) = prod_s (z^-d + 2 + z^d)^4 folded mod z^(3^k) - 1, d = 3^(k-s); a = P[0], b = P[3^(k-1)].
import os, sys, json, math
sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
T_ = []
def rec(s): T_.append(s); print(s, flush=True)
W = {e: math.comb(8, 4 + e) for e in range(-4, 5)}
def machine(kmax):
    st = {-1: 0, 0: 1, 1: 0}; out = {1: (1, 0)}
    for k in range(2, kmax + 1):
        nx = {-1: 0, 0: 0, 1: 0}
        for c, v in st.items():
            for co in (-1, 0, 1):
                e = 3 * co - c
                if -4 <= e <= 4: nx[co] += v * W[e]
        st = nx; assert st[1] == st[-1]; out[k] = (st[0], st[1])
    return out
def poly(k):
    n = 3 ** k; P = [0] * n; P[0] = 1
    for s in range(2, k + 1):
        d = 3 ** (k - s); Q = [0] * n
        for e in range(-4, 5):
            w = W[e]; sh = (e * d) % n
            for i, v in enumerate(P):
                if v: Q[(i + sh) % n] += w * v
        P = Q
    return P
KM = 14
ab = machine(KM)
rec('M1 the 8th character moment, exact (carry machine, PROVED in build600.md; independent folded polynomial for k <= 10):')
rec('   k | a_k | b_k | full S = 3^k a_k | class C = 3^(k-1)(a_k - b_k) | zero class Z = 3^(k-1)(a_k + 2 b_k) | polynomial agrees')
J = {}
for k in range(1, KM + 1):
    a, b = ab[k]; S = 3 ** k * a; C = 3 ** (k - 1) * (a - b); Z = 3 ** (k - 1) * (a + 2 * b); okB = None
    if k <= 10:
        P = poly(k); n = 3 ** k; h = 3 ** (k - 1)
        okB = P[0] == a and (k == 1 or (P[h % n] == b and P[(-h) % n] == b)) and sum(P) == 256 ** (k - 1) and sum(P[i] for i in range(0, n, h)) == a + 2 * b
    J[k] = dict(a=a, b=b, S=S, C=C, Z=Z, poly=okB)
    rec(f'   {k} | {a} | {b} | {S} | {C} | {Z} | {okB}')
# M2: recurrences
M = [[70, 112], [8, 29]]; tr = 99; det = 70 * 29 - 112 * 8
rec(f'M2 step matrix [[70, 112], [8, 29]]: trace {tr}, determinant {det}; M^2 = {tr} M - {det} I exactly: '
    f'{[[sum(M[i][t] * M[t][j] for t in range(2)) for j in range(2)] for i in range(2)] == [[tr * M[i][j] - (det if i == j else 0) for j in range(2)] for i in range(2)]}')
okA = all(ab[k + 1][0] == tr * ab[k][0] - det * ab[k - 1][0] and ab[k + 1][1] == tr * ab[k][1] - det * ab[k - 1][1] for k in range(2, KM))
Cs = [J[k]['C'] for k in range(1, KM + 1)]
okC = all(Cs[i + 2] == 3 * tr * Cs[i + 1] - 9 * det * Cs[i] for i in range(KM - 2))
minimal = Cs[1] * Cs[1] != Cs[0] * Cs[2]
rec(f'   a_(k+1) = 99 a_k - 1134 a_(k-1) and the same for b (k = 2..{KM - 1}): {okA}')
rec(f'   class sums: C_(k+1) = 297 C_k - 10206 C_(k-1) for k = 2..{KM - 1}: {okC};  minimal order 2 (C_2^2 != C_1 C_3, so no order-1 recurrence): {minimal}')
rec('   characteristic roots (99 +- sqrt(9801 - 4536))/2 = (99 +- 9 sqrt 65)/2 = 9 (11 +- sqrt 65)/2; for the class sums 3x those: 27 (11 +- sqrt 65)/2')
# M3: closed form in Q(sqrt 65), exact: numbers p + q sqrt65 as pairs of Fractions
from fractions import Fraction as Fr
def mul(u, v): return (u[0] * v[0] + 65 * u[1] * v[1], u[0] * v[1] + u[1] * v[0])
def pw(u, n):
    r = (Fr(1), Fr(0))
    for _ in range(n): r = mul(r, u)
    return r
rp = (Fr(99, 2), Fr(9, 2)); rm = (Fr(99, 2), Fr(-9, 2))
# a_k = alpha rp^(k-1) + beta rm^(k-1), alpha = (41 + 9 sqrt65)/(18 sqrt65) = (9/18)/1 + 41/(18 sqrt65) = 1/2 + (41/1170) sqrt65
al = (Fr(1, 2), Fr(41, 1170)); be = (Fr(1, 2), Fr(-41, 1170))
okF = True
for k in range(1, KM + 1):
    x1 = mul(al, pw(rp, k - 1)); x2 = mul(be, pw(rm, k - 1)); v = (x1[0] + x2[0], x1[1] + x2[1])
    okF &= v == (Fr(ab[k][0]), Fr(0))
rec(f'M3 closed form a_k = [(1/2 + (41/1170) sqrt65) r+^(k-1) + (1/2 - (41/1170) sqrt65) r-^(k-1)], r+- = (99 +- 9 sqrt65)/2, exact in Q(sqrt 65), k = 1..{KM}: {okF}')
r = (99 + 9 * math.sqrt(65)) / 2
rec(f'   growth per trit (99 + 9 sqrt65)/2 = {r:.10f}; per-trit RMS of |G| from the 8th moment: r^(1/8) = {r ** 0.125:.10f}')
rec('   the ladder (per-trit growth of a_k, i.e. of the class sum divided by 3^(k-1)): 2nd moment 2, 4th 6 (530), 6th 13 + sqrt79 = 21.888 (590), 8th (99 + 9 sqrt65)/2 = 85.780;')
rec(f'   RMS of |G| per trit: 2^(1/2) = {2 ** 0.5:.5f}, 6^(1/4) = {6 ** 0.25:.5f}, 21.888^(1/6) = {(13 + math.sqrt(79)) ** (1 / 6):.5f}, 85.780^(1/8) = {r ** 0.125:.5f} (increasing: the spikes)')
# M4: regression against 590's archived p = 4 rows (k = 1..11)
A590 = json.load(open(os.path.join(HERE, '..', '..', 'rung3amoment590', 'raw', 'E1_moments.json')))
reg = all(A590['4'][str(k)]['a'] == ab[k][0] and A590['4'][str(k)]['b'] == ab[k][1] and A590['4'][str(k)]['C'] == J[k]['C'] for k in range(1, 12))
rec(f'M4 regression: 590\'s archived 8th-moment rows k = 1..11 (a, b, C) equal this machine: {reg}')
json.dump(dict(rows={k: {kk: (str(vv) if isinstance(vv, int) else vv) for kk, vv in v.items()} for k, v in J.items()}, okA=okA, okC=okC, minimal=minimal, okF=okF, reg=reg,
               trace=tr, det=det), open(os.path.join(RAW, 'M.json'), 'w'), indent=1)
open(os.path.join(RAW, 'M.txt'), 'w').write('\n'.join(T_) + '\n')
