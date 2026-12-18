"""Build 458 P0: the cohort law.
  (1) The ceiling is an eigenvalue: power iteration of the two-branch ridge operator
        L h(x) = |2cos(pi x/3)| h(x/3) + |2cos(pi (x-2)/3)| h((x-2)/3)   on [-1, 0]
      plus a cell-rigorous bracket  min Lg/g <= lambda <= max Lg/g  for a positive piecewise-linear g.
  (2) The cohort identity: for a deep-ridge class beta = -2 rho^2 (rho a {0,1}-digit number mod 3^m), the exact-depth-d
      cohort mass, when 2d >= m, is  P_d(rho) * Hhalf_{m-d}(theta_d)  with P_d = prod_{t<=d} |2cos(pi x_d / 3^t)|
      (x_d = -2 rho mod 3^d, the pin) and Hhalf a half ridge fiber (one branch of L^n 1).  Checked against brute force.
  (3) Decay mass(d+1)/mass(d) for beta = -1/2 up to m = 20 (brute force) and m = 44 (identity), and for 10 random
      deep-ridge classes (l(beta) = m = 18) against  pin_(d+1)/lambda.
  usage: p0_458.py OUT"""
import sys, math, random, json
sys.dont_write_bytecode = True
import numpy as np
o = open(sys.argv[1], 'w')
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
# ---------- (1) eigenvalue
w('== P0.1 the ceiling as the top eigenvalue of the two-branch ridge operator')
def power(K):
    x = np.linspace(-1, 0, K + 1); w1 = np.abs(2 * np.cos(np.pi * x / 3)); w2 = np.abs(2 * np.cos(np.pi * (x - 2) / 3))
    h = np.ones_like(x); lam = 0
    for it in range(400):
        Lh = w1 * np.interp(x / 3, x, h) + w2 * np.interp((x - 2) / 3, x, h); ln = Lh.max() / h.max(); h = Lh / Lh.max()
        if abs(ln - lam) < 1e-15: break
        lam = ln
    return ln, x, h, it
lams = []
for K in (2000, 8000, 32000, 128000):
    ln, x, h, it = power(K); lams.append(ln)
    w(f'   K = {K:6d} grid nodes: lambda = {ln:.13f}  ({it} iterations)  argmax h = {x[np.argmax(h)]:+.6f}  min h / max h = {h.min():.10f}')
rich = lams[-1] + (lams[-1] - lams[-2]) / 15
w(f'   Richardson (error ~ K^-2): lambda = {rich:.12f};  build 426 ceiling constant 3.18809263  -> per trit sqrt(lambda/4) = {math.sqrt(rich / 4):.9f}')
# rigorous bracket: g piecewise linear on the K-grid (the K = 128000 eigenvector), cells [x_i, x_i+1]
def bracket(x, g):
    K = len(x) - 1; a = x[:-1]; b = x[1:]
    def cmax(lo, hi, f):  # max of |2cos(pi u)| for u in [lo, hi] (span < 1): peaks at integers
        va = np.abs(2 * np.cos(np.pi * lo)); vb = np.abs(2 * np.cos(np.pi * hi)); v = np.maximum(va, vb)
        has = np.floor(hi) > np.floor(lo); return np.where(has, 2.0, v) if f else np.where(has | (np.ceil(lo) == lo), 2.0, v)
    def cmin(lo, hi):     # min of |2cos(pi u)|: zero at half-integers
        va = np.abs(2 * np.cos(np.pi * lo)); vb = np.abs(2 * np.cos(np.pi * hi)); v = np.minimum(va, vb)
        has = np.floor(hi - 0.5) > np.floor(lo - 0.5); return np.where(has, 0.0, v)
    def gmax(lo, hi):     # max of piecewise-linear g over [lo, hi] (inside [-1,0])
        i0 = np.clip(np.searchsorted(x, lo, 'right') - 1, 0, K - 1); i1 = np.clip(np.searchsorted(x, hi, 'left'), 1, K)
        gl = np.interp(lo, x, g); gh = np.interp(hi, x, g)
        # nodes strictly inside: use a sparse-table-free approach: the interval spans at most a few nodes (width/3)
        m = np.maximum(gl, gh)
        for s in range(0, 3):
            j = np.clip(i0 + 1 + s, 0, K); inside = (x[j] > lo) & (x[j] < hi); m = np.where(inside, np.maximum(m, g[j]), m)
        return m
    def gmin(lo, hi):
        i0 = np.clip(np.searchsorted(x, lo, 'right') - 1, 0, K - 1)
        gl = np.interp(lo, x, g); gh = np.interp(hi, x, g); m = np.minimum(gl, gh)
        for s in range(0, 3):
            j = np.clip(i0 + 1 + s, 0, K); inside = (x[j] > lo) & (x[j] < hi); m = np.where(inside, np.minimum(m, g[j]), m)
        return m
    up = (cmax(a / 3, b / 3, 1) * gmax(a / 3, b / 3) + cmax((a - 2) / 3, (b - 2) / 3, 1) * gmax((a - 2) / 3, (b - 2) / 3)) / np.minimum(g[:-1], g[1:])
    lo = (cmin(a / 3, b / 3) * gmin(a / 3, b / 3) + cmin((a - 2) / 3, (b - 2) / 3) * gmin((a - 2) / 3, (b - 2) / 3)) / np.maximum(g[:-1], g[1:])
    return lo.min() * (1 - 1e-12), up.max() * (1 + 1e-12)
ln, x, h, _ = power(128000)
lo, up = bracket(x, h)
w(f'   cell-rigorous bracket with the K = 128000 eigenvector as test function: {lo:.9f} <= lambda <= {up:.9f}')
w('   (positive operator: Lg <= c g on [-1,0] gives L^n 1 <= c^n max g / min g, and Lg >= c\' g the reverse; [-1,0] is mapped into itself by both branches)')
w(f'   eigenfunction: max at x = -1/2 (the ridge peak), min/max = {h.min() / h.max():.6f}; values h(-1/3)/h(-1/2) = {np.interp(-1/3, x, h) / h.max():.6f}, h(-5/6)/h(-1/2) = {np.interp(-5/6, x, h) / h.max():.6f}')
HX, HH = x, h / h.max()
# ---------- (2) cohort identity
def Gm(xs, m):  # exact-reduced prod_{t=1..m} |2cos(pi x / 3^t)| for integer x (numpy int64 array)
    p = np.ones(len(xs)); P = 1
    for t in range(1, m + 1):
        P *= 3; p *= np.abs(2 * np.cos(np.pi * (xs % (2 * P)) / P))
    return p
def bases(m):  # C_m: trit 0 = 1, others in {0,1}
    a = np.array([1], dtype=np.int64)
    for i in range(1, m): a = np.concatenate([a, a + 3 ** i])
    return a
def depth_vs(a, rho, m):  # number of opening trits where a agrees with rho (both {0,1}-digit)
    d = np.zeros(len(a), dtype=np.int64); alive = np.ones(len(a), bool); y = a.copy(); r = rho
    for t in range(m):
        same = alive & (y % 3 == r % 3); d += same; alive = same; y //= 3; r //= 3
    return d
def masses(rho, m):
    M = 3 ** m; beta = (-2 * rho * rho) % M; A = bases(m)
    xs = np.array([beta * pow(int(v), -1, M) % M for v in A], dtype=np.int64)
    g = Gm(xs, m); dep = depth_vs(A, rho, m)
    return {d: float(g[dep == d].sum()) for d in range(1, m + 1)}, beta
def half(theta, n):  # sum over e_1..e_(n-1) of G_n(theta + 2 sum e_i 3^i)   (theta real)
    sh = np.array([0.0])
    for i in range(1, n): sh = np.concatenate([sh, sh + 2 * 3 ** i])
    v = theta + sh; p = np.ones(len(v)); P = 1
    for t in range(1, n + 1):
        P *= 3; p *= np.abs(2 * np.cos(np.pi * np.mod(v, 2 * P) / P))
    return float(p.sum())
def predict(rho, m, d):
    M = 3 ** m; xd = (-2 * rho) % 3 ** d; Pd = 1.0
    for t in range(1, d + 1): Pd *= abs(2 * math.cos(math.pi * (xd % (2 * 3 ** t)) / 3 ** t))
    rl = rho % 3 ** d; rh = (rho // 3 ** d) % 3 ** (m - d); rd = rh % 3
    num = (-2 * rl - 4 * 3 ** d * rh) % M          # x = -2 rho + 2 3^d (a_high - rho_high) to first order
    theta = num / 3 ** d + 2 * (1 - rd)            # the forced trit d of a (differs from rho's)
    return Pd * half(theta, m - d)
w()
w('== P0.2 the cohort identity (PROVED for 2d >= m; checked against brute force)')
w('   a in the exact-depth-d cohort: a = rho_low + 3^d a_high, trit d of a != trit d of rho.  x = beta/a = -2 rho^2/a')
w('   = -2 rho + 2 3^d (a_high - rho_high) + O(3^(2d)), so for 2d >= m the cohort is ONE translate of a half ridge fiber:')
w('   the first d factors are pinned (x = -2 rho mod 3^d), the rest is sum_e G_(m-d)(theta_d + 2 sum_(i>=1) e_i 3^i).')
worst = 0; nchk = 0
rng = random.Random(458)
def rand_rho(m):
    return 1 + sum(rng.randint(0, 1) * 3 ** i for i in range(1, m))
for m in range(8, 17, 2):
    for rho in [(3 ** m - 1) // 2] + [rand_rho(m) for _ in range(3)]:
        ms, _ = masses(rho, m)
        for d in range((m + 1) // 2, m):
            pr = predict(rho, m, d); ex = ms[d]; nchk += 1
            if ex > 0: worst = max(worst, abs(pr - ex) / ex)
w(f'   {nchk} (m, rho, d) cells, m = 8..16, rho in {{all-ones, 3 random}}, d >= m/2: max relative error {worst:.2e}')
# ---------- (3) decay
w()
w('== P0.3 decay on beta = -1/2: brute force m = 20, identity m = 44')
STAR = rich
rho20 = (3 ** 20 - 1) // 2; ms20, _ = masses(rho20, 20)
w('   m = 20 brute force: ' + ', '.join(f'd{d}->{d + 1}: {ms20[d + 1] / ms20[d]:.5f}' for d in range(6, 19)))
w(f'   2/lambda = {2 / STAR:.6f}')
m = 44; rho44 = (3 ** m - 1) // 2
pm = {d: predict(rho44, m, d) for d in range(22, 44)}
w('   m = 44 identity:    ' + ', '.join(f'd{d}->{d + 1}: {pm[d + 1] / pm[d]:.6f}' for d in range(22, 43)))
w('   reading: n = m - d - 1 free trits remain; the ratio is 2cos(pi/3^(d+1)) * Hhalf_(n-1)/Hhalf_n -> 2/lambda as n grows,')
w('   and it sags at the far end (n small) exactly where 426 saw 0.6247, 0.6168, 0.586.')
# convergence of the half-fiber growth in n at theta = 1 (the all-ones cohort)
w('   half fiber at theta -> 1:  Hhalf_(n+1)/Hhalf_n for n = 2..22: ' + ', '.join(f'{half(1.0, n + 1) / half(1.0, n):.6f}' for n in range(2, 23)))
# ---------- other deep-ridge classes
w()
w('== P0.4 ten other deep-ridge classes (rho a random {0,1}-digit number mod 3^18, beta = -2 rho^2, so l(beta) = 18 >= 14)')
w('   prediction for 2d >= m: exact (identity).  Long-run law: mass(d+1)/mass(d) ~ pin_(d+1) / lambda, pin = |2cos(2 pi u_d)|,')
w('   u_d = (rho mod 3^(d+1))/3^(d+1) (a {0,1}-digit ternary fraction, so u in [0,1/6] U [1/3,1/2] and pin in [1, 2]).')
res = {}
m = 18
for k in range(10):
    rho = rand_rho(m); ms, beta = masses(rho, m)
    rows = []; ok = True
    for d in range(6, 16):
        r = ms[d + 1] / ms[d] if ms[d] > 0 else float('nan')
        u = (rho % 3 ** (d + 1)) / 3 ** (d + 1); pin = abs(2 * math.cos(2 * math.pi * u))
        rows.append((d, r, pin / STAR, pin))
    gm_r = math.exp(sum(math.log(r) for _, r, _, _ in rows if r > 0) / len(rows)); gm_p = math.exp(sum(math.log(p) for *_, p in rows) / len(rows))
    tr = ''.join(str((rho // 3 ** i) % 3) for i in range(m))[::-1]
    w(f'   rho = {tr}_3 (beta = {beta}):')
    w('      d->d+1 : ' + '  '.join(f'{d}:{r:.4f}/{p:.4f}' for d, r, p, _ in rows) + '   (measured / pin/lambda)')
    w(f'      geometric mean over d = 6..15: measured {gm_r:.4f}, pin/lambda {gm_p / STAR:.4f}  (pin geomean {gm_p:.4f}; all-ones would be 2)')
    res[tr] = dict(rows=rows, gm_meas=gm_r, gm_pred=gm_p / STAR)
json.dump(dict(lambda_=rich, bracket=[lo, up], classes=res), open(sys.argv[1].replace('.txt', '.json'), 'w'), indent=1)
o.close()
# ---------- (5) long-run slope via the identity (appended; reopens OUT in append mode)
o = open(sys.argv[1], 'a')
w()
w('== P0.5 long-run law via the identity at m = 44 (d = 22..36, so n = m - d >= 8 stays asymptotic): mass(d) = P_d(rho) * Hhalf_(m-d)(theta_d)')
w('   Hhalf_n ~ lambda^n * hhat(theta), so log mass(36) - log mass(22) = sum log pin - 14 log lambda + [log hhat(theta_36) - log hhat(theta_22)]')
rng2 = random.Random(4580)
for k in range(10):
    m = 44; rho = 1 + sum(rng2.randint(0, 1) * 3 ** i for i in range(1, m))
    pm = {d: predict(rho, m, d) for d in (22, 36)}
    lp = sum(math.log(abs(2 * math.cos(2 * math.pi * (rho % 3 ** (d + 1)) / 3 ** (d + 1)))) for d in range(22, 36))
    meas = (math.log(pm[36]) - math.log(pm[22])) / 14; pred = lp / 14 - math.log(STAR)
    w(f'   class {k}: mean log-decay per depth measured {meas:+.4f} (x{math.exp(meas):.4f}), pin-law {pred:+.4f} (x{math.exp(pred):.4f}), gap {meas - pred:+.4f}')
# pin geometric mean over the {0,1}-digit (Cantor-type) distribution
U = np.zeros(200000); r3 = np.random.default_rng(458)
for i in range(1, 40): U += r3.integers(0, 2, 200000) / 3.0 ** i
pg = float(np.exp(np.mean(np.log(np.abs(2 * np.cos(2 * np.pi * U))))))
w(f'   typical pin geometric mean (u with random {{0,1}} ternary digits, 2e5 samples): {pg:.4f}  -> typical decay {pg / STAR:.4f} per depth; all-ones: 2/lambda = {2 / STAR:.4f} (the slowest possible)')
o.close()
