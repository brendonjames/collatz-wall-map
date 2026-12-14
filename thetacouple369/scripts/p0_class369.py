"""Build 369 P0.2b: split the exact V_m(beta) over ALL units beta by the {0,1}-digit depth of beta's ridge root.
ridge root rho_r(beta) = the unique a = 1 mod 3 (mod 3^r) with a^4 = beta^2/4 (a -> a^4 is a bijection on the 1-mod-3 units, PROVED).
ell(beta) = largest r <= R such that rho_r(beta) mod 3^r is in C_r (always >= 1).  A base a in C_j can have ridge depth >= r only if
a = rho_r mod 3^r, so ell caps the depth of every base.  Reports max_beta V_m over each ell class.  usage: p0_class369.py m_lo m_hi R"""
import sys, json, numpy as np
sys.path.insert(0, '/mnt/project-files/thetacouple369/scripts')
from lib339 import Cset, Vexact, powtable
lo, hi, R = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
Cs = {r: set(int(x) for x in Cset(r)) for r in range(1, R + 1)}
def ell(beta, R):
    e = 1
    for r in range(2, R + 1):
        Mr = 3**r; t = beta * beta * pow(4, -1, Mr) % Mr
        # unique fourth root = 1 mod 3: exponent inverse of 4 modulo the order 3^(r-1) of the 1-mod-3 group
        a = pow(t, pow(4, -1, 3**(r - 1)), Mr)
        assert pow(a, 4, Mr) == t and a % 3 == 1
        if a in Cs[r]: e = r
        else: break
    return e
rows = []
for m in range(lo, hi + 1):
    _, _, V = Vexact(m); M = 3**m; phi = 2 * 3**(m - 1)
    pw = powtable(2, M, phi)
    RR = min(R, m)
    Mr = 3**RR; cls = {}
    # ell depends only on beta mod 3^RR: tabulate over residues then map
    table = {}
    for b in range(1, Mr):
        if b % 3: table[b] = ell(b, RR)
    best = {}
    for k in range(phi):
        e = table[int(pw[k]) % Mr]; v = float(V[k])
        if v > best.get(e, (0, 0))[0]: best[e] = (v, int(pw[k]))
    tot = max(b[0] for b in best.values())
    row = dict(m=m, R=RR, V=tot, classes={e: dict(V=b[0], beta=b[1], ratio=b[0] / tot, rate=b[0]**(1 / m), per_trit=(b[0]**(1 / m) / 4)**0.5) for e, b in sorted(best.items())})
    print(json.dumps(row), flush=True); rows.append(row)
json.dump(rows, open(f'/mnt/project-files/thetacouple369/raw/P0_2_classes_{lo}_{hi}_R{R}.json', 'w'), indent=1)
