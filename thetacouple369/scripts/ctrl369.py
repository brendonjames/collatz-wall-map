"""Build 369 controls.
C1 flat-phase fiber: mu = 0 (non-unit) gives T_n = 4^n at theta = 0 (rate 1.000).  The class lemma needs mu_a = beta a^-2 to be a unit.
C2 base-4 commensurable: |M_s^(4)| = 1 at the 2-adic resonant alpha (rate 1.000); in base 4 the 'ridge root' construction fails because
   x -> x^4 is not injective on the odd residues mod 4^r (it is 2-to-1 or worse), so the class split has nothing to stand on.
C3 class-chain soundness at m = 16: exact V^L_16 by class vs the chain bound T8cap * V^L_8 (the step must hold on real data).
C4 depth lemma on data: for random beta, every base a in C_j has ridge depth <= ell(beta) (0 violations)."""
import sys, json, random, itertools, numpy as np
sys.path.insert(0, '/mnt/project-files/thetacouple369/scripts')
from lib339 import Cset, Vexact, powtable, Gabs
out = open('/mnt/project-files/thetacouple369/raw/CTRL369.txt', 'w')
def say(s=''): print(s, flush=True); out.write(s + '\n')
def fib(n, mu, th, base=3):
    D = np.zeros(1, dtype=np.int64)
    for i in range(n): D = np.concatenate([D, D + base**i])
    x = th - mu * D.astype(np.float64); p = np.ones(len(D))
    for s in range(1, n + 1): p *= np.abs(2 * np.cos(np.pi * x / base**s))
    return p.sum()
say('C1 flat-phase fiber (mu = 0)')
for n in (4, 6, 8): say(f'  n = {n}: T(mu=0, theta=0) = {fib(n, 0, 0.0):.1f} = 4^n = {4**n} -> rate 1.000 per trit')
say('C2 base-4 commensurable')
for s in (4, 6, 8, 10):
    C = 1 + 4 * np.array([sum(e * 4**i for i, e in enumerate(b)) for b in itertools.product((0, 1), repeat=s - 1)], dtype=np.int64)
    al = 2**(2 * s - 1); v = abs(np.exp(2j * np.pi * ((al * C) % 4**s) / 4**s).sum()) / 2**(s - 1)
    say(f'  s = {s}: |M_s^(4)| at alpha = 2^(2s-1) = {v:.6f} (rate 1.000)')
for r in (2, 3, 4):
    M = 4**r; odd = [x for x in range(1, M, 2)]; img = {}
    for x in odd: img.setdefault(pow(x, 4, M), []).append(x)
    say(f'  base 4, r = {r}: x -> x^4 on odd residues mod 4^r has {len(img)} values for {len(odd)} inputs (max fiber {max(len(v) for v in img.values())}): no unique ridge root')
R = 8; Cs = {r: set(int(x) for x in Cset(r)) for r in range(1, R + 1)}
def ell(beta):
    e = 1
    for r in range(2, R + 1):
        Mr = 3**r; t = beta * beta * pow(4, -1, Mr) % Mr; a = pow(t, pow(4, -1, 3**(r - 1)), Mr)
        if a in Cs[r]: e = r
        else: break
    return e
say('C4 depth lemma on data (j = 10, 300 random units beta mod 3^10)')
viol = 0; random.seed(369); Cj = [int(a) for a in Cset(10)]
for _ in range(300):
    b = random.randrange(1, 3**10)
    if b % 3 == 0: continue
    e = ell(b % 3**8)
    for a in Cj:
        x = (b * b - 4 * a**4) % 3**8; d = 0
        while d < 8 and x % 3 == 0: x //= 3; d += 1
        if d > e: viol += 1
say(f'  violations of depth(a) <= ell(beta): {viol}')
say('C3 chain step on exact data, m = 16')
T8 = {}
for line in open('/mnt/project-files/thetacouple369/raw/T8_dump_N64.txt'):
    mu, bb = line.split(); T8[int(mu)] = float(bb); T8[3**8 - int(mu)] = float(bb)
def depth(mu):
    x = (mu * mu - 4) % 3**8; v = 0
    while v < 8 and x % 3 == 0: x //= 3; v += 1
    return v
Td = {}
for mu, bb in T8.items(): Td[depth(mu)] = max(Td.get(depth(mu), 0), bb)
tab = np.zeros(3**8, dtype=np.int64)
for b in range(1, 3**8):
    if b % 3: tab[b] = ell(b)
base = json.load(open('/mnt/project-files/thetacouple369/raw/E1_class_chain.json'))['base']
m = 16; _, _, V = Vexact(m); pw = powtable(2, 3**m, 2 * 3**(m - 1)); cl = tab[pw % 3**8]
for g, L in (('ell=1', 1), ('ell<=6', 6), ('ell<=7', 7)):
    exact = float(V[cl <= L].max()) if g != 'ell=1' else float(V[cl == 1].max())
    bound = max(Td[d] for d in Td if d <= L) * base[g]['8']['V']
    say(f'  {g}: exact V_16 = {exact:.1f}  <=  chain bound T8cap * V_8 = {bound:.1f}: {exact <= bound}  (ratio {exact/bound:.4f})')
exact8 = float(V[cl >= 8].max()); say(f'  ell>=8: exact V_16 = {exact8:.1f}; share of all-beta max = {exact8 / float(V.max()):.4f}')
