"""Build 545 E2: chain458.py copied (read-only inputs from overlap458/raw and fibercancel339/raw; outputs to rung3aclose545/raw), with the
GLOBAL section extended by the now-complete all-d cap (see the block at the end).
Original 458 docstring follows.
Build 458 E1 (chain426.py with the caps file switched to 458's raw/E1_caps_best.txt: 426 caps for d <= 11, ladder458 caps for d = 12..19; output raw/E1_chain.txt/json). Build 403 E2: the depth-split chain.  Bases of a fixed beta are split by EXACT ridge depth d(a) (frozen under lifting, P0.2b).
Group d <= 7 chains with 8-trit fibers (cap T_8[<=7], 369).  Group d (8 <= d <= L) chains with (d+1)-trit fibers, where every
mu_a is one of the 4 classes +-2 + 3^d{1,2} mod 3^(d+1), so its cap is T_(d+1)[exact d] (raw/E1_depth_exact.txt).
For beta with ell(beta) = L there is no base of depth > L, so V_m(beta) <= sum of the group bounds."""
import sys, os, math, json, random
sys.path.insert(0, '/mnt/project-files/thetaridge403/scripts'); sys.dont_write_bytecode = True
from lib403 import *
R = '/mnt/project-files/overlap458/raw/'; R339 = '/mnt/project-files/fibercancel339/raw/'; OUTD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw') + '/'
out = open(OUTD + 'E2_chain.txt', 'w')
def say(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n')
# 339's rigorous T's and exact V's -> B_m (339's own recursion, re-run here)
T = {}
for line in open(R339 + 'E1_Tn_rigorous.txt'):
    w = line.split(); T[int(w[1])] = float(w[7])
w = open(R339 + 'E1_T10_N256.txt').readline().split(); T[10] = float(w[7])
memo = {}
def Tb(n):
    if n == 0: return 1.0
    if n in memo: return memo[n]
    best = T.get(n, math.inf)
    for a in range(1, n):
        if a in T: best = min(best, T[a] * Tb(n - a))
    memo[n] = best; return best
V = {int(k): v for k, v in json.load(open(R339 + 'E1_certify.json'))['V'].items()}   # already x(1+1e-7)
B = dict(V)
for m in range(16, 401): B[m] = min(B[j] * Tb(m - j) for j in range((m + 1) // 2, m))
TAU339 = T[10]**0.1; STAR = 3.18809263
say(f'339 chain re-run: tau = {TAU339:.8f}, per trit {math.sqrt(TAU339/4):.6f}; B_15 = {B[15]:.2f}')
# group caps
caps = {'<=7': (8, 10421.944016 * 1.0)}           # 369 E1.1 (rigorous, all mu of depth <= 7 mod 3^8)
cur = None
for line in open(R + 'E1_caps_best.txt'):
    if line.startswith('# d'):
        w = line.split(); cur = (int(w[2]), int(w[4])); continue
    if line.startswith('DONE') or not line.strip(): continue
    w = line.split(); mu, bd = int(w[0]), float(w[1]); d, n = cur
    if d >= 8 and mu != 2:
        caps[d] = (n, max(caps.get(d, (n, 0))[1], bd))
ridge = {}
cur = None
for line in open(R + 'E1_caps_best.txt'):
    if line.startswith('# d'): w = line.split(); cur = (int(w[2]), int(w[4])); continue
    w = line.split()
    if len(w) >= 2 and w[0] == '2': ridge[cur[1]] = float(w[1])
say('One-trit-past-the-ridge caps (rigorous cells, N = 256 for n <= 10, 128 for n = 11, 12):')
say('   d   n   T_n[exact d]     ridge T_n(2)   ratio    T^(1/n)    per trit    vs 3.18809')
cur = None; rows = []
for line in open(R + 'E1_caps_best.txt'):
    if line.startswith('# d'): w = line.split(); cur = (int(w[2]), int(w[4])); vals = []; continue
for d in range(2, 13):
    pass
blocks = {}
for line in open(R + 'E1_caps_best.txt'):
    if line.startswith('# d'): w = line.split(); cur = (int(w[2]), int(w[4])); blocks[cur] = []; continue
    w = line.split()
    if len(w) >= 2 and cur: blocks[cur].append((int(w[0]), float(w[1])))
for (d, n), L in sorted(blocks.items()):
    off = [b for mu, b in L if mu != 2]
    if len(off) < 2: continue
    c = max(off); rg = ridge.get(n); t = c**(1 / n)
    say(f'  {d:2d}  {n:2d}  {c:14.4f}  {rg if rg else float("nan"):14.4f}   {c/rg if rg else float("nan"):.4f}   {t:.6f}   {math.sqrt(t/4):.6f}   {"below" if t < STAR else "ABOVE"}')
    rows.append(dict(d=d, n=n, cap=c, ridge=rg, tau=t))
taus = {g: c**(1 / n) for g, (n, c) in caps.items()}
def gconst(g):
    """group d >= 8 is born at level d+1 as at most 2 bases (a = rho_d mod 3^d, trit d != that of rho_(d+1)), mass <= 2*2^(d+1);
    before its first full step it is bounded by min(B_j, 2^(d+2) * Tb(j-d-1)) (one chain step of length j-d-1 <= d+1)."""
    n, c = caps[g]; t = c**(1 / n)
    if g == '<=7': return max(B[j] / t**j for j in range(n, 2 * n)), t, n
    d = g
    return max(min(B[j], 2.0**(d + 2) * Tb(j - d - 1)) / t**j for j in range(n, 2 * n)), t, n
say('Group constants C_g = max_{j in [n,2n)} W_j / tau_g^j, W_j = B_j (339 bound, exact V_j for j <= 15) for d <= 7, min(B_j, 2^(d+2) Tb(j-d-1)) for a depth-d group (born from <= 2 bases):')
G = {}
for g in caps:
    C, t, n = gconst(g); G[g] = (C, t, n)
    say(f'  group {str(g):4s}: fiber n = {n:2d}, tau = {t:.6f} (per trit {math.sqrt(t/4):.6f}), C = {C:.4e}')
Ls = sorted(k for k in caps if k != '<=7')
theorem = {}
for Lmax in Ls:
    groups = ['<=7'] + [d for d in Ls if d <= Lmax]
    tmax = max(G[g][1] for g in groups)
    def bound(m):
        if m <= Lmax: return B[m]
        s = 0.0
        for g in groups:
            C, t, n = G[g]
            s += min(B[m], C * t**m) if m >= n else B[m]
        return min(B[m] * len(groups), s)
    Ctot = max(bound(m) / tmax**m for m in range(1, 401))
    tail = max(bound(m) / tmax**m for m in range(300, 401))
    theorem[Lmax] = dict(tau=tmax, per_trit=math.sqrt(tmax / 4), C=Ctot)
    say(f'THEOREM (ell(beta) <= {Lmax}): V_m(beta) <= {Ctot:.4e} * {tmax:.6f}^m for all m, so M_s(h) <= {2*Ctot:.4e} * {tmax/4:.6f}^floor(s/2): per trit {math.sqrt(tmax/4):.6f}  (tail ratio check m in [300,400]: {tail:.3e})')
# share of beta covered
for Lmax in Ls:
    say(f'  ell(beta) >= {Lmax+1} (not covered by the L = {Lmax} theorem): 2^{Lmax+1} classes of beta mod 3^{Lmax+1} = {2**(Lmax+1)/(2*3**Lmax)*100:.4f}% of all units')
# one-step soundness on data: group d=8, n=9, per beta: W_(j+9) <= cap * W_j
random.seed(4032); cls = [b for b in range(1, 3**8) if b % 3 and inC(rho(b, 8), 8)]
worst = 0; checks = 0
for _ in range(12):
    j = random.choice((9, 10)); n = 9; m = j + n; M = 3**m
    b = random.choice(cls); Bt = b + random.randrange(3**(m - 8)) * 3**8
    grp = [int(a) for a in Cset(j) if depth(Bt, int(a), j) == 8]
    if not grp: continue
    Wj = sum(Gabs(np.array([Bt * pow(a, -1, 3**j) % 3**j]), j)[0] for a in grp)
    Wm = 0.0
    for a in grp:
        xs = np.array([Bt * pow(a + 3**j * int(A), -1, M) % M for A in Dset(n)], dtype=np.int64)
        Wm += Gabs(xs, m).sum()
    r = Wm / (caps[8][1] * Wj); worst = max(worst, r); checks += 1
say(f'Soundness on data (group d = 8, one 9-trit step, exact sums, {checks} random beta): max W_(j+9)/(cap*W_j) = {worst:.4f}  (must be <= 1)')
json.dump(dict(rows=rows, groups={str(k): v for k, v in G.items()}, theorem=theorem), open(OUTD + 'E2_chain_458part.json', 'w'), indent=1)
# GLOBAL (every primitive h, every beta): groups d <= L0 as above + the deep tail d >= L0+1, which is the subtree of ONE base at level L0+1.
# Log domain (no overflow).  lB = log B_m by 339's recursion, lt = log tail by the same caps from the single base.
L0 = max(Ls); groups = ['<=7'] + Ls; MM = 2000
lT = {n: math.log(Tb(n)) for n in range(1, 40)}
lB = {m: math.log(B[m]) for m in range(1, 401)}
for m in range(401, MM + 1): lB[m] = min(lB[j] + lT[m - j] for j in range(max((m + 1) // 2, m - 39), m))
lt = {L0 + 1: (L0 + 1) * math.log(2)}
for m in range(L0 + 2, MM + 1):
    lt[m] = min([lB[m]] + [lt[j] + lT[m - j] for j in range(max((m + 1) // 2, L0 + 1, m - 39), m)])
def lse(xs):
    M = max(xs); return M + math.log(sum(math.exp(x - M) for x in xs))
say(f'GLOBAL bound (every primitive h): V_m <= sum_(groups d <= {L0}) C_d tau_d^m + tail_m; tail = subtree of the single depth >= {L0+1} base (mass <= 2^{L0+1} at level {L0+1}), chained with 339 caps.')
glob = {}
for m in range(2 * L0 + 2, MM + 1):
    parts = [min(lB[m], math.log(G[k][0]) + m * math.log(G[k][1])) for k in groups] + [lt[m]]
    g = min(lse(parts), lB[m]); glob[m] = (g, lt[m])
for m in (40, 50, 100, 200, 300, 500, 1000, 2000):
    g, tl = glob[m]
    say(f'  m = {m:4d}: new global bound / 339 bound = {math.exp(g - lB[m]):.3e}   (deep-tail share of the new bound {math.exp(tl - g):.3f})')
say('  asymptotically the rate is still the 339 rate 0.897791 (carried by the deep tail alone); what moved is the constant.')

# ======================= Build 545 extension: every depth group d >= L0 + 1 now has a cap =======================
# For every d >= 10, every u and every theta in the period, F_(d+1)(theta; u) <= KAPALL * lam_+^(d+1), from four certified pieces:
#   window [-1, 0]                         488 (d >= 7)   0.970415
#   translates window + 3^d Z (both kinds)  488 (d >= 7)   0.970415 / 0.820941
#   theta mod 3^9 off the window            529 (d >= 9)   0.922337
#   the lattice [-1, 0] + 3^9 Z, the rest   545 E1 (d >= 10) kappa_lat (raw/E1_lattice_k9.json)
# so T_(d+1)[exact d] <= KAPALL lam_+^(d+1) and every group d >= 19 chains at tau_d = (KAPALL lam_+^(d+1))^(1/(d+1)) < lam_+.
# Global bound:  V_m <= sum_(d+1 <= m) C_d tau_d^m + 2^m  (the not-yet-split ridge base at level m has mass <= 2^m, 458's tail input)
#                    <= (sum_all C_d + 1) lam_+^m.
# C_d for d >= 19 is computed exactly as gconst() does (W_j = min(B_j, 2^(d+2) Tb(j-d-1)), j in [d+1, 2d+2)) for d <= DMAX, and bounded
# analytically beyond:  Tb(t) <= A tau339^t  (A = max_(t < 20) Tb(t)/tau339^t; Tb(t) <= T_10 Tb(t-10) and T_10 = tau339^10),
# tau_d^j >= lam_+^j KAPALL^2 (j < 2(d+1)), so C_d <= 4 A / (KAPALL^2 lam_+) * q^d with q = 2 tau339 / lam_+^2 < 1.
E545 = json.load(open(OUTD + 'E1_lattice_k9.json'))
LAMP = 3.188113720 * (1 + 1e-9)     # 488's certified lam_+ (rounded up)
KAPLAT = E545['kap']; KAPALL = max(0.970415, 0.820941, 0.922337, KAPLAT)
assert KAPALL < 1
say('')
say('=== Build 545: the all-d cap ===')
say(f'pieces: window 0.970415 (488), translates 0.970415/0.820941 (488), off-lattice 0.922337 (529), lattice sliver {KAPLAT:.6f} (545 E1)  ->  T_(d+1)[exact d] <= {KAPALL:.6f} lam_+^(d+1) for every d >= 10')
for g_ in Ls:
    assert G[g_][1] < LAMP, g_
DMAX = 400
Cd = {}
for d in range(L0 + 1, DMAX + 1):
    n = d + 1; tau = (KAPALL * LAMP ** n) ** (1 / n)
    lC = max(min(math.log(B[j]) if j in B else math.inf, (d + 2) * math.log(2) + math.log(Tb(j - d - 1))) - j * math.log(tau) for j in range(n, 2 * n))
    Cd[d] = math.exp(lC)
TAUB = T[10] ** 0.1
Aconst = max(Tb(t) / TAUB ** t for t in range(0, 20))
q = 2 * TAUB / LAMP ** 2
tail_after = 4 * Aconst / (KAPALL ** 2 * LAMP) * q ** (DMAX + 1) / (1 - q)
for d in (L0 + 1, L0 + 2, 30, 50, 100, 200, 400):
    say(f'  group d = {d:3d}: tau_d = {(KAPALL * LAMP ** (d + 1)) ** (1 / (d + 1)):.7f}, C_d = {Cd[d]:.4e}   (analytic C_d bound {4 * Aconst / (KAPALL ** 2 * LAMP) * q ** d:.4e})')
assert all(Cd[d] <= 4 * Aconst / (KAPALL ** 2 * LAMP) * q ** d * (1 + 1e-9) for d in Cd)
Cfin = sum(G[g_][0] for g_ in groups); Cdeep = sum(Cd.values()) + tail_after
Ctot = Cfin + Cdeep + 1.0
say(f'  A = {Aconst:.4f}, q = 2 tau339/lam_+^2 = {q:.4f} < 1; sum_(d <= {L0}) C_d = {Cfin:.4e}; sum_(d = {L0+1}..{DMAX}) C_d = {sum(Cd.values()):.4e}; analytic tail d > {DMAX}: {tail_after:.2e}')
say(f'THEOREM (every primitive h, no ell(beta) cutoff): V_m <= {Ctot:.4f} * lam_+^m for all m, lam_+ = 3.188113720, so M_s(h) <= {2 * Ctot:.4f} * (lam_+/4)^floor(s/2): per trit sqrt(lam_+/4) = {math.sqrt(LAMP / 4):.7f}  (339: {math.sqrt(TAU339/4):.6f})')
# numeric sanity of the same bound against 339's B_m on m <= 2000 (log domain)
chk = max(math.log(min(math.exp(min(700, lB[m])), 1e300)) - (math.log(Ctot) + m * math.log(LAMP)) for m in range(1, 60))
say(f'  sanity: at small m the 339 bound B_m is the tighter one; max_(m < 60) log(B_m / (C lam^m)) = {chk:.3f}; the new bound overtakes B_m for good once m >= {next(m for m in range(1, MM) if all(lB[mm] > math.log(Ctot) + mm * math.log(LAMP) for mm in range(m, MM)))}')
json.dump(dict(KAPLAT=KAPLAT, KAPALL=KAPALL, LAMP=LAMP, Ctot=Ctot, Cfin=Cfin, Cdeep=Cdeep, A=Aconst, q=q, per_trit=math.sqrt(LAMP / 4), per_trit_339=math.sqrt(TAU339 / 4),
               theorem458={str(k_): v for k_, v in theorem.items()}), open(OUTD + 'E2_chain.json', 'w'), indent=1)
