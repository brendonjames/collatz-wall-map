"""Build 369 P0.2: exact V_m (m = 8..16) at its maximizing beta, and where the mass sits.
For m = 2j (and m = 2j+1 with j = floor(m/2)), group A in C_m by its base a = A mod 3^j in C_j and by the ridge depth of the base,
d(a) = v_3(beta^2 - 4 a^4) capped at m - j  (= depth of mu_a = beta a^-2 against +-2).  Report the share of V_m in each depth shell,
the number of bases in each shell, and the mean fiber factor per base relative to the ridge fiber T_n(2)."""
import sys, json, numpy as np
sys.path.insert(0, '/mnt/project-files/thetacouple369/scripts')
from lib339 import Cset, Gabs, Vexact
def v3cap(x, cap):
    v = 0
    while v < cap and x % 3 == 0: x //= 3; v += 1
    return v
out = []
for m in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    V, beta, _ = Vexact(m); M = 3**m; j = m // 2; n = m - j
    C = Cset(m); inv = np.array([pow(int(A), -1, M) for A in C], dtype=object)
    g = Gabs(np.array([(beta * x) % M for x in inv], dtype=np.float64), m)
    base = [int(A) % 3**j for A in C]
    shells = {}
    for A, gv, a in zip(C, g, base):
        d = v3cap(beta * beta - 4 * pow(a, 4), n)
        s = shells.setdefault(d, [0.0, set()]); s[0] += gv; s[1].add(a)
    # ridge root a_* mod 3^n (unique a = 1 mod 3 with a^4 = beta^2/4), and whether it is a {0,1}-digit class
    Mn = 3**n; t = beta * beta * pow(4, -1, Mn) % Mn
    roots = [a for a in range(1, Mn, 3) if pow(a, 4, Mn) == t]
    inC = [a for a in roots if a in set(int(x) for x in Cset(n))]
    row = dict(m=m, V=V, rate=V**(1 / m), per_trit=(V**(1 / m) / 4)**0.5, beta=beta, j=j, n=n, ridge_root=roots, ridge_root_in_C=inC,
               shells={d: dict(share=s[0] / V, nbases=len(s[1]), mass=s[0]) for d, s in sorted(shells.items())})
    print(json.dumps(row), flush=True); out.append(row)
json.dump(out, open(f'/mnt/project-files/thetacouple369/raw/P0_2_shells_{sys.argv[1]}_{sys.argv[2]}.json', 'w'), indent=1)
