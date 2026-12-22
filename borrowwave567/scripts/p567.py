# Build 567: the two-copy borrow-wave collision operator on the base-9 carry register (exact).
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B borrowwave567/scripts/p567.py  -> raw/A.txt, raw/A.json
# Everything here is exact integer / Fraction arithmetic; characters are handled through their exact residue laws (Parseval), never floats.
import os, json, itertools
from fractions import Fraction as F
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
x = F(16, 49)
def d9(n, L):
    o = []
    for _ in range(L): o.append(n % 9); n //= 9
    return o
def one(B, s, e, P=False):
    if P: Q = (3*e - B) % 8; return Q, (9*B - 3*e + 9**s * Q)//8
    Q = (-B - e) % 8; return Q, (9*B + e + 9**s * Q)//8
def corners(d, P=False):
    """every switch word of length d-1: (weight exponent S = S_2(w - 2), first-switch step s0 (None if zero corner), B_d)."""
    out = []
    for mask in range(1, 2**(d - 1)):
        B = 0; w = 0; s0 = None
        for s in range(1, d):
            e = (mask >> (s - 1)) & 1
            if e and s0 is None: s0 = s
            Q, B = one(B, s, e, P); w += Q * 8**(s - 1)
        out.append((pop(w - 2), s0, B, mask))
    return out
def energy(law, M):            # law: dict residue -> weight (Fractions); returns M sum P^2 - 1 = sum_(h != 0) |chi(h)|^2 (Parseval)
    Z = sum(law.values()); return M * sum((v / Z)**2 for v in law.values()) - 1

rec('A1 PARSEVAL / TWO-COPY COLLISION (PROVED). For any weighted law P on Z/M, sum_(h != 0) |sum_b P(b) w^(hb)|^2 = M sum_b P(b)^2 - 1, and')
rec('   Pr[two independent weighted copies agree] = sum P(b)^2 = (1 + E)/M. So the energy E of a column, of B mod 8^r, or of a digit block IS the excess')
rec('   two-copy collision rate, and every "contraction factor" below is an exact rational number even though the characters themselves are cyclotomic.')
rec('')
rec('A2 BINOMIAL-MOMENT IDENTITY (PROVED): 9^j = (1 + 8)^j = sum_i C(j, i) 8^i, so for B = sum_j b_j 9^j (base 9)')
rec('     B = sum_(i < r) 8^i S_i(B) mod 8^r,   S_i(B) = sum_j C(j, i) b_j        (the i-th binomial moment of the digit vector).')
rec('   r = 1 is the old digit-sum rule B = S_9(B) mod 8; r = 2 adds 8 * sum j b_j. The character w_(8^r)^(hB) = prod_j w_(8^r)^(h b_j 9^j) factorises over')
rec('   columns, and column j enters with the multiplier 9^j mod 8^r, which has period 8^(r-1) in j (order of 9 mod 8^r).')
bad = 0
for B in range(0, 9**7, 977):
    b = d9(B, 8)
    for r in range(1, 6):
        if B % 8**r != sum(8**i * sum(comb(j, i) * b[j] for j in range(8)) for i in range(r)) % 8**r: bad += 1
rec(f'   checked B = 0..9^7 step 977, r = 1..5: failures {bad}')
OUT['A2'] = bad
rec('')
rec('A3 ONE UNIFORM BASE-9 DIGIT CONTRACTS EVERY MOD-8 CHARACTER BY EXACTLY 1/9 (PROVED): sum_(b=0..8) w_8^(hb) = (sum_(b=0..7) w_8^(hb)) + w_8^(8h) = 0 + 1.')
rec('   So for L independent uniform digits, the block-sum character is 9^-L at every h != 0 mod 8, and the block energy is exactly 7 * 81^-L.')
rec('   This is the base-9 / mod-8 mismatch doing the mixing: the digit alphabet has one more symbol than the borrow alphabet, and the extra symbol 8 = 0 mod 8')
rec('   is the whole residue. (For mod 8^r with r >= 2 the uniform digit is NOT 1/9-flat; only the bottom layer is.)')
okU = True
for L in range(1, 6):
    law = {}
    for t in itertools.product(range(9), repeat=L): law[sum(t) % 8] = law.get(sum(t) % 8, 0) + 1
    okU &= energy({k: F(v) for k, v in law.items()}, 8) == F(7, 81**L)
rec(f'   checked L = 1..5 by full enumeration of 9^L blocks: energy = 7/81^L exactly: {okU}')
OUT['A3'] = okU
rec('')
rec('A4 ONE-STEP DILATION (PROVED): B\' = (9B + e + 9^s Q)/8 with Q = (-B - e) mod 8 a function of B mod 8. Hence B\' mod 8^r is a function of')
rec('   (B mod 8^(r+1), e), and the weighted law moves DOWN one level per step:  P_(s+1)^(r)(b\') = sum_(e, a mod 8^(r+1) -> b\') x^pop(Q(a,e)) P_s^(r+1)(a).')
rec('   On characters: chi_(s+1)(h; 8^r) = sum_(a mod 8, e) x^pop(Q) w_(8^(r+1))^(h(e + 9^s Q)) (1/8) sum_(c = 0..7) w_8^(-ca) chi_s(9h + c 8^r; 8^(r+1)):')
rec('   a nonzero frequency h at level r is fed by the 8 frequencies 9h + c 8^r at level r + 1, none of which is 0. Reading L steps back needs level r + L,')
rec('   i.e. the whole register once 8^(r+L) > 9^s: the 2-adic future is the full carry. That is why the collision operator has to be run on columns.')
# exact check on the real weighted laws, B32, depths 6..12, r = 1..3
okD = True; nD = 0
for d in range(6, 13):
    C = corners(d); Cn = corners(d + 1)
    # build the law of B_d restricted to corners and the depth-(d+1) law by extension; weights after the first switch multiply by x^pop(Q)
    for r in (1, 2, 3):
        Pr1 = {}
        for S, s0, B, m in C: Pr1[B % 8**(r + 1)] = Pr1.get(B % 8**(r + 1), 0) + x**S
        lhs = {}
        for S, s0, B, m in Cn:
            if s0 is not None and s0 <= d - 1: lhs[B % 8**r] = lhs.get(B % 8**r, 0) + x**S
        rhs = {}
        for a, wa in Pr1.items():
            for e in (0, 1):
                Q = (-a - e) % 8; bp = ((9*a + e + 9**d * Q) // 8) % 8**r
                rhs[bp] = rhs.get(bp, 0) + wa * x**pop(Q)
        nD += 1; okD &= {k: v for k, v in lhs.items() if v} == {k: v for k, v in rhs.items() if v}
rec(f'   checked as an exact identity of weighted laws (B32, corners with s0 <= d - 1, d = 6..12, r = 1..3): {nD} cases, all equal: {okD}')
OUT['A4'] = okD
rec('')
rec('A5 THE BORROW CHARACTER FACTORS OVER INPUT DIGITS (PROVED): r_j = -(d_0 + ... + d_(j-1)) mod 8 (9 = 1 mod 8), so')
rec('   E[w_8^(h r_j)] = E[prod_(i<j) w_8^(-h d_i)], and an L-column block [i, i+L) moves the borrow by its digit sum. Define the exact block contraction')
rec('   kappa_L(i; d) = 8 sum_a P(b_i + ... + b_(i+L-1) = a mod 8)^2 - 1  (the block\'s two-copy excess collision; = 7 * 81^-L for uniform digits).')
rec('   Below: kappa_L over the exact rho^2-weighted law of B_d, d = 16, blocks starting at column i = 3 (above the switch register\'s 1/4 zone),')
rec('   conditioned on a nonzero register under the block: first switch s0 < d - (i + L) - 1, so columns i..i+L-1 all lie inside the filled register.')
DK = 16
CB = corners(DK); CP = corners(DK, P=True)
def kappa(C, i, L, cond):
    law = {}
    for S, s0, B, m in C:
        if not cond(s0): continue
        a = sum(d9(B, i + L)[i:i + L]) % 8; law[a] = law.get(a, 0) + x**S
    return energy(law, 8), sum(law.values())
KT = {}
for L in range(2, 8):
    i = 3
    if i + L > DK - 2: break
    k32, Z32 = kappa(CB, i, L, lambda s0, L=L: s0 is not None and s0 < DK - (i + L) - 1)
    kp, Zp = kappa(CP, i, L, lambda s0, L=L: s0 is not None and s0 < DK - (i + L) - 1)
    KT[L] = dict(B32=str(k32), B32P=str(kp), unif=str(F(7, 81**L)))
    rec(f'   L = {L}: kappa(B32) = {float(k32):.6f}   kappa(B32P) = {float(kp):.6f}   uniform 7/81^L = {7/81**L:.2e}')
OUT['A5'] = KT
rec('')
rec('A6 B32P FAILS NONZERO-WIDTH MIXING (PROVED). Its all-ones corner has w = 3, weight x^S_2(1) = x at EVERY depth, and carry B = 3 = (3, 0, 0, ...)_9:')
rec('   every block above column 0 has digit sum 0, a point mass. So for any block [i, i+L) with i >= 1, the weighted law of the block sum has an atom of')
rec('   mass >= pi_ghost(d) = x / Zc_d at 0, and kappa_L >= 8 pi_ghost^2 - 1 + ... ; more usefully, Pr[two copies agree] >= pi_ghost^2 for EVERY L:')
rec('   no geometric contraction in L is possible while pi_ghost stays bounded below. pi_ghost(d) on B32P, exact:')
GH = {}
for d in range(6, 17, 2):
    C = corners(d, P=True); Z = sum(x**S for S, s0, B, m in C) + x**(3*d - 4)
    g = [x**S for S, s0, B, m in C if m == 2**(d - 1) - 1][0]; Bg = [B for S, s0, B, m in C if m == 2**(d - 1) - 1][0]
    GH[d] = dict(share=str(g / Z), B=Bg)
    rec(f'     d = {d}: ghost carry {Bg}, ghost share x/Zc_d = {float(g / Z):.5f}')
rec('   The share does not decay with d (the frozen ghost keeps a fixed weighted mass), while on B32 the all-ones carry is the full-width -1 = (8, ..., 8)_9 block')
rec('   (Build 566) whose block sums 8L = 0 mod 8 are ALSO a point mass, but at weight x^S_2(w-2) with w growing in d: its share decays (below).')
GA = {}
for d in range(6, 17, 2):
    C = corners(d); Z = sum(x**S for S, s0, B, m in C) + x**(3*d - 4)
    g = [x**S for S, s0, B, m in C if m == 2**(d - 1) - 1][0]; GA[d] = str(g / Z)
    rec(f'     B32 all-ones share, d = {d}: {float(g / Z):.3e}')
OUT['A6'] = dict(B32P=GH, B32=GA)
# conditioned on register width: share of the B32 weight with s0 small enough, and the full kappa profile at d = 16 for L = 3 sliding up the register
rec('')
rec('A7 SLIDING THE BLOCK UP THE REGISTER (exact, d = 16, L = 3, s0 condition as in A5):')
SL = {}
for i in range(0, 11):
    if i + 3 > DK - 2: break
    k32, _ = kappa(CB, i, 3, lambda s0, i=i: s0 is not None and s0 < DK - (i + 3) - 1)
    kp, _ = kappa(CP, i, 3, lambda s0, i=i: s0 is not None and s0 < DK - (i + 3) - 1)
    SL[i] = (str(k32), str(kp)); rec(f'   i = {i:2d}: kappa_3(B32) = {float(k32):.5f}   kappa_3(B32P) = {float(kp):.5f}')
OUT['A7'] = SL
rec('')
rec('A8 THE CORNER SELF-COLLISION FLOOR (PROVED): two copies that pick the SAME corner agree in every column, so for every block and every L')
rec('     (1 + kappa_L)/8 = Pr[block sums agree] >= c_d := sum_w pi_w^2      (pi_w = x^S_2(w-2) / Zc_d, the corner law itself),')
rec('   i.e. kappa_L >= 8 c_d - 1. No column-mixing argument can push kappa below this floor; geometric contraction in L needs c_d -> 0 first.')
rec('   Exact c_d (and the heaviest single corner share) at d = 6..16:')
CC = {}
for d in range(6, 17, 2):
    row = {}
    for nm, P in (('B32', False), ('B32P', True)):
        C = corners(d, P); Z = sum(x**S for S, s0, B, m in C) + x**(3*d - 4)
        ws = [x**S for S, s0, B, m in C] + [x**(3*d - 4)]
        c = sum((w / Z)**2 for w in ws); mx = max(ws) / Z
        row[nm] = dict(c=str(c), max=str(mx))
    CC[d] = row
    rec(f'     d = {d:2d}: B32 c_d = {float(F(row["B32"]["c"])):.5f} (max corner {float(F(row["B32"]["max"])):.4f}, floor 8c-1 = {8*float(F(row["B32"]["c"]))-1:+.3f})   '
        f'B32P c_d = {float(F(row["B32P"]["c"])):.5f} (floor 8c-1 = {8*float(F(row["B32P"]["c"]))-1:+.3f})')
rec('   Reading: on B32P the floor is positive (about 4.3) at every depth, so B32P is rejected by the floor alone. On B32 the floor is negative (no')
rec('   obstruction) and c_d falls from 0.113 (d = 6) to 0.0076 (d = 16), roughly halving every 2 depths at the end (MEASURED trend, not a bound).')
rec('   kappa_L(B32) still sits near 0.02 - 0.15 instead of 7 * 81^-L, because a few heavy corners dominate at d = 16. The weighted corner law is the object.')
OUT['A8'] = CC
json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1)
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n')
