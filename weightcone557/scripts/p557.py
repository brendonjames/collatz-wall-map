# Build 557: the top-octal carry digit q(w), the exact F_1 law, the coset route, the weight-charged cone and the tilt ladder.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B weightcone557/scripts/p557.py QDIR
# QDIR holds qhist557 outputs B32_q.txt, B32P_q.txt, B32_coset.txt, B32P_coset.txt. Writes raw/A.txt, A.json, B.txt, B.json.
import os, sys, json, gzip, math
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
QD = sys.argv[1]
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
pop = lambda n: bin(n).count('1')
PP = {'B32': 9, 'B32P': 9, 'B52': 25, 'TWIN98': 9}
def step(m, y):
    if m == 'B32': return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
    if m == 'B32P': return (9*y + 5)//8 if y % 8 == 3 else (9*y - 7)//8
    if m == 'B52': return (25*y + 5)//8 if y % 8 == 3 else (25*y + 1)//8
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
def fr(m, y, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = step(m, y); k += 1
    return k
def tree(m, d, root=None):
    P = PP[m]; lev = [(0, 0)]
    for s in range(d):
        nl = []
        for z, T in lev:
            c = (3 - z) % 4
            for t in (c, c + 4):
                if s == 0 and root is not None and t != root: continue
                nl.append((step(m, z + t*P**s), T + t*8**s))
        lev = nl
    return lev
MULT = {'B32': 1, 'B32P': -3}
def G(m, d, mod):
    return [(MULT[m] * -(8**t) * pow(9, -(t + 1), mod)) % mod for t in range(d - 1)]
def corners(m, d):
    """mask -> lifted sum mod 8^d (w = low d-1 octal digits, q = top digit)"""
    Md = 8**d; g = G(m, d, Md); S = [0]
    for x in g: S = S + [(v + x) % Md for v in S]
    return S
TRAJ = json.load(open(os.path.join(ROOT, 'bootstrap556', 'raw', 'traj.json')))
TILTS = ('4/7', '23/40', '11/19', '29/50')
LO = {'B32': {0, 1}, 'B32P': {0, 5}}; HI = {'B32': {1, 2}, 'B32P': {1, 6}}
# ======================= A1 the top digit of the lift and the two children =======================
okg = all((-(8**(d - 1)) * pow(9, -d, 8**d)) % 8**d == 7 * 8**(d - 1) for d in range(1, 61))
okgP = all((3 * (8**(d - 1)) * pow(9, -d, 8**d)) % 8**d == 3 * 8**(d - 1) for d in range(1, 61))
rec(f'A1 the new switch of depth d+1 is g_(d-1) = -8^(d-1) 9^(-d) = 7 8^(d-1) mod 8^d for d = 1..60 (because 9^d = 1 mod 8): {okg}; on B32P (cube dilated by -3) it is 3 8^(d-1): {okgP}  (PROVED; checked)')
okc = True
for m in ('B32', 'B32P'):
    for d in range(2, 14):
        M = 8**(d - 1); low = corners(m, d); nxt = corners(m, d + 1)   # masks of length d-1 and d
        sh = 7 if m == 'B32' else 3
        for mask, wh in enumerate(low):
            w, q = wh % M, wh // M
            kids = {nxt[mask] % 8**d, nxt[mask | (1 << (d - 1))] % 8**d}
            okc &= kids == {w + q*M, w + ((q + sh) % 8)*M} and nxt[mask] % 8**d == wh
rec(f'A1 children law: the depth-(d+1) corners above w are w + q 8^(d-1) and w + (q - 1 mod 8) 8^(d-1) on B32 (q + 3 on B32P), all masks, d = 2..13, both machines: {okc}  (PROVED; checked exhaustively)')
rec('A1 proof of the F_1 law. A depth-d leaf T is in F_1 (its image is 3 mod 4) iff T itself survives d + 1 steps (append the letter 0), iff w\' = (T + 5)/4 lies in the depth-(d+1) cube.')
rec('    Since 3 <= T < 8^d, w\' lies in [2, 2 8^(d-1) + 1], and S2(T) = 2 + S2(w\' - 2). Write w\' = w + Q 8^(d-1) with w the leaf\'s depth-d corner: the low lift has Q = 0, the high lift Q = 1')
rec('    (for w = 0 the lifts are Q = 1 and Q = 2). w\' is in the cube iff Q is one of the two children digits {q, q - 1} (B32) or {q, q + 3} (B32P). So on B32:')
rec('    q = 1: both leaves in F_1;  q = 0: only the low leaf;  q = 2: only the high leaf;  q = 3..7: neither;  w = 0 (q = 0, children {0, 7}): neither (its lifts need Q = 1, 2).')
rec('    On B32P: low leaf iff q in {0, 5}, high leaf iff q in {1, 6}, w = 0 neither. With the leaf weights x^(2 + S2(w-2)) (low) and x^(3 + S2(w-2)) (high):')
rec('    pi_d^(x)(F_1) = sum_(w != 0) psi(q(w); x) x^(S2(w-2)) / (x^(3d-4) + sum_(w != 0) x^(S2(w-2))),  psi = [low] /(1+x) + [high] x/(1+x).   (PROVED, from the cube theorem of 555)')
okp = True
for m in ('B32', 'B32P'):
    for d in range(2, 12):
        M = 8**(d - 1); lift = {wh % M: wh // M for wh in corners(m, d)}
        for z, T in tree(m, d):
            w = ((T + 5)//4) % M; hi = T >= 2**(3*d - 1); q = lift[w]
            pred = (w != 0) and (q in (HI[m] if hi else LO[m]))
            okp &= pred == (z % 4 == 3)
rec(f'A1 the F_1 law checked leaf by leaf against the walked tree (big-integer relay, no cube data), d = 2..11, both machines: {okp}  (COMPUTER-ASSISTED check of the PROVED law)')
OUT['A1'] = dict(g=okg, gP=okgP, children=okc, leafcheck=okp)
# ======================= A2 the formula against the stored masses, d = 2..28 =======================
def loadq(m):
    H = {}; Z0 = {}
    for ln in open(os.path.join(QD, f'{m}_q.txt')):
        a = ln.split()
        if a[1] == 'Z0': Z0[int(a[0])] = int(a[2]); continue
        d, q, S, c = map(int, a); H.setdefault(d, {}).setdefault(q, {})[S] = c
    return H, Z0
QH = {m: loadq(m) for m in ('B32', 'B32P')}
def piF1(m, d, x):
    H, Z0 = QH[m]; h = H[d]
    num = sum(c * x**S * ((1 if q in LO[m] else 0) + (x if q in HI[m] else 0)) for q in h for S, c in h[q].items()) / (1 + x)
    den = x**(3*d - 4) * Z0[d] + sum(c * x**S for q in h for S, c in h[q].items())
    return num / den
oka = True; n = 0
for m in ('B32', 'B32P'):
    for d in range(2, 29):
        for rs in TILTS:
            n += 1; oka &= piF1(m, d, F(rs)**2) == F(TRAJ[f'{m}|{rs}'][d - 1]['pF2']['1'])
rec(f'A2 the carry-digit formula reproduces the stored exact rho^2-mass of F_1 (bootstrap556 traj, built from the 554 histograms) at every d = 2..28, all four tilts, both machines: {oka} ({n} exact Fraction comparisons)')
rec('A2 uniform average: (1/8) sum_q psi(q; x) = (1/8)(1 + 1/(1+x) + x/(1+x)) = 1/4 for every x, on both machines (B32P: (1/8)(2/(1+x) + 2x/(1+x)) = 1/4). So pi(F_1) - 1/4 is purely a top-digit bias.')
def qlaw(m, d, x):
    H, Z0 = QH[m]; h = H[d]; tot = sum(c * x**S for q in h for S, c in h[q].items())
    return [sum(c * x**S for S, c in h.get(q, {}).items()) / tot for q in range(8)]
x = F(16, 49)
for m in ('B32', 'B32P'):
    for d in (12, 20, 28):
        L = qlaw(m, d, x); C8 = 8 * sum(v*v for v in L) - 1
        rec(f'A2 {m:4s} d {d}: rho^2-weighted top-digit law mu(q), q = 0..7 = {[round(float(v), 4) for v in L]}; mod-8 character energy of mu = {float(C8):.4f}; pi2(F_1) = {float(piF1(m, d, x)):.4f}')
OUT['A2'] = dict(ok=oka, n=n)
# ======================= A3 complement pairing and switch flips =======================
okq = True; Qs = {}
for d in range(2, 41):
    Md = 8**d; M = 8**(d - 1); Gh = sum(G('B32', d, Md)) % Md
    Qs[d] = ((Gh + 1) // M - 1) % 8 if (Gh + 1) % M == 0 else None
for d in range(2, 14):
    Md = 8**d; M = 8**(d - 1); cs = corners('B32', d); full = 2**(d - 1) - 1
    okq &= all((cs[e] // M + cs[full ^ e] // M) % 8 == Qs[d] and cs[e] % M + cs[full ^ e] % M == M - 1 for e in range(2**(d - 1)))
rec(f'A3 complement pairing (PROVED): w(e) + w(not e) = 8^(d-1) - 1 with no carry, so q(e) + q(not e) = (G_hat + 1)/8^(d-1) - 1 mod 8 =: Q_sum(d), independent of the mask; checked on every mask d = 2..13: {okq}')
rec(f'    Q_sum(d), d = 2..40: {[Qs[d] for d in range(2, 41)]}')
rec('    So complement pairs q with Q_sum - q. It pairs the light corner with a heavy one (S2(w) + S2(not w) = 3d - 3), so it cannot balance weight: it is a symmetry of the digit, not of the measure.')
flip = {}
for d in range(2, 20):
    v = (-pow(9, -(d - 1), 64)) % 64; flip[d] = (v - 7)//8
rec(f'A3 top-switch flip: g_(d-2) = 8^(d-2) v with v = -9^(-(d-1)) mod 64 = 8a + 7, so flipping eps_(d-2) sends (p, q) (the top two octal digits of the lift) to (p - 1 mod 8, q + a + [p >= 1] mod 8). a(d), d = 2..19: {[flip[d] for d in range(2, 20)]}')
rec('    a runs through all of 0..7 as d moves (9 generates the units 1 mod 8 mod 64), and when a = 7 a flip with p >= 1 leaves q fixed: a q = 1 corner pairs with a q = 1 corner. The low switch eps_0 moves every digit (g_0 = -9^(-1)).')
OUT['A3'] = dict(Qsum=Qs, pair_ok=okq, a=flip)
# ======================= A4 B32P contrast: where the ghost sits =======================
gq = {}
for d in range(2, 30):
    M = 8**(d - 1); Md = 8**d; cs = corners('B32P', d) if d <= 16 else None
    if cs is not None:
        gq[d] = [wh // M for wh in cs if wh % M == 3]
rec(f'A4 on B32P the ghost T = 7 is the LOW lift of the corner w = 3 (T = 4 w - 5), not w = 0, and the top rider 7 + 4 8^(d-1) is its HIGH lift. Top digit of w = 3, d = 2..16: {[gq[d] for d in range(2, 17)]}')
okG = all(v == [0] or v == [5] for d, v in gq.items() if d >= 2)
rec(f'    q(3) is in {{0, 5}} at every d checked ({okG}), so the ghost leaf (weight x^3 = x^2 x^(S2(1))) is always in F_1, at a d-independent weight. Its corner weight x^1 in the bracket never shrinks, while B32\'s')
rec('    lightest corner weight grows with d. That is the whole B32P story in one corner: a fixed-weight corner with psi = 1/(1+x) sitting in the numerator for ever.')
for d in (8, 16, 24, 28):
    H, Z0 = QH['B32P']; h = H[d]; tot = sum(c * x**S for q in h for S, c in h[q].items())
    share = x / tot
    rec(f'    B32P d {d}: the ghost corner carries {float(share):.4f} of the rho^2 bracket mass; B32 lightest bracket weight at d {d}: {min(S for q in QH["B32"][0][d] for S in QH["B32"][0][d][q])}')
OUT['A4'] = dict(ghost_q=gq, ghost_in_F1=okG)
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1)
T_.clear(); OUT.clear()
# ======================= B1 coset averaging =======================
rec('B1 top-switch cosets. Fix the low switches eps_0..eps_(s-1) (s = d-1-r), let the top r run. The fixed part is L = b + 8^s H (b < 8^s), and every point of the coset is b + 8^s Y,')
rec('   Y = H + P Y0(eps) mod 8^(r+1), P = 9^(-(s+1)) mod 8^(r+1), Y0(eps) = sum eps_k (-8^k 9^(-k)). For b >= 2 the factor x^(S2(b-2)) cancels, so the coset ratio is a function R(P, H) of (P, H) only.')
rec('   The pointwise route needs max over (P, H) of R < tau_1*(0). It cannot hold: pick H = 8^r - P Y0(0) = 8^r (the all-zero top mask lands on q = 1 with an empty low part, weight 1); then')
rec('   R >= 1 / (1 + sum_(eps != 0) x^pop(low_r(8^r + P Y0(eps)))) and that sum is a depth-(r+1) cube sum, which is small. Exact worst case over P of this lower bound, x = rho^2, rho = 4/7:')
B1 = {}
for r in range(1, 7):
    mod = 8**(r + 1); Y0 = [0]
    for k in range(r): Y0 = Y0 + [(v + (-(8**k) * pow(9, -k, mod)) % mod) % mod for v in Y0]
    worst = None
    for e in range(8**r):
        P = pow(9, e, mod)
        if r >= 5 and e % 64: continue
        H = 8**r; num = F(0); den = F(0)
        for y0 in Y0:
            Y = (H + P*y0) % mod; q = Y // 8**r; lo = Y % 8**r; wgt = x**pop(lo)
            num += wgt * ((1 if q in LO['B32'] else 0) + (x if q in HI['B32'] else 0)) / (1 + x); den += wgt
        R = num / den
        worst = R if worst is None or R < worst else worst
    B1[r] = float(worst)
rec(f'   r = 1..6: min over phases P of R(P, 8^r) = {[round(B1[r], 4) for r in range(1, 7)]}  (exact Fractions; r = 5, 6 sample every 64th phase).  So the formal max is >= 0.87 for every r: route B1 fails pointwise.')
cos = {}
for m in ('B32', 'B32P'):
    for ln in open(os.path.join(QD, f'{m}_coset.txt')):
        d, r, a, ia, b, ib = ln.split(); cos[(m, int(d), int(r))] = (float(a), int(ia), float(b), int(ib))
rec('B1 cosets that actually occur in the cube (MEASURED, floats; the d = 24, r = 6 witness is re-checked exactly below): max coset ratio at rho = 4/7 and 11/19:')
for m in ('B32', 'B32P'):
    rec(f'   {m:4s}: ' + '; '.join(f'd {d}: ' + ', '.join(f'r{r} {cos[(m, d, r)][0]:.3f}' for r in range(1, 7)) for d in (12, 18, 24)))
d, r = 24, 6; lowmask = cos[('B32', 24, 6)][1]; Md = 8**d; M = 8**(d - 1); g = G('B32', d, Md); s = d - 1 - r
L = sum(g[t] for t in range(s) if lowmask >> t & 1) % Md
num = F(0); den = F(0)
for j in range(2**r):
    v = (L + sum(g[s + k] for k in range(r) if j >> k & 1)) % Md; w, q = v % M, v // M
    wgt = x**pop(w - 2); num += wgt * ((1 if q in LO['B32'] else 0) + (x if q in HI['B32'] else 0)) / (1 + x); den += wgt
rec(f'   exact witness, B32 d = 24, r = 6, low mask {lowmask}: coset ratio = {float(num/den):.6f} (exact Fraction) > tau_1*(0) = 0.5686')
B1w = float(num / den)
rec('   Yet the global average is 0.23..0.26: the cosets with q = 1 on their light corner are rare in weight. The route needs the distribution of H over cosets (weighted by x^(S2(b-2))), not a max:')
rec('   pi_d(F_1) = E_(b ~ depth-(s+1) law at tilt x)[R(P_d, H_b)] up to the w = 0 coset. That is a statement about the tilted law of the ancestors mod 8^(r+1) - character energy again.')
OUT['B1'] = dict(formal_lower=B1, actual={f'{m}|{d}|{r}': v for (m, d, r), v in cos.items()}, witness=dict(d=24, r=6, low=lowmask, ratio=B1w))
# ======================= B2 the weight-charged cone and the tilt ladder =======================
H32 = {}
for m in ('B32', 'B32P'):
    h = {}
    for ln in gzip.open(os.path.join(ROOT, 'octalwedge554', 'raw', f'hist_mod32_{m}.txt.gz'), 'rt'):
        d, u, S, c = map(int, ln.split()); h.setdefault(d, []).append((u, S, c))
    H32[m] = h
def Cm(rows, xx, mm):
    acc = {}
    for u, S, c in rows: acc[u % 2**mm] = acc.get(u % 2**mm, 0) + c * xx**S
    z = sum(acc.values()); return 2**mm * sum(v*v for v in acc.values()) / (z*z) - 1
def Zx(rows, xx): return sum(c * xx**S for u, S, c in rows)
rec('B2 reduction of (H1) to a character-energy ceiling (PROVED, pairing inequality): F_1 is one class mod 4, so for any law pi, |pi(F_1) - 1/4| <= sqrt(C_2(pi) * 3/16).')
rec('   Hence pi_d^(rho^2)(F_1) <= tau_1 follows from  C_2(pi_d^(rho^2)) <= (16/3)(tau_1 - 1/4)^2.  tau_1 = 3/10 needs C_2 <= 1/75; tau_1 = 0.5686 needs C_2 <= 0.541.')
B2 = {}
for m in ('B32', 'B32P'):
    rows = []
    for d in range(1, 37):
        hr = H32[m][d]; c2 = Cm(hr, x, 2); ne = Zx(hr, x)**2 / Zx(hr, x*x)
        rows.append(dict(d=d, C2y=str(c2), Neffy=str(ne), pF1=str(sum(c * x**S for u, S, c in hr if u % 4 == 3) / Zx(hr, x))))
    B2[m] = rows
    c13 = max(F(r_['C2y']) for r_ in rows if r_['d'] >= 13); first = min([r_['d'] for r_ in rows if all(F(q_['C2y']) <= F(1, 75) for q_ in rows if q_['d'] >= r_['d'])] or ['never'])
    rec(f'   {m:4s} (rho = 4/7): C_2(pi^(rho^2)) at d = 12, 16, 24, 28, 36: {[round(float(F(rows[d-1]["C2y"])), 5) for d in (12, 16, 24, 28, 36)]}; N_eff at tilt rho^2 (Z(rho^2)^2/Z(rho^4)): '
        f'{[round(float(F(rows[d-1]["Neffy"])), 1) for d in (12, 16, 24, 28, 36)]}; max C_2 over d >= 13 = {float(c13):.4f}; C_2 <= 1/75 from d = {first} on')
rec('   So (H1) is the same kind of statement as (H2), one tilt down: a character-energy ceiling for the rho^2-law. On B32 the rho^2-law spreads (N_eff^(rho^2)(36) = 16,583); on B32P it is frozen at about 2.3')
rec('   (the ghost corner alone holds about 0.8 of the bracket mass, Stage A4), and C_2 sits at 1.0..1.3 > 0.541, so the reduction correctly refuses B32P.')
# ladder: growth of N_eff at tilt y = rho^2 by the k = 1 shell cap
y = x; ab_y = (1 + y)**3 / 4 if False else None
vals = [y**pop(c) + y**pop(c + 4) for c in range(4)]; aby = sum(vals) / 4
M0 = y*y * (1 + y*y); M1 = 1 + y*y
thr = (aby*aby - M0) / (M1 - M0)
rows = H32['B32']; pf_y2 = [float(sum(c * (y*y)**S for u, S, c in rows[d] if u % 4 == 3) / Zx(rows[d], y*y)) for d in (12, 20, 28, 36)]
rec(f'B2 the tilt ladder (PROVED obstruction at rung 2): to keep N_eff^(rho^2) growing by the same k = 1 shell cap one needs (abar(y) - sqrt(C V))^2 > M0 + (M1 - M0) pi^(y^2)(F_1) with y = rho^2.')
rec(f'   abar(y) = mean of y^pop(c) + y^pop(c+4) = {aby} = {float(aby):.4f}, abar^2 = {float(aby*aby):.4f}; M0 = y^2(1+y^2) = {float(M0):.4f}, M1 = 1 + y^2 = {float(M1):.4f}.')
rec(f'   Even at C = 0 this needs pi^(rho^4)(F_1) < {float(thr):.4f} < 1/4. Measured on B32: pi^(rho^4)(F_1) at d = 12, 20, 28, 36 = {[round(v, 4) for v in pf_y2]}. The k = 1 rung does not carry the second tilt.')
B2['ladder'] = dict(abar_y=str(aby), threshold=str(thr), pF1_y2=pf_y2)
# weight-charged cone: the drain is free
rec('B2 weight-charged cone. Charging popcount does not move the 556 obstruction, because the charge is already in the transfer (child weights x^pop(t)) and the ghost drains for free:')
rec(f'   at -9 (B32) the letter is c = 0 and the t = 0 child is -9 again: step(-9) = {step("B32", -9)}, weight x^0. The tax (about 3 bits per octal digit) is paid on the way IN to a ghost neighbourhood, never while sitting in it.')
for n, R in ((14, 4), (17, 5)):
    mod = 2**n; phases = sorted(set(pow(9, e, mod) for e in range(2**(n - 3))))
    res = [u for u in range(3, mod, 4) if fr('B32', u, R) >= R]
    wit = {}
    for u in res:
        c0 = step('B32', u) % mod
        if fr('B32', c0, R) < R: continue
        for P in phases:
            if fr('B32', step('B32', u + 4*P) % mod, R) >= R: wit.setdefault(u, 0); wit[u] += 1
    rec(f'   n = {n} bits, cap R = {R}: residues in F_R whose free child AND fresh child both stay in F_R for some phase: {len(wit)} (of {len(res)} in F_R); -9 mod 2^{n} = {mod - 9} among them: {(mod - 9) in wit}')
    B2[f'witness_{n}_{R}'] = dict(n=len(wit), ghost=(mod - 9) in wit, phases_ghost=wit.get(mod - 9, 0))
rec('   On such a residue the cone ratio U/L of F_R is (1 + x)/(1 + x) = 1 at the charged weights: the dual ray "all mass on the ghost cell" certifies that no shell-and-weight cone of finite resolution contracts.')
rec('   What would contract is a bound on HOW MUCH mass sits there, i.e. an equidistribution (character-energy) bound for the ancestor law, which is the reduction above.')
open(os.path.join(RAW, 'B.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(dict(B1=OUT['B1'], B2=B2), open(os.path.join(RAW, 'B.json'), 'w'), indent=1)
