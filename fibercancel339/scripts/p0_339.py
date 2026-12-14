"""Build 339 P0.
P0.1 (a) audit of Build 301's L^2 pool: Z_m(r) = sum over ALL residues u mod 3^m (incl. non-units), Z_m(2) = 6^m.
     (b) the coset-fiber identity, exact on random (m, r, alpha):
         sum_{b0 in U_r} sum_{t < 3^(m-r)} |G_m(alpha (b0 + 3^r t))|^2 = 3^(m-r) sum_{w in D_(m-r)} sum_{u_top, v_top in D_r} W_r(u_top - v_top)
                                                                    = 6^(m-r) sum_{b0 in U_r} |G_r(alpha b0)|^2,
         U_r = {A^-1 mod 3^r : A in C_r}, W_r(D) = sum_{b0 in U_r} e(alpha b0 D / 3^r), G_n(x) = sum_{u in D_n} e(x u/3^n).
         Also: sum_{A in C_m} |G_m(alpha A^-1)|^2 <= LHS.
P0.2 gamma_r = sup_alpha sum_{b in U_r}|G_r(alpha b)|^2 / (unit-group energy 2*6^(r-1)), and / 6^r (301's all-residue pool);
     lambda_max of the 2^r x 2^r matrix [W_r(u - v)] vs the same matrix over all units, r = 1..8."""
import sys, random, math, itertools
import numpy as np
sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib339 import *
out = open('/mnt/project-files/fibercancel339/raw/P0.txt', 'w')
def say(s=''): print(s, flush=True); out.write(s + '\n')
def Gc(x, n):  # complex G_n(x) for integer array x
    u = Dset(n); return np.exp(2j * np.pi * (np.outer(np.asarray(x) % 3**n, u) % 3**n) / 3**n).sum(axis=1)
say('# Build 339 P0'); say()
say('## P0.1(a) Build 301 L^2 pool audit')
for m in range(1, 9):
    g2 = np.abs(Gc(np.arange(3**m), m))**2; un = np.arange(3**m) % 3 != 0
    say(f'  m = {m}: Z_m(2) over all 3^m residues = {g2.sum():.4f} (6^m = {6**m});  units only = {g2[un].sum():.4f} (2*6^(m-1) = {2*6**(m-1)});  '
        f'class u = 1 mod 3 = {g2[np.arange(3**m) % 3 == 1].sum():.4f} (6^(m-1) = {6**(m-1)})')
say('  postnikov301.py Hsup/Z_m: w = np.arange(3**n) -> 301 sums over ALL 3^m residues, the 6^m pool (3^m points), not 2*3^(m-1) or 3^(m-1).')
say('  The bottom-16 exact constant (301 E3.6, V_16) already restricted to the Cantor-inverse classes; that only changed the constant (1.294 -> 0.2425).')
say()
say('## P0.1(b) coset-fiber identity')
random.seed(3391); fails = 0; worst = 0; dom = 0
for trial in range(200):
    m = random.randint(2, 8); r = random.randint(1, m - 1); M = 3**m
    al = random.randrange(1, M)
    while al % 3 == 0: al = random.randrange(1, M)
    Ur = sorted({pow(int(A), -1, 3**r) for A in Cset(r)})
    pts = np.array([(b0 + 3**r * t) for b0 in Ur for t in range(3**(m - r))])
    lhs = (np.abs(Gc(al * pts % M, m))**2).sum()
    # explicit w-sum of the W_r matrix
    ut = Dset(r); W = lambda D: np.exp(2j * np.pi * (al * np.outer(Ur, D) % 3**r) / 3**r).sum(axis=0)
    Dm = (ut[:, None] - ut[None, :]).ravel()
    mid = 3**(m - r) * 2**(m - r) * W(Dm).sum().real
    rhs = 6**(m - r) * (np.abs(Gc(al * np.array(Ur) % 3**r, r))**2).sum()
    cant = (np.abs(Gc(al * np.array([pow(int(A), -1, M) for A in Cset(m)]) % M, m))**2).sum()
    err = max(abs(lhs - mid), abs(lhs - rhs)) / lhs; worst = max(worst, err)
    if err > 1e-9: fails += 1
    if cant > lhs * (1 + 1e-12): dom += 1
say(f'  200 random (m <= 8, r < m, unit alpha): identity failures {fails}, max rel. error {worst:.1e}; Cantor sum > coset-fiber sum: {dom} times')
say('  The w-dependence: in |G_m|^2 the pair (u, v) enters through u - v = 3^(m-r)(u_top - v_top) once the t-sum forces equal bottom trits,')
say('  so the shared bottom w cancels EXACTLY as an integer; the w * t cross term lives inside G_m, not in |G_m|^2. Each w-block is identical.')
say()
say('## P0.2 gamma_r and lambda_max (sup over all units alpha mod 3^r)')
say('  r | |U_r| | gamma_r vs unit group 2*6^(r-1) | vs 301 pool 6^r | argmax alpha | sup lambda_max(U_r) | lambda_max(all units) | ratio')
for r in range(1, 9):
    Ur = np.array(sorted({pow(int(A), -1, 3**r) for A in Cset(r)})); M = 3**r
    best = (0, None); lmax = 0
    ut = Dset(r)
    alphas = [a for a in range(1, M) if a % 3]
    for al in alphas:
        e = (np.abs(Gc(al * Ur % M, r))**2).sum()
        if e > best[0]: best = (e, al)
    for al in (alphas if r <= 6 else alphas[::max(1, len(alphas) // 400)] + [best[1]]):
        Phi = np.exp(2j * np.pi * (np.outer(ut, al * Ur) % M) / M)
        lm = np.linalg.svd(Phi, compute_uv=False)[0]**2
        lmax = max(lmax, lm)
    units = np.array([c for c in range(1, M) if c % 3])
    Pa = np.exp(2j * np.pi * (np.outer(ut, units) % M) / M); lall = np.linalg.svd(Pa, compute_uv=False)[0]**2
    tag = '' if r <= 6 else ' (lambda sampled on 400 alphas + argmax)'
    say(f'  {r} | {len(Ur):4d} | {best[0] / (2 * 6**(r - 1)):.5f} | {best[0] / 6**r:.5f} | {best[1]} | {lmax:.4f} | {lall:.4f} | {lmax / lall:.4f}{tag}')
say('  gamma_r < 1 for every r >= 2 (and = 1/2 at r = 1 vs the unit group): the coset projection always gains, but by a factor that depends')
say('  only on r. It is a CONSTANT. See E1 for why it cannot move the rate, and what does.')
