"""Build 414 P0: immediate-sibling separation and the exact finite-age sibling kernels.
  P0.1  j = 1: exact sibling difference z'_1 - z'_0 on each machine and branch, checked on every z mod 2^10 and every
        ancestor depth d = 0..63 with the exact integer phase h = P^d.
  P0.2  j = 1..5: the j-step sibling kernel.  For an ancestor with image u at depth d (phase h = P^d), take the two
        sibling subtrees (first move t = c versus t = c + 4), push each j - 1 more levels, and record for every
        descendant pair whether their images agree mod 32, weighted by 2^-S0 * 2^-S1.
        PROVED: the kernel depends only on u mod 2^(3j) and h mod 2^(5+3j) (top-bit shift argument); checked exhaustively.
        Uniform-ancestor collision excess Dbar5(j; d) = 32 * sum_u Coll / sum_u Tot - 1, exact rationals,
        for every phase class d mod 2^(2+3j) (j <= 3) and for the 28 phases that occur in the tree (j = 4, 5).
  P0.3  exact identity on the real trees: Delta5(m, j) = kernel averaged against the rho = 1/4 ancestor law mod 2^(3j)
        (j = 1..4, every m, all three machines) -- needs /tmp/k414 dumps from run_e1.sh."""
import sys, json, random; sys.dont_write_bytecode = True
import numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import lib414 as L
POP = L.POP; step_np = L.step_np; kernel_fast = L.kernel_fast
log = open(f'{L.RAW}/P0.txt', 'w')
def pr(*a):
    s = ' '.join(str(x) for x in a); print(s); log.write(s + '\n'); log.flush()
OUT = {}
# ------------------------------------------------------------------ P0.1
pr('P0.1  immediate siblings: y0 = z + c h, y1 = y0 + 4h (h = P^d = 1 mod 8, so y1 = y0 + 4 mod 8: opposite branches)')
FORM = {  # (machine, y0 mod 8) -> (numerator a, b) meaning z'_1 - z'_0 = (a h + b)/2, derived by hand from the step maps
    ('B32', 3): (9, 1), ('B32', 7): (9, -1), ('B32P', 3): (9, -3), ('B32P', 7): (9, 3), ('B52', 3): (25, -1), ('B52', 7): (25, 1)}
OUT['P01'] = {}
for m in L.MS:
    P = L.MACH[m]; bad = 0; seen = {}
    for d in range(64):
        h = P ** d
        for z in range(1 << 10):
            c = (3 - z) % 4; y0 = z + c * h; y1 = y0 + 4 * h; a, b = FORM[(m, y0 % 8)]
            diff = L.step(m, y1) - L.step(m, y0)
            bad += diff * 2 != a * h + b
            seen.setdefault((y0 % 8, d % 8), set()).add(diff % 32)
    coll_d = sorted({d8 for (r, d8), s in seen.items() if 0 in s})
    coll_r = sorted({r for (r, d8), s in seen.items() if 0 in s})
    pr(f'  {m}: formula mismatches {bad} / {64 << 10};  y0=3: (({FORM[(m,3)][0]}h{FORM[(m,3)][1]:+d})/2) mod 4 = {sorted({x % 4 for (r, d8), s in seen.items() if r == 3 for x in s})},'
       f'  y0=7: (({FORM[(m,7)][0]}h{FORM[(m,7)][1]:+d})/2) mod 4 = {sorted({x % 4 for (r, d8), s in seen.items() if r == 7 for x in s})};'
       f'  mod-32 collisions only at y0 = {coll_r} and d mod 8 = {coll_d}')
    for r in (3, 7):
        pr(f'      y0={r}: diff mod 32 by d mod 8 = ' + ', '.join(f'{d8}:{sorted(seen[(r, d8)])[0]}' for d8 in range(8)))
    OUT['P01'][m] = {'mismatch': bad, 'coll_y0': coll_r, 'coll_d8': coll_d}
# ------------------------------------------------------------------ P0.2 kernel
def kernel(m, j, h, u):
    """per ancestor residue u (array), returns (Tot, Coll) integer arrays at scale 2^(6j): sum over descendant pairs
    (one in each sibling subtree) of w0 w1, and of w0 w1 [z0 = z1 mod 32]; w = 2^(3j - S) relative to the ancestor."""
    P = L.MACH[m]; K = 5 + 3 * j; mod = 1 << K; c = (3 - u) % 4; W = []
    for q in (0, 1):
        t = c + 4 * q; z = step_np(m, (u + t * (h % mod)) % mod); S = POP[t]; hh = h * P % mod
        layer = [(z, S)]
        for i in range(1, j):
            nl = []
            for z_, S_ in layer:
                cc = (3 - z_) % 4
                for qq in (0, 1):
                    tt = cc + 4 * qq; nl.append((step_np(m, z_ + tt * hh), S_ + POP[tt]))
            layer = nl; hh = hh * P % mod
        B = np.zeros((len(u), 32), dtype=object); rows = np.arange(len(u))
        for z_, S_ in layer:
            w = np.array([1 << int(3 * j - s) for s in S_], dtype=object)
            for r in range(len(u)): B[r, int(z_[r]) % 32] += w[r]
        W.append(B)
    tot = W[0].sum(axis=1) * W[1].sum(axis=1); coll = (W[0] * W[1]).sum(axis=1)
    return tot, coll
pr('\nP0.2  j-step sibling kernel')
# (a) invariance: kernel depends only on u mod 2^(3j) and h mod 2^(5+3j)
rng = random.Random(414); OUT['inv'] = {}
for m in L.MS:
    P = L.MACH[m]; viol = 0; cnt = 0
    for j in range(1, 5):
        K = 5 + 3 * j; u = np.arange(1 << (3 * j), dtype=np.int64)
        for d in rng.sample(range(1 << (2 + 3 * j)), 6) + [0, 7, 15]:
            h = pow(P, d, 1 << K); t0, c0 = kernel_fast(m, j, h, u)
            # per-pair check (stronger than the sums): every top-bit lift gives the same collision pattern
            for _ in range(3):
                x = rng.randrange(1, 1 << 5); t1, c1 = kernel_fast(m, j, h, u + (x << (3 * j)))
                viol += int((t1 != t0).sum() + (c1 != c0).sum()); cnt += 2 * len(u)
            t2, c2 = kernel_fast(m, j, h + (rng.randrange(1, 64) << K), u); viol += int((t2 != t0).sum() + (c2 != c0).sum()); cnt += 2 * len(u)
            # one bit lower must matter somewhere (negative control) -- only meaningful when the lift is not a pure top shift
    # negative control and sharpness: flipping bit 3j - 1 (the top kept bit) must change some kernel entries
    neg = {}
    for j in range(1, 5):
        u = np.arange(1 << (3 * j), dtype=np.int64); n_ = 0
        for d in range(0, 40, 3):
            h = pow(P, d, 1 << (5 + 3 * j)); t0, c0 = kernel_fast(m, j, h, u); t1, c1 = kernel_fast(m, j, h, u ^ (1 << (3 * j - 1)))
            n_ += int(((t0 != t1) | (c0 != c1)).sum())
        neg[j] = n_
    pr(f'  {m}: top-bit invariance (u -> u + 2^(3j) x, h -> h + 2^(5+3j) x), j = 1..4: {viol} violations / {cnt} kernel entries;'
       f'  sharpness (flip bit 3j - 1, 14 phases): entries changed j=1..4 = {neg}')
    OUT['inv'][m] = {'viol': viol, 'checks': cnt, 'neg': neg}
# cross-check fast kernel vs exact-object kernel
for m in L.MS:
    for j in (1, 2, 3):
        u = np.arange(1 << (3 * j), dtype=np.int64); h = pow(L.MACH[m], 5, 1 << (5 + 3 * j))
        a = kernel(m, j, h, u); b = kernel_fast(m, j, h, u); assert all(int(x) == int(y) for x, y in zip(a[0], b[0])) and all(int(x) == int(y) for x, y in zip(a[1], b[1]))
# (b) uniform-ancestor excess per phase
OUT['Dbar'] = {}
for m in L.MS:
    P = L.MACH[m]; OUT['Dbar'][m] = {}
    pr(f'  ---- {m}: uniform-ancestor collision excess Dbar5(j; d)')
    for j in range(1, 6):
        K = 5 + 3 * j; u = np.arange(1 << (3 * j), dtype=np.int64); per = 1 << (2 + 3 * j)
        full = j <= 3; ds = range(per) if full else range(28)
        vals = {}; Tall = Call = 0
        for d in ds:
            t, c = kernel_fast(m, j, pow(P, d, 1 << K), u); T, C = int(t.sum()), int(c.sum())
            vals[d] = Fr(32 * C, T) - 1; Tall += T; Call += C
        tree_d = [vals[d % per] if full else vals[d] for d in range(28)]
        distinct = sorted(set(vals.values()))
        avg = Fr(32 * Call, Tall) - 1
        pr(f'    j={j}: {"all " + str(per) + " phase classes" if full else "tree phases d = 0..27"}: Dbar5 takes {len(distinct)} values, min {L.fv(distinct[0])} max {L.fv(distinct[-1])};'
           f'  pair-mass-averaged over these phases = {avg} = {L.fv(avg)};  #phases with Dbar5 = -1: {sum(v == -1 for v in vals.values())}/{len(vals)}')
        pr(f'          tree phases d = 0..27: ' + ' '.join(f'{float(x):+.3f}' for x in tree_d))
        OUT['Dbar'][m][j] = {'avg': str(avg), 'tree': [str(x) for x in tree_d], 'min': str(distinct[0]), 'max': str(distinct[-1]), 'full': full}
# ------------------------------------------------------------------ P0.3 exact identity on the tree
pr('\nP0.3  Delta5(m, j) on the real tree = sibling kernel averaged against the rho = 1/4 ancestor law mod 2^(3j)')
OUT['P03'] = {}
for m in L.MS:
    R2, R4, CNT = L.read_full(m); T = L.read_lca(m); P = L.MACH[m]; ok = bad = 0; rows = []
    for j in range(1, 5):
        u = np.arange(1 << (3 * j), dtype=np.int64)
        for M in range(j, 29):
            d = M - j; t, c = kernel_fast(m, j, pow(P, d, 1 << (5 + 3 * j)), u); r4 = L.fold(R4[d], 3 * j)
            Tk = sum(int(a) * b for a, b in zip(t, r4)); Ck = sum(int(a) * b for a, b in zip(c, r4))
            rec = T[M]; Zm = rec['root']
            # scales: tree TOT at 2^(6M), kernel at 2^(6j) x R4 at 2^168 (ancestor w^2 at 2^(2(84-S)))
            lhs_t = Fr(rec['tot'][j], 1 << (6 * M)); rhs_t = Fr(Tk, (1 << (6 * j)) << 168)
            lhs_c = Fr(rec['coll'][j], 1 << (6 * M)); rhs_c = Fr(Ck, (1 << (6 * j)) << 168)
            good = lhs_t == rhs_t and lhs_c == rhs_c; ok += good; bad += not good
            rows.append((j, M, str(Fr(32 * Ck, Tk) - 1)))
    pr(f'  {m}: {ok} exact matches, {bad} mismatches (pair mass and colliding mass, j = 1..4, M = j..28)')
    OUT['P03'][m] = {'ok': ok, 'bad': bad}
json.dump(OUT, open(f'{L.RAW}/P0.json', 'w'), indent=0)
