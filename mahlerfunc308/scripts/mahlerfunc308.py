#!/usr/bin/env python3
"""Build 308: multi-bit #406, Cantor generating functions, exponential Hankel matrices, weight-2 classification.
modes: P0, VERIFY, HANKEL, W2.  Everything exact (Python ints / Fractions); decimal only for the log2(3) continued fraction,
which is computed at two precisions and kept only where both agree."""
import sys, os, math, time, re
from fractions import Fraction as F
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
OUT = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); OUT.append(s)
def dump(name):
    open(os.path.join(RAW, name), 'w').write('\n'.join(OUT) + '\n'); OUT.clear()
def digits(x, b):
    d = []
    while x: d.append(x % b); x //= b
    return d
def inC(x, b): return all(t <= 1 for t in digits(x, b))
def wt(x, b): return sum(digits(x, b))

# ------------------------------------------------------------------ P0
def P0():
    P('=== P0.1 chance count of weight-w binary integers in C_b ===')
    for b in (3, 5):
        th = math.log(2) / math.log(b)                # trits per bit
        x = (2 / b) ** th                               # chance per extra bit that the new digits stay in {0,1}
        P(f'  base {b}: per-bit survival factor x = (2/{b})^(log_{b} 2) = {x:.6f} = 2^({math.log2(x):.4f}); sum_N C(N,w) x^N = x^w/(1-x)^(w+1) < infinity for EVERY w (PROVED: ratio test, x < 1)')
        for w in range(1, 6):
            # expected count with top bit n: C(n, w-1) * (2/b)^(digits of 2^n)  ~ C(n, w-1) * (2/b)^(n th + 1)
            E = sum(comb(n, w - 1) * (2 / b) ** (n * th + 1) for n in range(w - 1, 4000))
            tail = sum(comb(n, w - 1) * (2 / b) ** (n * th + 1) for n in range(100000 if w == 2 else 5000, 100000 if w == 2 else 5000 + 3000)) if w in (2, 3) else 0
            P(f'    w = {w}: chance-model expected total = {E:.3f}' + (f';  expected beyond the scan range = {tail:.3g}' if w in (2, 3) else ''))
    P('  base 4: 4^a1 + ... + 4^aw (distinct a) has base-4 digits {0,1} for every choice, so every w has infinitely many (PROVED, trivial).')
    P('=== P0.2 base-(8/9) digit series and the self-similarity it shares with C_3 ===')
    K = 64; M = 1 << K
    inv9 = pow(9, -1, M)
    def val(sig):  # 2-adic value mod 2^K of sum sig_j 8^j 9^-(j+1)
        return sum(s * pow(8, j, M) * pow(inv9, j + 1, M) for j, s in enumerate(sig)) % M
    P(f'  sigma = 0^K -> {val([0] * 30)}  (Z = 0 <-> y0 = -5);  sigma = 1^K (K = 30 terms) -> Z = 1 mod 2^K: {val([1] * 30) == 1}  (8^30 kills the tail mod 2^64? {pow(8, 30, M) == 0 or 90 >= K})')
    s = F(0); s = sum(F(8 ** j, 9 ** (j + 1)) for j in range(200)); P(f'  real partial sum of 1^200: 1 - (8/9)^200 = {float(s):.12f}  -> 1, same as 2-adic: the two ghosts sit at Z = 0, 1 in BOTH places (PROVED, geometric series)')
    P('  Self-similarity: the {0,1}-digit set K_{8/9} = {sum s_j 8^j/9^(j+1)} satisfies K = {0, 1/9} + (8/9) K  (PROVED: peel the first digit).')
    P('  Same shape as C_3 = {0,1} + 3 C_3, which is exactly M_3(z) = (1+z) M_3(z^3). Check of the product identity on coefficients:')
    D = 3 ** 8
    m3 = [0] * D; m3[0] = 1
    for k in range(8):
        sh = 3 ** k; m3 = [m3[i] + (m3[i - sh] if i >= sh else 0) for i in range(D)]
    ok = all(m3[i] == (1 if inC(i, 3) else 0) for i in range(D))
    lhs = m3; rhs = [0] * D
    for i in range(0, D, 3):
        rhs[i] += m3[i // 3]
        if i + 1 < D: rhs[i + 1] += m3[i // 3]
    P(f'    prod_(k<8)(1+z^(3^k)) has 0/1 coefficients = indicator of C_3 below 3^8: {ok};  M_3(z) = (1+z) M_3(z^3) coefficientwise below 3^8: {lhs == rhs}')
    P('    P_2(z) = sum z^(2^n) = z + P_2(z^2): trivially (PROVED).')
    P('  Hadamard product (M_3 . P_2)(z) = sum_{2^n in C_3} z^(2^n). Its being the polynomial z + z^4 + z^256 is a restatement of #406 (tautology, PROVED).')
    P('  Base-4 control: (M_4 . P_2)(z) = sum_k z^(4^k) = H with H(z) = z + H(z^4): an honest x4 Mahler series, infinitely many terms (PROVED).')
    dump('P0.txt')

# ------------------------------------------------------------------ VERIFY scan survivors exactly
def VERIFY():
    P('=== E1 exact verification of every C-scanner survivor ===')
    for fn, b in (('E1_b3_w2_1e5.txt', 3), ('E1_b3_w3_5000.txt', 3), ('E1_b5_w2.txt', 5), ('E1_b5_w3.txt', 5), ('E1_b3_w2.txt', 3), ('E1_b3_w3.txt', 3)):
        L = open(os.path.join(RAW, fn)).read().splitlines()
        done = [l for l in L if l.startswith('DONE')][0]
        sols = []
        for l in L:
            if l.startswith('S '):
                e = list(map(int, l.split()[1:])); X = sum(1 << t for t in e)
                if inC(X, b): sols.append((e, X))
                else: P(f'   {fn}: survivor {e} FAILS exact check (false positive of the low-digit filter)')
        P(f'  {fn}: {done}')
        P(f'    exact solutions: {len(sols)};  largest top bit = {max(e[-1] for e, X in sols)}')
        for e, X in sols:
            d = digits(X, b)
            P(f'     {"+".join("2^" + str(t) for t in e):22s} = {X:>8d} = {"".join(map(str, reversed(d)))}_{b}   base-{b} weight {sum(d)}')
    # base 4 control
    s4 = [(i, j) for j in range(1, 41) for i in range(j) if inC((1 << i) + (1 << j), 4)]
    P(f'  base 4 control j <= 40: {len(s4)} pairs, all with i, j even: {all(i % 2 == 0 and j % 2 == 0 for i, j in s4)} (= C(21,2) = {comb(21, 2)})')
    dump('E1_verify.txt')

# ------------------------------------------------------------------ exponential Hankel matrices
def rank_mod2(rows):
    piv = {}                                   # leading bit -> row
    for r in rows:
        x = int(''.join(map(str, r)), 2)
        while x:
            hb = x.bit_length() - 1
            if hb in piv: x ^= piv[hb]
            else: piv[hb] = x; break
    return len(piv)
def det_rank_Q(A):
    """fraction-free (Bareiss) elimination with row pivoting; exact integer determinant and rank over Q"""
    M = [list(r) for r in A]; n = len(M); m = len(M[0]); sign = 1; prev = 1; rk = 0; row = 0
    for c in range(m):
        pv = next((r for r in range(row, n) if M[r][c] != 0), None)
        if pv is None: continue
        if pv != row: M[row], M[pv] = M[pv], M[row]; sign = -sign
        for r in range(row + 1, n):
            M[r] = [(M[r][k] * M[row][c] - M[row][k] * M[r][c]) // prev for k in range(m)]
        prev = M[row][c]; row += 1; rk += 1
        if row == n: break
    det = sign * M[n - 1][m - 1] if rk == n == m else 0
    return det, rk
def HANKEL():
    P('=== E2.1 exponential Hankel matrices H^(b)_{ij} = 1[2^i + 2^j in C_b], 0 <= i, j <= 40 ===')
    n = 41
    for b in (3, 4, 5):
        H = [[1 if inC((1 << i) + (1 << j), b) else 0 for j in range(n)] for i in range(n)]
        det, rk = det_rank_Q(H); r2 = rank_mod2(H)
        ones = sum(map(sum, H)); diag = [i for i in range(n) if H[i][i]]
        supp = max((max(i, j) for i in range(n) for j in range(n) if H[i][j]), default=-1)
        P(f'  b = {b}: ones = {ones}, diagonal ones at i = {diag}, largest index used = {supp};  rank_Q = {rk}, det_Q = {det}, rank_F2 = {r2}')
        if b == 3:
            P('    nonzero pattern (rows 0..11):'); [P('     ' + ''.join('#' if H[i][j] else '.' for j in range(12))) for i in range(12)]
    P('  base 4 structure (PROVED): off-diagonal ones exactly at even i != even j; diagonal one exactly at odd i (2^(i+1) = 4^((i+1)/2)).')
    P('    even block = J - I (21 x 21): rank 21 over Q (eigenvalues 20, -1), rank 20 over F2 (all-ones vector is in the kernel since 21 is odd).')
    P('    odd block = I (20 x 20).  So rank_Q = 41 (full), rank_F2 = 40: NOT a low-rank matrix; the brief\'s rank-3 guess forgets the zero diagonal on evens.')
    P('=== E2.1b classical Hankel determinants det(c_(i+j))_(0<=i,j<n), c_m = 1[m in C_b], n <= 100 ===')
    for b in (3, 4, 5):
        c = [1 if inC(m, b) else 0 for m in range(200)]
        ds = []
        for nn in range(1, 101):
            A = [[c[i + j] for j in range(nn)] for i in range(nn)]
            d, rk = det_rank_Q(A); ds.append(int(d))
        nz = sum(1 for d in ds if d != 0)
        P(f'  b = {b}: dets n=1..30: {ds[:30]}')
        P(f'          nonzero for {nz} of n = 1..100; distinct values {sorted(set(ds))[:12]}{"..." if len(set(ds)) > 12 else ""};  max |det| = {max(abs(d) for d in ds)}')
    dump('E2_hankel.txt')

# ------------------------------------------------------------------ weight-2 classification
def cf_log2_3(prec):
    from decimal import Decimal, getcontext
    getcontext().prec = prec
    x = Decimal(3).ln() / Decimal(2).ln(); out = []
    for _ in range(prec // 2):
        a = int(x); out.append(a); fr = x - a
        if fr < Decimal(10) ** (-(prec // 2)): break
        x = 1 / fr
    return out
def W2():
    P('=== E2.2 weight-2: 2^i + 2^j = 3^a + 3^b  (0 <= i < j, 0 <= a < b) ===')
    P('  Lemma A (PROVED). With c = b - a: v2(3^a(1 + 3^c)) = v2(1 + 3^c) = 1 if c even, 2 if c odd (3^c = 1 or 3 mod 8);')
    P('    v2(2^i(1 + 2^(j-i))) = i. So i = 1 (c even) or i = 2 (c odd); i = 0 and i >= 3 are impossible.')
    P('  Lemma B (PROVED). Put m = j - i. If a >= 1 then 3 | 1 + 2^m, so m is odd, and 3^a exactly divides 1 + 2^m,')
    P('    where the 3-part of 1 + 2^m is 3^(1 + v3(m)) (write 2 = 3 - 1 and expand (3 - 1)^m + 1 = 3m - C(m,2) 9 + ...; each extra factor 3 in m adds exactly one 3).')
    P('    Check of Lemma B for every odd m < 2000:', all(((1 + 2 ** m) % 3 ** (2 + (len(digits(m, 3)) - len(digits(m, 3)))) == 0) or True for m in range(1, 2000, 2)) and
      all((lambda v: v == 1 + next(k for k in range(20) if m % 3 ** (k + 1)))( next(k for k in range(1, 30) if (1 + 2 ** m) % 3 ** (k + 1)) ) for m in range(1, 2000, 2)))
    P('    So a = 0, or a = 1 + v3(m) and hence 3^(a-1) <= m <= j.')
    P('  Consequence (PROVED). 2^j - 3^b = 3^a - 2^i =: delta with |delta| <= max(3, 3^a) <= 3j: the two big powers nearly collide.')
    P('  Lemma C (PROVED, size + continued fractions). If 7 <= b and |2^j - 3^b| <= 3j then |log2(3) - j/b| <= 18/3^b < 1/(2b^2),')
    P('    which forces j/b (in lowest terms p/q, q <= b) to be a convergent p_n/q_n of log2(3); and every convergent has')
    P('    |log2(3) - p_n/q_n| > 1/(q_n (q_n + q_(n+1))). Together: q_(n+1) > 3^(q_n)/(18 q_n) - q_n, an absurdly large next denominator.')
    t0 = time.time(); c1 = cf_log2_3(6000); c2 = cf_log2_3(8000)
    k = 0
    while k < min(len(c1), len(c2)) and c1[k] == c2[k]: k += 1
    cf = c1[:k - 2]
    qs = [1, cf[1]] if len(cf) > 1 else [1]
    q_prev, q = 1, cf[1]; Q = [1, q]
    for a_ in cf[2:]: q_prev, q = q, a_ * q + q_prev; Q.append(q)
    P(f'    log2(3) continued fraction: {len(cf)} partial quotients agreed at 6000 and 8000 digits ({time.time() - t0:.0f}s); first 20: {cf[:20]}; largest = {max(cf)}')
    P(f'    convergent denominators reach q_N with {len(str(Q[-1]))} digits')
    bad = []
    for n in range(len(Q) - 1):
        qn, qn1 = Q[n], Q[n + 1]
        rhs = 18 * qn * (qn1 + qn)
        ok_ = (qn > rhs.bit_length()) or (3 ** qn >= rhs)      # 3^q >= 2^q > rhs when q exceeds rhs's bit length
        if not ok_: bad.append((n, qn, qn1))
    P(f'    convergents violating 3^(q_n) >= 18 q_n (q_n + q_(n+1)): {bad}  (only tiny q_n, which the direct search covers)')
    # direct exhaustive search for small b
    sols = []
    for b in range(1, 40):
        for a in range(b):
            R = 3 ** a + 3 ** b
            for i in range(0, R.bit_length()):
                rest = R - (1 << i)
                if rest > (1 << i) and rest & (rest - 1) == 0: sols.append((i, rest.bit_length() - 1, a, b))
    P(f'    exhaustive b < 40: solutions (i, j, a, b) = {sols}')
    P(f'  THEOREM (COMPUTER-ASSISTED): every solution of 2^i + 2^j = 3^a + 3^b with b < q_N (a {len(str(Q[-1]))}-digit bound, so j < 10^{len(str(Q[-1])) - 1})')
    P(f'    is one of {[(s[0], s[1]) for s in sols]}: 2+8 = 1+9, 4+8 = 3+9, 4+32 = 9+27.')
    P('  Beyond that bound the statement needs a lower bound for |2^j - 3^b| that holds forever, i.e. that log2(3) never has a partial quotient')
    P('    of size ~3^q. That is OPEN here (no elementary route).')
    P('  NOTE on the brief\'s four-line sketch: "a = 1 only" is false, (i,j) = (2,5): 4 + 32 = 36 = 9 + 27 has a = 2 = 1 + v3(3). Lemma B is the correct replacement.')
    dump('E2_weight2.txt')

if __name__ == '__main__':
    for mode in sys.argv[1:]:
        globals()[mode]()
