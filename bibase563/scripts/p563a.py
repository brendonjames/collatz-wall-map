# Build 563 Stage A: the same-cube all-r shell-carry theorem and the bi-base 9 <-> 8 right-to-left carry automaton.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B bibase563/scripts/p563a.py
# Everything exact (ints, Fractions, integer polynomials in x). Reads drainbridge553/raw/counts_{B32,B32P}.txt.gz (read-only).
# Writes raw/A.txt, raw/A.json.
import os, json, gzip
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
X3 = {'16/49': F(16, 49), '1/4': F(1, 4), '4/7': F(4, 7)}

# ---------------------------------------------------------------- machines
def step(y, P):            # P = False: B32 (+5, +9); P = True: B32P (+5, -7)
    if y % 8 == 3: return (9*y + 5)//8
    return (9*y - 7)//8 if P else (9*y + 9)//8
def fr(y, P, cap):
    k = 0
    while k < cap and y % 4 == 3: y = step(y, P); k += 1
    return k
def wsurv(W, P):           # one W-chart test; returns next W or None.  B32: W = 0, 7 mod 8 -> (9W + eps)/8, eps = W mod 2.  B32P: W = 0, 3 -> (9W - 3 eps)/8
    m = W % 8
    if P:
        if m == 0: return 9*W//8
        if m == 3: return (9*W - 3)//8
        return None
    if m == 0: return 9*W//8
    if m == 7: return (9*W + 1)//8
    return None
def wtests(W, P, cap):     # number of consecutive W-chart tests passed (capped)
    k = 0
    while k < cap:
        W = wsurv(W, P)
        if W is None: break
        k += 1
    return k
def trans(mask, d, P=False):
    """carry transducer (Build 562). B32: Q_s = (-B_s - eps) mod 8, B_(s+1) = (9 B_s + eps + 9^s Q_s)/8.  B32P: Q_s = (3 eps - B_s) mod 8, B_(s+1) = (9 B_s - 3 eps + 9^s Q_s)/8."""
    B = 0; Bs = [0]; Qs = []
    for s in range(1, d):
        e = mask >> (s - 1) & 1
        if P: Q = (3*e - B) % 8; num = 9*B - 3*e + 9**s * Q
        else: Q = (-B - e) % 8; num = 9*B + e + 9**s * Q
        B = num // 8; Qs.append(Q); Bs.append(B)
    return Qs, Bs
def one(B, s, e, P):       # one transducer step from carry B_s with switch e
    if P: Q = (3*e - B) % 8; return Q, (9*B - 3*e + 9**s * Q)//8
    Q = (-B - e) % 8; return Q, (9*B + e + 9**s * Q)//8

# ---------------------------------------------------------------- A0: W-chart = free run
rec('A0 the W-chart (PROVED, recomputed): y = 4W - 5. B32: y = 3 mod 8 <=> W even, y\' = (9W - 10)/2, and y\' = 3 mod 4 <=> W = 0 mod 8, W\' = 9W/8;')
rec('   y = 7 mod 8 <=> W odd, y\' = 9(W - 1)/2, y\' = 3 mod 4 <=> W = 7 mod 8, W\' = (9W + 1)/8. So a step survives iff W mod 8 in {0, 7}, 8W\' = 9W + eps with eps = W mod 2,')
rec('   and freerun(4W - 5) = 1 + (number of consecutive W-tests passed). B32P: the 7-branch is (9y - 7)/8, so survival is W mod 8 in {0, 3} and 8W\' = 9W - 3 eps.')
bad0 = 0
for P in (False, True):
    for W in range(1, 40000):
        if fr(4*W - 5, P, 60) != min(60, 1 + wtests(W, P, 59)): bad0 += 1
rec(f'   checked W = 1..39999 on B32 and B32P: mismatches {bad0}')
OUT['A0'] = bad0

# ---------------------------------------------------------------- A1: the shell-carry theorem
rec('')
rec('A1 SAME-CUBE ALL-r SHELL-CARRY THEOREM.')
rec('  (1) range lemma (PROVED). Extend a depth-d corner w_d (digits Q_1..Q_(d-1), carry B_d) by r switches; w\' = w_d + sum_(j<r) Q_(d+j) 8^(d-1+j).')
rec('      If w_d = 0 then every earlier switch was 0 and B_d = 0. While the new switches stay 0 the carry stays 0 and Q = 0 (w\' = 0); the first new 1, at s0 >= d,')
rec('      writes Q_(s0) = 7, so w\' >= 7 8^(d-1) > 2 8^(d-1) + 1. Either way w\' is never in [2, 2 8^(d-1) + 1].')
rec('      If w_d != 0 then 2 <= w_d <= 8^(d-1) - 1 (the corner is never 1, checked below), and w\' <= 2 8^(d-1) + 1 forces every digit above d to vanish and Q_d <= 1')
rec('      (Q_d = 2 already gives w\' >= 2 8^(d-1) + 2). Conversely Q_d in {0, 1} with zeros above gives w\' <= 8^(d-1) - 1 + 8^(d-1). So')
rec('      w\' in [2, 2 8^(d-1) + 1]  <=>  Q_d in {0, 1} and Q_(d+1) = ... = Q_(d+r-1) = 0.')
rec('  (2) zero digit = W-chart free step (PROVED). Q_s = 0 means B_s + eps = 0 mod 8: B_s = 0 mod 8 with eps = 0 or B_s = 7 mod 8 with eps = 1, i.e. B_s mod 8 in {0, 7}, eps = B_s mod 2,')
rec('      and the 9^s Q_s term drops: B_(s+1) = (9 B_s + eps)/8, the W-chart step exactly. At most one switch value survives each zero digit.')
rec('  (3) leaf image (PROVED below, checked). For Q_d in {0, 1}, T = 4(w_d + Q_d 8^(d-1)) - 5 is a depth-d tree leaf and z_d(T) = 4 B_(d+1) - 5.')
rec('      Proof: Build 562\'s transducer invariant is an exact RATIONAL identity: sum_(j<=d) Q_j 8^(j-1) + sum_(t<=d-1) eps_t 8^t / 9^(t+1) = 8^d B_(d+1) / 9^d.')
rec('      With the higher digits zero, W_0 := w\' = sum_(j<=d) Q_j 8^(j-1), so 9^d W_0 + sum_t eps_t 8^t 9^(d-1-t) = 8^d B_(d+1). The W-chart orbit with switches eps_t is')
rec('      W_d = (9^d W_0 + sum_t eps_t 9^(d-1-t) 8^t)/8^d, hence W_d = B_(d+1) exactly, and the y-image is 4 W_d - 5 = 4 B_(d+1) - 5.')
rec('      So the y-image 4W_d - 5 equals 4B_(d+1) - 5. Checked exhaustively below by running the machine itself.')

# exhaustive range lemma and leaf image, d + r <= 15
badR = 0; nR = 0; min_nonzero = None
for D in range(3, 16):
    for mask in range(2**(D - 1)):
        Qs, Bs = trans(mask, D)
        for d in range(2, D):
            r = D - d
            wd = sum(Q * 8**s for s, Q in enumerate(Qs[:d - 1])); wp = sum(Q * 8**s for s, Q in enumerate(Qs))
            inr = 2 <= wp <= 2 * 8**(d - 1) + 1
            cond = wd != 0 and Qs[d - 1] in (0, 1) and all(q == 0 for q in Qs[d:])
            nR += 1
            if inr != cond: badR += 1
            if wd and (min_nonzero is None or wd < min_nonzero): min_nonzero = wd
rec(f'  range lemma checked on every (mask, d, r) with d + r <= 15: {nR} cases, mismatches {badR}; least nonzero corner value seen {min_nonzero}')
badL = 0; nL = 0; bnd = 0
for P in (False, True):
    for d in range(2, 15):
        for mask in range(1, 2**(d - 1)):
            Qs, Bs = trans(mask, d, P); wd = sum(Q * 8**s for s, Q in enumerate(Qs)); Bd = Bs[-1]
            for e in (0, 1):
                Q, B1 = one(Bd, d, e, P)
                if Q > 1: continue
                Tl = 4*(wd + Q * 8**(d - 1)) - 5; y = Tl; ok = True
                for _ in range(d):
                    if y % 4 != 3: ok = False; break
                    y = step(y, P)
                nL += 1
                if not ok or y != 4*B1 - 5: badL += 1
                if not P and not (1 <= B1 and 4*B1 < 9**d): bnd += 1
rec(f'  leaf image z_d(T) = 4 B_(d+1) - 5 by running the machine d steps from T (B32 and B32P with their own transducers), d = 2..14: {nL} leaves, mismatches {badL};')
rec(f'  the bound 1 <= B_(d+1) < 9^d / 4 on B32: violations {bnd}')
OUT['A1_range'] = dict(cases=nR, bad=badR, min_nonzero=min_nonzero); OUT['A1_leaf'] = dict(n=nL, bad=badL, bound_bad=bnd)

# psi_r and the formula against drainbridge553
def psi_parts(Bd, d, r, P):
    """returns (n0, n1): does the Q_d = 0 child survive r - 1 W-tests, does the Q_d = 1 child (0/1 each)."""
    n0 = n1 = 0
    for e in (0, 1):
        Q, B1 = one(Bd, d, e, P)
        if Q > 1: continue
        if wtests(B1, P, r - 1) >= r - 1:
            if Q == 0: n0 += 1
            else: n1 += 1
    return n0, n1
def load_counts(name):
    Z = {}
    with gzip.open(os.path.join(ROOT, 'drainbridge553', 'raw', f'counts_{name}.txt.gz'), 'rt') as g:
        for ln in g:
            if ln.startswith('M'): continue
            d, r, S, c, i = map(int, ln.split())
            Z.setdefault((d, r), {}); Z[(d, r)][S] = Z[(d, r)].get(S, 0) + c
    return Z
def Zpoly(Zc, d, r):        # Z_d(x; F_r) = sum over free run >= r (r = 64 means >= 64)
    p = {}
    for rr in range(r, 65):
        for S, c in Zc.get((d, rr), {}).items(): p[S] = p.get(S, 0) + c
    return {S: c for S, c in p.items() if c}
rec('')
rec('  (4) the formula. Write psi_r(B_d, 9^d; x) = [n0 + x n1]/(1 + x), n0 / n1 = 1 if the switch giving Q_d = 0 / 1 exists and its carry B_(d+1) passes r - 1 W-tests.')
rec('      By (1)-(3): Z_d(x; F_r) = x^2 (1 + x) sum_(w in F~_d, w != 0) psi_r(B_d(w)) x^(S_2(w - 2)) as an exact integer polynomial in x, and dividing by')
rec('      x^2 (1 + x) Zc_d, Zc_d = x^(3d - 4) + sum_(w != 0) x^(S_2(w - 2)) (the full corner sum, w = 0 at weight x^(3d-4)), gives the prompt\'s pi_d^(x)(F_r).')
rec('      (The tree leaf T = 4w\' - 5 has popcount S_2(w\' - 2) + 2: that is the x^2.)')
res = {}
for name, P in (('B32', False), ('B32P', True)):
    Zc = load_counts(name); bad = 0; n = 0; badT = 0
    # independent direct tree in Python (mirrors tree553: coin c = (3 - z) mod 4, children c, c + 4), d <= 14
    lev = [(0, 0, 0)]   # (T, z, S)
    trees = {}
    for d in range(1, 15):
        nl = []
        for (Tn, z, S) in lev:
            c = (3 - z) % 4
            for t in (c, c + 4):
                nl.append((Tn + t * 8**(d - 1), step(z + t * 9**(d - 1), P), S + pop(t)))
        lev = nl; trees[d] = lev
    for d in range(2, 15):
        corners = []
        for mask in range(1, 2**(d - 1)):
            Qs, Bs = trans(mask, d, P); wd = sum(Q * 8**s for s, Q in enumerate(Qs)); corners.append((Bs[-1], pop((wd - 2) % 8**(d - 1))))
        for r in range(1, 13):
            Zd = Zpoly(Zc, d, r)
            # direct tree
            Zt = {}
            for (Tn, z, S) in trees[d]:
                if fr(z, P, r + 1) >= r: Zt[S] = Zt.get(S, 0) + 1
            # corner formula
            Zf = {}
            for Bd, S in corners:
                n0, n1 = psi_parts(Bd, d, r, P)
                if n0: Zf[S + 2] = Zf.get(S + 2, 0) + n0
                if n1: Zf[S + 3] = Zf.get(S + 3, 0) + n1
            n += 1
            if Zf != Zd: bad += 1
            if Zt != Zd: badT += 1
    res[name] = dict(pairs=n, formula_bad=bad, pytree_bad=badT)
    rec(f'  {name}: (d, r) pairs d = 2..14, r = 1..12: {n}; corner formula vs drainbridge553 Z_d(x; F_r) (exact integer polynomials): mismatches {bad};'
        f' independent Python tree vs 553: mismatches {badT}')
OUT['A1_formula'] = res

# uniform mean
rec('')
rec('  (5) exact uniform mean (PROVED). Fix the phase P = 9^d mod 8^r. Over b uniform mod 8^r: Q_d = 0 for b = 0 (eps 0) and b = 7 (eps 1) mod 8; Q_d = 1 for b = 7 (eps 0) and')
rec('      b = 6 (eps 1) mod 8. Inside one class b = b0 + 8k the new carry is B\' = const + 9k mod 8^(r-1), a bijection of k mod 8^(r-1), so B\' is uniform mod 8^(r-1).')
rec('      Each W-test keeps exactly 2 of 8 residues and pushes the survivors forward uniformly (same bijection), so r - 1 tests keep 4^-(r-1) of them. Hence')
rec('      n0-total = n1-total = 2 * 8^(r-1) * 4^-(r-1) = 2^r and E_b[psi_r] = 2^r (1 + x)/((1 + x) 8^r) = 4^-r, for EVERY x, EVERY phase (odd or not), EVERY r.')
rec('      The same count holds on B32P (its test also keeps 2 of 8): the mean cannot tell B32 from B32P. The difference is WHERE the survivors sit in weight.')
def psi_mod(b, Pm, r, mod, Pmach):
    n0 = n1 = 0
    for e in (0, 1):
        if Pmach: Q = (3*e - b) % 8; num = 9*b - 3*e + Pm*Q
        else: Q = (-b - e) % 8; num = 9*b + e + Pm*Q
        if Q > 1: continue
        W = (num % mod) // 8; m2 = mod // 8; k = 0; ok = True
        for _ in range(r - 1):
            Wn = wsurv(W, Pmach)
            if Wn is None: ok = False; break
            m2 //= 8; W = Wn % m2 if m2 > 1 else 0
        if ok:
            if Q == 0: n0 += 1
            else: n1 += 1
    return n0, n1
badM = 0; nM = 0
for Pmach in (False, True):
    for r in range(1, 5):
        mod = 8**r
        for Pm in range(1, mod, 2):
            t0 = t1 = 0
            for b in range(mod):
                a, c = psi_mod(b, Pm, r, mod, Pmach); t0 += a; t1 += c
            nM += 1
            if t0 != 2**r or t1 != 2**r: badM += 1
    for r in range(5, 7):
        mod = 8**r
        for d in (1, 2, 3, 8, 13):
            Pm = pow(9, d, mod); t0 = t1 = 0
            for b in range(mod):
                a, c = psi_mod(b, Pm, r, mod, Pmach); t0 += a; t1 += c
            nM += 1
            if t0 != 2**r or t1 != 2**r: badM += 1
rec(f'      checked exhaustively: every odd phase mod 8^r for r = 1..4 and the phases 9^d (d = 1, 2, 3, 8, 13) for r = 5, 6, on B32 and B32P: {nM} (machine, r, phase) cases, failures {badM}')
# the mod-8^r reduction is exact: compare psi_mod with the exact psi on real carries
badRed = 0
for d in range(2, 13):
    for mask in range(1, 2**(d - 1), 3):
        Qs, Bs = trans(mask, d)
        for r in (1, 2, 3, 5):
            if psi_parts(Bs[-1], d, r, False) != psi_mod(Bs[-1] % 8**r, pow(9, d, 8**r), r, 8**r, False): badRed += 1
rec(f'      psi_r depends only on (B_d mod 8^r, 9^d mod 8^r): exact psi vs reduced psi on real carries d = 2..12, r = 1, 2, 3, 5: mismatches {badRed}')
OUT['A1_mean'] = dict(cases=nM, bad=badM, reduction_bad=badRed)

# B32P ghost
rec('')
gh = []
for r in range(1, 65):
    Q, B1 = one(3, 10, 1, True); n0, n1 = psi_parts(3, 10, r, True); gh.append((Q, B1, n0, n1))
ghok = all(g == (0, 3, 1, 0) for g in gh)
ghd = all(any(sum(Q * 8**s for s, Q in enumerate(trans(m, d, True)[0])) == 3 and trans(m, d, True)[1][-1] == 3 for m in [2**(d - 1) - 1]) for d in range(2, 14))
x = X3['16/49']
rec(f'  (6) B32P contrast (PROVED): the all-ones word has w = 3 and B_d = 3 at every depth (checked d = 2..13: {ghd}); Q_d = (3 - 3) = 0 with eps = 1, and B_(d+1) = (27 - 3)/8 = 3.')
rec(f'      B32P\'s W-test fixes 3 (3 mod 8 = 3 survives, (9*3 - 3)/8 = 3), so psi_r(3) = 1/(1 + x) for every r: checked r = 1..64: {ghok}.')
rec(f'      Its corner weight is x^(S_2(1)) = x, so in Z_d(x; F_r) = x^2 (1+x) sum psi_r x^S the ghost alone contributes x^2 (1+x) x / (1+x) = x^3 to EVERY shell r:')
rec(f'      exactly drainbridge553\'s constant x^3 term in every B32P drain sum, now seen as one frozen carry. pi_d(F_r) >= x / ((1+x) Zc_d) with no 4^-r decay (theta = 4).')
rec(f'      On B32 the same carry 3 has Q_d = (-3 - eps) mod 8 in {{5, 4}}: psi_r(3) = 0 for every r.')
OUT['A1_ghost'] = dict(fixed=ghok, depths=ghd)

# ---------------------------------------------------------------- A2: the bi-base automaton
rec('')
rec('A2 BI-BASE 9 <-> 8 RIGHT-TO-LEFT CARRY AUTOMATON.')
rec('  Write B_s = sum_(i=0..s-2) b_i 9^i and set (d_(s-1), ..., d_1, d_0) = (b_(s-2), ..., b_0, eps_(s-1)), so 9 B_s + eps = sum_(j<s) d_j 9^j and 8 B_(s+1) = Q_s 9^s + sum_(j<s) d_j 9^j.')
rec('  Automaton (r_0 = 0): r_(j+1) = (r_j - d_j) mod 8, c_j = r_(j+1) + floor((r_(j+1) + d_j)/8), j = 0..s-1.')
rec('  THEOREM (PROVED). c_(s-1) ... c_0 are the base-9 digits of B_(s+1), and r_s = Q_s.')
rec('   Proof: write r_(j+1) = r_j - d_j + 8k_j, k_j in {0, 1}. Then floor((r_(j+1) + d_j)/8) = floor((r_j + 8k_j)/8) = k_j, and 8c_j = d_j - r_j + 9 r_(j+1).')
rec('   Summing 9^j times this: 8 sum c_j 9^j = sum d_j 9^j + r_s 9^s - r_0 = sum d_j 9^j + r_s 9^s. Mod 8 the right side is sum d_j + r_s = sum d_j - sum d_j = 0 (r_s = -sum d_j mod 8),')
rec('   and Q_s is the unique digit in [0, 7] with sum d_j + Q_s = 0 mod 8 (as 9 = 1 mod 8), so r_s = Q_s and sum c_j 9^j = B_(s+1). Digits: c_j = r_(j+1) + k_j is in [0, 8]')
rec('   because k_j = 1 only when d_j > r_j, and then c_j = r_j - d_j + 9 <= 8. Division by 8 = 9 - 1 is a borrow wave moving right to left (low column to high).')
rec('  Digit-sum identity (PROVED): summing 8c_j = d_j - r_j + 9 r_(j+1) over j: 8 S_9(B_(s+1)) = S_9(B_s) + eps + 8 sum_(j=1..s) r_j + r_s, i.e.')
rec('      8 (S_9(B_(s+1)) - sum_(j=1..s) r_j) = Q_s + S_9(B_s) + eps_(s-1).')
rec('  B = S_9(B) mod 8 (PROVED: 9 = 1 mod 8), so the top digit q(w_d) = (-B_d) mod 8 = (-S_9(B_d)) mod 8: the mod-8 negated base-9 digit sum.')
rec('  First switch (PROVED): before s0 all B = 0, so B_(s0+1) = (7 9^(s0) + 1)/8 = 7 (9^(s0) - 9)/8 + 8 = (7, ..., 7, 8)_9 with s0 digits.')
def d9(n, L):
    out = []
    for _ in range(L): out.append(n % 9); n //= 9
    return out
badA = {'digits': 0, 'Q': 0, 'sum': 0, 'S9': 0, 'first': 0}; nA = 0
for D in range(2, 15):
    for mask in range(2**(D - 1)):
        B = 0
        for s in range(1, D):
            e = mask >> (s - 1) & 1
            dg = [e] + d9(B, s - 1); r = 0; rs = []; cs = []
            for j in range(s):
                rn = (r - dg[j]) % 8; cs.append(rn + (rn + dg[j])//8); r = rn; rs.append(rn)
            Q, Bn = one(B, s, e, False); nA += 1
            if cs != d9(Bn, s) or Bn >= 9**s: badA['digits'] += 1
            if rs[-1] != Q: badA['Q'] += 1
            if 8*(sum(d9(Bn, s)) - sum(rs)) != Q + sum(d9(B, s)) + e: badA['sum'] += 1
            if Bn % 8 != sum(d9(Bn, s)) % 8: badA['S9'] += 1
            if mask and s == (mask & -mask).bit_length():
                if d9(Bn, s) != [8] + [7]*(s - 1): badA['first'] += 1
            B = Bn
rec(f'  checked every transducer step of every mask, d = 2..14 ({nA} steps): failures {badA}')
# low columns = switch register (new, found while reading the column audit)
rec('  Low-column register (PROVED): for s - 1 >= k, 8 B_s = 9 B_(s-1) + eps_(s-2) mod 9^k (the 9^(s-1) Q term vanishes), so by induction B_s mod 9^k is a fixed')
rec('  function of the last k switches eps_(s-2), ..., eps_(s-1-k). In particular b_0(B_s) = 8 eps_(s-2) (8^-1 = 8 mod 9), so column 1 and column 2 of the borrow wave agree:')
rec('  r_2 = -(eps_(s-1) + 8 eps_(s-2)) = -eps_(s-1) = r_1 mod 8. The bottom of the base-9 register is the RECENT switch history, mirror image of the real place (the recent digit history).')
lowbad = 0; lown = 0
for D in range(4, 15):
    for mask in range(2**(D - 1)):
        Qs, Bs = trans(mask, D); s = D - 1; Bsv = Bs[-2]
        for k in (1, 2, 3):
            if s - 1 >= k:
                # rebuild B_s mod 9^k from the last k switches alone
                v = 0
                for t in range(k, 0, -1):
                    e = mask >> (s - 1 - t) & 1; v = (9 * v + e) * pow(8, -1, 9**k) % 9**k
                lown += 1
                if v != Bsv % 9**k: lowbad += 1
        if s >= 2 and Bsv % 9 != 8 * (mask >> (s - 2) & 1): lowbad += 1
rec(f'  checked (B_s mod 9^k from the last k switches, k = 1..3, and b_0 = 8 eps), every mask d = 4..14: {lown} cases, failures {lowbad}')
OUT['A2_lowcols'] = dict(n=lown, bad=lowbad)
# B32P: same automaton, with d_0 = -3 eps handled by the 9-borrow (the B32P carry stays 3 = (0,...,0,3)_9 on the ghost)
ghostcols = all(d9(trans(2**(d - 1) - 1, d, True)[1][-1], d - 1) == [3] + [0]*(d - 2) for d in range(2, 30))
rec(f'  B32P ghost (PROVED): B_s = 3 = (0, ..., 0, 3)_9 at every depth (checked s = 2..29: {ghostcols}); every column j >= 1 is 0 forever, while on B32 the first switch fills ALL s0 columns with 7s and an 8.')
rec('  So on B32 the carry is a full-width base-9 register from the first 1 on, and every later digit Q_s is the borrow that has crossed ALL columns: the top digit is a function of the whole register.')
rec('  On B32P\'s ghost the register is one column wide and the borrow wave dies at column 0. That is the structural difference the shell law has to see.')
OUT['A2'] = dict(steps=nA, bad=badA, ghost_cols=ghostcols)

# column occupation right after the first switch, and how fast columns refill: fraction of columns of B_d holding a 0 digit (B32), weighted at x = 16/49
rec('')
x = X3['16/49']
rows = []
for d in (6, 10, 14, 16):
    num = F(0); den = F(0); zc = F(0)
    for mask in range(1, 2**(d - 1)):
        Qs, Bs = trans(mask, d); wd = sum(Q * 8**s for s, Q in enumerate(Qs)); wt = x**pop(wd - 2)
        dg = d9(Bs[-1], d - 1); den += wt; num += wt * F(sum(1 for t in dg if t == 0), d - 1)
    rows.append((d, float(num/den)))
rec('  MEASURED: weighted share of zero base-9 columns in B_d on B32 (x = 16/49): ' + ', '.join(f'd {d}: {v:.4f}' for d, v in rows) + ' (uniform digits would give 1/9 = 0.1111).')
OUT['A2_zero_cols'] = rows

open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n')
json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1, default=str)
