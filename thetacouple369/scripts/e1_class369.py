"""Build 369 E1: rigorous class-split chain.
For each unit beta let ell(beta) (<= 8) be the {0,1}-digit depth of its ridge root (see p0_class369.py).  Lemma (PROVED): every base a in C_j
(j >= 8) has ridge depth d(a) = min(8, v_3(beta^2 - 4a^4)) <= ell(beta), and depth is exactly the depth of mu_a = beta a^-2 mod 3^8 against
+-2.  Hence for beta in a class with ell <= L:   V_(j+8)(beta) <= T8[<=L] * V_j(beta mod 3^j),  T8[<=L] = max over mu of depth <= L of the
rigorous cell bound T_8(mu) (raw dump, N = 64).  ell depends only on beta mod 3^8, so the class is inherited by beta mod 3^j for j >= 8:
   V^L_(m) <= T8[<=L] * V^L_(m-8)   (m >= 16),   V^L_m = max over beta in the class.
Base values V^L_m for m = 8..15 are exact (transform in discrete-log coordinates, re-summed directly at each class argmax, margin 1e-7).
Constant C_L = max_{8<=m<=23} B_m / tau_L^m with tau_L = T8[<=L]^(1/8); for m >= 24, B_m/tau^m <= B_(m-8)/tau^(m-8).
Then for every s >= 16 and every primitive h whose beta lies in the class:  M_s(h) <= 2 V^L_m / 4^m <= 2 C_L (tau_L/4)^floor(s/2)."""
import sys, json, math, numpy as np
sys.path.insert(0, '/mnt/project-files/thetacouple369/scripts')
from lib339 import Cset, Vexact, powtable, Gabs
R = 8
T8 = {}
for line in open('/mnt/project-files/thetacouple369/raw/T8_dump_N64.txt'):
    mu, b = line.split(); mu = int(mu); T8[mu] = float(b); T8[3**8 - mu] = float(b)
def depth(mu):
    x = (mu * mu - 4) % 3**8; v = 0
    while v < 8 and x % 3 == 0: x //= 3; v += 1
    return v
Td = {}
for mu, b in T8.items():
    d = depth(mu); Td[d] = max(Td.get(d, 0), b)
Cs = {r: set(int(x) for x in Cset(r)) for r in range(1, R + 1)}
def ell(beta):
    e = 1
    for r in range(2, R + 1):
        Mr = 3**r; t = beta * beta * pow(4, -1, Mr) % Mr; a = pow(t, pow(4, -1, 3**(r - 1)), Mr)
        if a in Cs[r]: e = r
        else: break
    return e
table = {b: ell(b) for b in range(1, 3**8) if b % 3}
groups = {'ell=1': lambda e: e == 1, 'ell<=6': lambda e: e <= 6, 'ell<=7': lambda e: e <= 7, 'ell>=8': lambda e: e >= 8}
caps = {'ell=1': 1, 'ell<=6': 6, 'ell<=7': 7}
base = {g: {} for g in groups}
for m in range(8, int(sys.argv[1]) + 1):
    _, _, V = Vexact(m); M = 3**m; phi = 2 * 3**(m - 1); pw = powtable(2, M, phi)
    cl = np.array([table[int(x) % 3**8] for x in pw])
    for g, f in groups.items():
        mask = np.array([f(e) for e in range(9)])[cl]
        k = int(np.argmax(np.where(mask, V, -1))); beta = int(pw[k])
        direct = float(Gabs(beta * np.array([pow(int(A), -1, M) for A in Cset(m)], dtype=np.float64) % M, m).sum())
        base[g][m] = dict(V=direct * (1 + 1e-7), beta=beta, fft=float(V[k]))
    print(m, {g: round(base[g][m]['V'], 3) for g in groups}, flush=True)
out = dict(T8_by_depth={d: Td[d] for d in sorted(Td)}, base=base, theorems={})
mmax = int(sys.argv[1])
for g, L in caps.items():
    TL = max(Td[d] for d in Td if d <= L); tau = TL**(1 / 8)
    B = dict((m, base[g][m]['V']) for m in range(8, mmax + 1))
    for m in range(mmax + 1, 24): B[m] = min(B[m - 8] * TL, *(B[j] * Td_full for j in [] for Td_full in []))  if False else B[m - 8] * TL
    C = max(B[m] / tau**m for m in range(8, 24))
    out['theorems'][g] = dict(T8_cap=TL, tau=tau, per_trit=math.sqrt(tau / 4), C=C, two_C=2 * C,
                             statement=f'M_s(h) <= {2*C:.4f} * {tau/4:.6f}^floor(s/2) for every s >= 16 and every primitive h with beta(h) in class {g}')
    print(g, out['theorems'][g], flush=True)
json.dump(out, open('/mnt/project-files/thetacouple369/raw/E1_class_chain.json', 'w'), indent=1)
