# Build 559 Stage B: the cross-sibling pairing bound at the root, the convex multi-root bound, and arbitrary-root subtrees.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B jointtilt559/scripts/p559b.py SCRATCH
# SCRATCH holds walk559 outputs: w_r3_B32.txt / w_r7_B32.txt / w_r3_B32P.txt / w_r7_B32P.txt (root-letter trees to d = 32),
# w_cut_B32.txt (full tree to d = 28 with the first 4 branch bits recorded), roots.txt and sub_<tag>_<r>_<e>.txt (subtrees to depth 18).
# Writes raw/B.txt, raw/B.json.
import os, sys, json, math
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
SC = sys.argv[1]
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
def load(fn):
    H = {}; P = {}
    for ln in open(os.path.join(SC, fn)):
        a = ln.split()
        if a[0] == 'H': H.setdefault(int(a[1]), []).append((int(a[2]), int(a[3]), int(a[4])))
        else: P.setdefault(int(a[1]), []).append((int(a[2]), int(a[3]), int(a[4])))
    return H, P
def cls(rows, x):
    acc = [F(0)]*4
    for u, S, c in rows: acc[u % 4] += c * x**S
    return acc
def C2v(acc):
    z = sum(acc); return 4 * sum(a*a for a in acc) / (z*z) - 1
P3 = json.load(open(os.path.join(ROOT, 'bootstrap556', 'raw', 'P3.json'))); Cs = F(P3['theorem']['Cstar'])
rho = F(4, 7)
# ======================= B1 root pairing =======================
rec('B1 cross-sibling pairing (PROVED). For a node a with child subtrees carrying mod-4 mass vectors s0, s1 (totals Z0, Z1) and transforms s^_i(h) = sum_r s_i(r) i^(h r):')
rec('   4 sum_r s0(r) s1(r) = sum_(h=0..3) s^_0(h) conj(s^_1(h)), so D(a) = 4 sum_r s0 s1 - Z0 Z1 = sum_(h=1..3) s^_0(h) conj(s^_1(h)) (real), and by the pairing inequality')
rec('   |D(a)| <= sqrt(sum_h |s^_0|^2) sqrt(sum_h |s^_1|^2) = Z0 Z1 sqrt(C_2(sub 0) C_2(sub 1)).  At the root: C_2(pi_d) = p3^2 C_2(root 3) + p7^2 C_2(root 7) + 2 D/Z^2, p_i = Z_i/Z.')
B1 = {}
for m in ('B32', 'B32P'):
    H3, _ = load(f'w_r3_{m}.txt'); H7, _ = load(f'w_r7_{m}.txt')
    rows = []; okid = True; okb = True
    for d in range(2, 33):
        a3 = cls(H3[d], rho); a7 = cls(H7[d], rho); Z3 = sum(a3); Z7 = sum(a7); Zt = Z3 + Z7
        full = [a + b for a, b in zip(a3, a7)]; Cf = C2v(full); c3 = C2v(a3); c7 = C2v(a7)
        D = 4 * sum(a*b for a, b in zip(a3, a7)) - Z3*Z7
        okid &= Cf * Zt*Zt == c3 * Z3*Z3 + c7 * Z7*Z7 + 2*D
        okb &= D*D <= Z3*Z3 * Z7*Z7 * c3 * c7
        term = 2*D / (Zt*Zt); bound = 2 * (Z3/Zt) * (Z7/Zt) * math.sqrt(float(c3 * c7)); old = 6 * float(Z3*Z7 / (Zt*Zt))
        rows.append(dict(d=d, term=float(term), bound=bound, old=old, C2=float(Cf), C3=float(c3), C7=float(c7)))
    B1[m] = dict(identity=okid, bound=okb, rows=rows)
    rec(f'   {m:4s}: root identity exact at d = 2..32: {okid}; |D| <= Z3 Z7 sqrt(C3 C7) (squared, exact): {okb}')
    for r_ in rows:
        if r_['d'] in (13, 20, 26, 32):
            rec(f'      d {r_["d"]:2d}: root term 2D/Z^2 = {r_["term"]:+.3e}; pairing bound {r_["bound"]:.3e}; the old cap 3 * 2 p3 p7 = {r_["old"]:.3f}; C_2(root 3) = {r_["C3"]:.2e}, C_2(root 7) = {r_["C7"]:.2e}, C_2(full) = {r_["C2"]:.2e}')
rec('   On B32 the root term drops from the 3/2-type cap to the 1e-4..1e-6 range: the pairing bound is only as small as the two half-trees are spread out, so it moves the root problem into the')
rec('   half-trees (whose own C_2 is again a (H2\')-type quantity). On B32P both halves stay concentrated and the bound stays O(0.1..1).')
OUT['B1'] = B1
# ======================= B1b convex multi-root =======================
rec('B1 convex multi-root bound (PROVED): pi_d = sum_a w(a) pi_(d - e0)(a) with w(a) = Z(a)/Z over the 2^e0 cut nodes, and sqrt(C_2) is a norm of the nonzero transform coefficients, so')
rec('   sqrt(C_2(pi_d)) <= sum_a w(a) sqrt(C_2(pi(a))) (triangle inequality). Measured on B32, d = 28, rho 4/7 (cut by the first e0 branch bits):')
_, PC = load('w_cut_B32.txt'); mr = {}
for e0 in range(1, 5):
    groups = {}
    for p, rows in PC.items(): groups.setdefault(p % (1 << e0), []).extend(rows)
    accs = [cls(rows, rho) for rows in groups.values()]; full = [sum(a[i] for a in accs) for i in range(4)]; Zt = sum(full)
    lhs = math.sqrt(float(C2v(full))); rhs = sum(float(sum(a) / Zt) * math.sqrt(float(C2v(a))) for a in accs)
    mr[e0] = (lhs, rhs); rec(f'   e0 = {e0}: sqrt(C_2(pi_28)) = {lhs:.3e} <= {rhs:.3e} = sum w sqrt(C_2(sub)) ({rhs/lhs:.1f}x slack)')
rec('   The bound is true and loose: the subtrees cancel each other (their transforms point different ways), and the triangle inequality throws that cancellation away.')
OUT['multiroot'] = mr
# ======================= B2 arbitrary roots =======================
rec('B2 arbitrary-root subtrees (MEASURED, exact Fractions; walk559 from root z0 at phase 9^e0, depth m <= 18). For each root: r(z0) = free run of z0; entry m* = first m from which')
rec('   C_2(pi^rho) <= C* and C_2(pi^(rho^2)) <= 1/75 hold at every later depth up to 18 (None = not reached by 18).')
def fr(y, cap=200):
    k = 0
    while k < cap and y % 4 == 3: y = (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8; k += 1
    return k
roots = [ln.split() for ln in open(os.path.join(SC, 'roots.txt'))]
B2 = []
for tag, r, z in roots:
    z = int(z)
    for e0 in (0, 12):
        H, _ = load(f'sub_{tag}_{r}_{e0}.txt')
        c1 = {m: C2v(cls(H[m], rho)) for m in range(1, 19)}; c2 = {m: C2v(cls(H[m], rho*rho)) for m in range(1, 19)}
        good = [m for m in range(1, 19) if all(c1[j] <= Cs and c2[j] <= F(1, 75) for j in range(m, 19))]
        ms = good[0] if good else None
        B2.append(dict(tag=tag, r=fr(z), z=str(z), e0=e0, mstar=ms, C2_18=float(c1[18]), C2y_18=float(c2[18])))
for e0 in (0, 12):
    rec(f'   phase 9^{e0}:')
    for tag in ('g9', 'g5', 'rnd'):
        rr = [b for b in B2 if b['tag'] == tag and b['e0'] == e0]
        rec(f'      {"near -9" if tag == "g9" else "near -5" if tag == "g5" else "random"}: (r(z0), m*, C_2 at 18, C_2(rho^2) at 18) = ' + ', '.join(f'({b["r"]}, {b["mstar"]}, {b["C2_18"]:.3f}, {b["C2y_18"]:.3f})' for b in rr))
rec('   Read: a root hugging a ghost to depth r spends its first ~r levels draining for free, and its subtree law is concentrated until well after that; within 18 levels most roots never')
rec('   meet both ceilings at once. A closed multi-root induction needs the family {subtrees of roots with r(z0) <= R} with an entry delay that grows with R, and the depth-18 data does not yet show the delay is r + d0 with a fixed d0.')
OUT['B2'] = B2
open(os.path.join(RAW, 'B.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(OUT, open(os.path.join(RAW, 'B.json'), 'w'), indent=1, default=str)
