"""Build 369 E1 (quadratic fiber test, MEASURED float scan).  At m = 3k (base a in C_k, top A' in D_2k):
   beta A^-1 = beta a^-1 - 3^k mu A' + 3^2k nu A'^2  (mod 3^3k),  mu = beta a^-2, nu = beta a^-3 = mu a^-1.
So the 2k-trit fiber is f(theta) = prod_{s=1..2k} |2cos(pi (theta - mu A' + 3^k nu A'^2)/3^s)|.
Q_2k(mu, nu) := sup_theta sum_{A' in D_2k} f.  Compare with the linear fiber T_2k(mu) (nu = 0).  On the ridge mu = 2 the base fixes
nu = 2 a^-1 mod 3^k (a in C_k); we scan those, and also all units nu.  Grid: theta = i/N over one period 3^2k (non-rigorous scan)."""
import sys, json, itertools, numpy as np
sys.path.insert(0, '/mnt/project-files/thetacouple369/scripts')
from lib339 import Dset, Cset
def scan(k, mu, nu, N):
    n = 2 * k; P = 3**n; D = Dset(n)
    sh = (mu * D - 3**k * nu * D * D) % P          # theta - sh is the argument (integers, exact mod P)
    th = np.arange(P * N) / N
    tot = np.zeros(P * N)
    for x in sh:
        arg = th - x; p = np.ones_like(arg)
        for s in range(1, n + 1): p *= np.abs(2 * np.cos(np.pi * arg / 3**s))
        tot += p
    i = int(np.argmax(tot)); return float(tot[i]), i / N
out = []
for k in (2, 3, 4):
    N = 64 if k < 4 else 16
    lin, thl = scan(k, 2, 0, N)
    ridge_nus = sorted(set((2 * pow(int(a), -1, 3**k)) % 3**k for a in Cset(k)))
    rq = [(scan(k, 2, nu, N), nu) for nu in ridge_nus]
    best = max(rq)
    allnu = [(scan(k, 2, nu, N), nu) for nu in range(1, 3**k) if nu % 3] if k < 4 else []
    row = dict(k=k, n=2 * k, linear_T_mu2=lin, linear_rate=lin**(1 / (2 * k)), ridge_nu_values=ridge_nus,
               quad_ridge_best=best[0][0], quad_ridge_best_nu=best[1], quad_ridge_rate=best[0][0]**(1 / (2 * k)),
               quad_ridge_all={nu: v[0] for v, nu in rq},
               quad_allnu_best=max(allnu)[0][0] if allnu else None, quad_allnu_rate=(max(allnu)[0][0]**(1 / (2 * k)) if allnu else None))
    print(json.dumps(row), flush=True); out.append(row)
json.dump(out, open('/mnt/project-files/thetacouple369/raw/E1_quadratic_scan.json', 'w'), indent=1)
