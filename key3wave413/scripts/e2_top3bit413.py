"""Build 413 E2.
  E2.1  weight-free conditional bound  TV3(nu_n) <= sum_{u_low} mu(u_low) TV(pi(w | u_low), U8),  mu ~ pi_low(u_low) M_k(u_low),
        k = 1..4, n <= 28, exact rationals; ghost-fiber contrast (B32P: u_low = 7, B32: u_low = -5, -9; B52: -5/17, -1/17).
  E2.2  the k-step energy gain kappa(k) = 8 sigma~_1(k)^2 (output 8-bucket collision excess per unit input collision excess at
        resolution 2^(2+3k)); per-class gains 8 sigma~_j^2; slack of the energy chain on the real tree."""
import sys, json, math; sys.dont_write_bytecode = True
import numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import lib413 as L
RAW = '/mnt/project-files/key3wave413/raw'
P0 = json.load(open(f'{RAW}/P0.json')); E1 = json.load(open(f'{RAW}/E1.json'))
MS = ['B32', 'B52', 'B32P']; BAR = {'B32': Fr(1, 18), 'B52': Fr(1, 18), 'B32P': Fr(1, 12)}
log = open(f'{RAW}/E2.txt', 'w'); out = {}
def pr(*a):
    s = ' '.join(str(x) for x in a); print(s); log.write(s + '\n'); log.flush()
for m in MS:
    T = L.Tree(m); out[m] = {'cond': {}, 'ghost': {}}
    pr(f'\n================ {m} ================')
    pr('E2.1  n, TV3(nu_n), conditional bound for k = 1..4  [bound / TV3]')
    X14 = [T.res(n, 14) for n in range(29)]; tv3 = [Fr(x) for x in E1[m]['tv3']]
    gh = {'B32': (-5, -9), 'B32P': (7, -5), 'B52': ('-5/17', '-1/17')}[m]
    for k in range(1, 5):
        K = 2 + 3 * k; N = 1 << K; nl = 1 << (3 * k - 1); rows = []
        for n in range(k - 1, 29):
            d = n - k + 1; h = L.phase(m, d, K)
            v = [0] * N
            for u, a in enumerate(X14[d]): v[u & (N - 1)] += a
            Mlow = [int(x) for x in L.landing(m, k, h, np.arange(nl, dtype=np.int64)).sum(1)]
            num = den = 0
            for ul in range(nl):
                xs = [v[ul + nl * w] for w in range(8)]; X = sum(xs)
                if X == 0: continue
                num += Mlow[ul] * sum(abs(8 * x - X) for x in xs)        # = 16 * M * X * TV(cond)
                den += Mlow[ul] * X
            bnd = Fr(num, 16 * den)
            assert bnd >= tv3[n], (m, k, n)
            rows.append((n, bnd))
        out[m]['cond'][k] = [[n, str(b), float(b), float(tv3[n])] for n, b in rows]
        bar = BAR[m]; good = [n for n, b in rows if b < bar]
        pr(f'  k={k}: bound < bar at {len(good)}/{len(rows)} depths' + (f' (from n={min(good)})' if good else '') + ';  ' +
           ', '.join(f'n={n}: {float(b):.4f} [{float(b / tv3[n]):.1f}x]' for n, b in rows if n in (12, 16, 20, 24, 28)))
    # ghost fibers at n = 28
    for k in range(1, 5):
        K = 2 + 3 * k; N = 1 << K; nl = 1 << (3 * k - 1); d = 28 - k + 1
        v = [0] * N
        for u, a in enumerate(X14[d]): v[u & (N - 1)] += a
        tot = sum(v); gs = L.ghosts(m, 3 * k - 1); info = []
        for g in gs:
            xs = [v[g + nl * w] for w in range(8)]; X = sum(xs)
            info.append({'u_low': g, 'fiber_share': float(Fr(X, tot)), 'uniform_share': 1 / nl, 'w0_share': float(Fr(xs[0], X)) if X else None,
                         'cond_tv': float(Fr(sum(abs(8 * x - X) for x in xs), 16 * X)) if X else None})
        out[m]['ghost'][k] = info
        pr(f'  ghost fibers k={k} (n=28): ' + '; '.join(f'u_low={i["u_low"]}: share {i["fiber_share"]:.4g} (uniform {i["uniform_share"]:.4g}), w=0 holds {i["w0_share"]:.3f}, cond TV {i["cond_tv"]:.3f}' for i in info))
# ---------------------------------------------------------------- E2.2
pr('\nE2.2  energy gain kappa(k) = 8 sigma~_1^2 (worst / best phase) and per-class gains 8 sigma~_j^2 at depth-0 phase')
out['kappa'] = {}
for m in MS:
    ks = []
    for k in range(1, 8):
        rows = P0['gram'][f'{m}_k{k}']
        w = max(8 * max(r['s2_float'].values()) for r in rows); b = min(8 * max(r['s2_float'].values()) for r in rows)
        cls = {int(j): 8 * x for j, x in rows[0]['s2_float'].items()}
        ks.append((k, w, b, cls))
        pr(f'  {m} k={k}: kappa worst {w:.4f}, best {b:.4f};  classes j=1/7: {cls[1]:.4f}, j=2/6: {cls[2]:.4f}, j=3/5: {cls[3]:.4f}, j=4: {cls[4]:.4f}')
    out['kappa'][m] = [[k, w, b, cls] for k, w, b, cls in ks]
pr('\n  energy-chain slack on the tree: kappa(k) C_(2+3k)(n-k+1) / E_out(n), n = 28 (1 = the chain is tight)')
for m in MS:
    Eo = Fr(E1[m]['Eout'][28]); s = []
    for k in range(1, 5):
        K = 2 + 3 * k; C = Fr(E1[m]['C'][str(K)][28 - k + 1]); kap = out['kappa'][m][k - 1][1]
        s.append(kap * float(C) / float(Eo))
    pr(f'  {m}: ' + ', '.join(f'k={k}: {x:.1f}' for k, x in enumerate(s, 1)))
json.dump(out, open(f'{RAW}/E2.json', 'w'), indent=0)
