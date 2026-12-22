# Build 568 analysis (exact integers / Fractions): reads the merged depth-D tables written by tree568 merge (raw/tree_<M>_D<D>.txt.gz),
# checks them against drainbridge553's exhaustive d <= 36 counts, and computes Z_d(x), the paid injection I_e(x; F_R) and R_max(e),
# the k = 2 profile-cell certificate (injectionbound514's delta* radius) at rho = 4/7 and 11/19, and the two-scalar hypotheses
# (H1') C_2(pi^(rho^2)) <= 1/75 and (H2') Omega_2(d) <= C* N_eff(16) (6/5)^(d - 16) - 3 of agebound558, at every d = 16..D.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B deepdrain568/scripts/p568.py   -> raw/A.txt, raw/A.json
import os, json, gzip, glob
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
def load(m):
    fs = sorted(glob.glob(os.path.join(RAW, f'tree_{m}_D*.txt.gz')))
    if not fs: return None
    fn = fs[-1]; C = {}; I = {}; H = {}; head = None; minz = {}
    for ln in gzip.open(fn, 'rt'):
        p = ln.split()
        if p[0] == 'MACHINE': head = ln.strip()
        elif p[0] == 'C': C[(int(p[1]), int(p[2]), int(p[3]))] = int(p[4])
        elif p[0] == 'I': I[(int(p[1]), int(p[2]), int(p[3]))] = int(p[4])
        elif p[0] == 'H': H[(int(p[1]), int(p[2]), int(p[3]))] = int(p[4])
        elif p[0] == 'MINZ': minz[(int(p[1]), int(p[2]))] = (int(p[3], 16) << 64) | int(p[4], 16)
    D = int(head.split()[3]); return dict(C=C, I=I, H=H, D=D, head=head, minz=minz, fn=os.path.basename(fn))
TR = json.load(open(os.path.join(ROOT, 'bootstrap556', 'raw', 'traj.json')))
CSTAR = F(12016698667, 625000000000)
STEP = {'B32': (9, 5, 9), 'B32P': (9, 5, -7)}
def tables(m, k, h):
    a, e3, e7 = STEP[m]; memo = {}
    def sub(u, h, kk):
        if kk == 0: return [1]
        msk = (1 << (3*kk - 1)) - 1; u &= msk; h &= msk; key = (u, h, kk)
        if key in memo: return memo[key]
        c = (3 - (u & 3)) & 3; out = [0]*(3*kk + 1)
        for t in (c, c + 4):
            y = (u + t*h) & msk; nxt = ((a*y + (e3 if y & 7 == 3 else e7)) % (1 << 64)) >> 3
            ch = sub(nxt, h*a, kk - 1); pc = bin(t).count('1')
            for i, v in enumerate(ch): out[pc + i] += v
        memo[key] = out; return out
    n = 1 << (3*k - 1); return [sub(u, h, k) for u in range(n)]
pe = lambda poly, r: sum(c * r**i for i, c in enumerate(poly))
for m in ('B32', 'B32P'):
    T = load(m)
    if T is None: rec(f'{m}: no merged table yet'); continue
    C, I, H, D = T['C'], T['I'], T['H'], T['D']; R = {}
    rec(f'=== {m}: {T["fn"]}: {T["head"]}')
    # 1. sanity: 2^d nodes per depth, and d <= 36 rows equal 553's exhaustive counts
    okn = all(sum(v for (d, r, s), v in C.items() if d == dd) == 2**dd for dd in range(D + 1))
    old = {}
    for ln in gzip.open(os.path.join(ROOT, 'drainbridge553', 'raw', f'counts_{m}.txt.gz'), 'rt'):
        p = ln.split()
        if len(p) != 5 or not p[0].isdigit(): continue
        d, r, s, c, i = map(int, p); old[(d, r, s)] = (c, i)
    dmax_old = max(k[0] for k in old); dd_cmp = min(D, dmax_old)
    mine = {k: (C.get(k, 0), I.get(k, 0)) for k in set(C) | set(I) if k[0] <= dd_cmp}
    ok553 = {k: v for k, v in old.items() if k[0] <= dd_cmp and v != (0, 0)} == {k: v for k, v in mine.items() if v != (0, 0)}
    rec(f'  depth d has exactly 2^d nodes for d = 0..{D}: {okn};  rows d <= {dd_cmp} equal drainbridge553 counts_{m} exactly: {ok553}')
    R['sanity'] = dict(pow2=okn, match553=ok553, dcmp=dd_cmp)
    # 2. Z_d(x) and R_max
    x = F(16, 49)
    for d in range(max(0, D - 2), D + 1):
        Zp = {}
        for (dd, r, s), v in C.items():
            if dd == d: Zp[s] = Zp.get(s, 0) + v
        Rm = max((r for (dd, r, s), v in I.items() if dd == d and v), default=None)
        Zx = sum(v * x**s for s, v in Zp.items())
        rec(f'  d = {d}: Z_d(x) has S in [{min(Zp)}, {max(Zp)}], Z_d(16/49) = {float(Zx):.6e};  R_max(d) (largest free run of a paid node) = {Rm}')
        R.setdefault('Rmax', {})[d] = Rm; R.setdefault('Zmin', {})[d] = min(Zp)
    # 3. profile certificate and the two-scalar hypotheses, d = 16..D
    rows = []
    for rn, rho in (('4/7', F(4, 7)), ('11/19', F(11, 19))):
        for d in range(16, D + 1):
            k = 2; n = 32; h = pow(9, d, n); polys = tables(m, k, h)
            Mr = [pe(p, rho) for p in polys]; Mr2 = [pe(p, rho*rho) for p in polys]
            order = sorted(range(n), key=lambda u: Mr2[u]); q8 = [0]*n
            for pos, u in enumerate(order): q8[u] = pos * 8 // n
            aB = [min(Mr[u] for u in range(n) if q8[u] == b) for b in range(8)]; bB = [max(Mr2[u] for u in range(n) if q8[u] == b) for b in range(8)]
            abar, bbar = sum(aB) / 8, sum(bB) / 8; Da, Db = max(aB) - min(aB), max(bB) - min(bB)
            lr = [F(0)]*n; lr2 = [F(0)]*n
            for (dd, u, s), v in H.items():
                if dd == d: lr[u] += v * rho**s; lr2[u] += v * rho**(2*s)
            Z1, Z2 = sum(lr), sum(lr2); nu = [v / Z1 for v in lr]; nu2 = [v / Z2 for v in lr2]
            cB = [sum(nu[u] for u in range(n) if q8[u] == b) for b in range(8)]; cB2 = [sum(nu2[u] for u in range(n) if q8[u] == b) for b in range(8)]
            tv = sum(abs(c - F(1, 8)) for c in cB) / 2; tv2 = sum(abs(c - F(1, 8)) for c in cB2) / 2; t = max(tv, tv2)
            within = (t * Da <= abar) and (abar - t*Da)**2 >= bbar + t*Db
            cert = sum(c*a for c, a in zip(cB, aB))**2 > sum(c*b for c, b in zip(cB2, bB))
            row = dict(rho=rn, d=d, tv=str(t), within=within, cert=cert)
            if rn == '4/7':
                m4 = [F(0)]*4; m4x = [F(0)]*4
                for u in range(n): m4[u % 4] += lr[u]; m4x[u % 4] += lr2[u]
                C2 = 4*sum((v/Z1)**2 for v in m4) - 1; C2x = 4*sum((v/Z2)**2 for v in m4x) - 1
                Neff = Z1*Z1 / Z2; Om2 = C2*Neff - 3
                row.update(C2=str(C2), C2x=str(C2x), Neff=str(Neff), Om2=str(Om2))
            rows.append(row)
    Ne16 = F([r for r in rows if r['rho'] == '4/7' and r['d'] == 16][0]['Neff'])
    Ne16_traj = F(TR[f'{m}|4/7'][15]['Neff']) if f'{m}|4/7' in TR else None
    for r in rows:
        if r['rho'] == '4/7':
            r['H1'] = F(r['C2x']) <= F(1, 75)
            r['allow'] = str(CSTAR * Ne16 * F(6, 5)**(r['d'] - 16) - 3); r['H2'] = F(r['Om2']) <= F(r['allow'])
    R['rows'] = rows; R['Neff16'] = str(Ne16); R['Neff16_traj_match'] = (Ne16 == Ne16_traj)
    rec(f'  N_eff(16) at rho = 4/7 from this tree = bootstrap556 traj value: {Ne16 == Ne16_traj}')
    for rn in ('4/7', '11/19'):
        rr = [r for r in rows if r['rho'] == rn]
        rec(f'  profile radius rho = {rn}: inside delta* at {sum(r["within"] for r in rr)}/{len(rr)} depths, certificate inequality at {sum(r["cert"] for r in rr)}/{len(rr)}; max(TV, TV2) by d: '
            + ' '.join(f'{r["d"]}:{float(F(r["tv"])):.3f}' for r in rr))
    rr = [r for r in rows if r['rho'] == '4/7']
    rec(f'  (H1\') C_2(pi^(rho^2)) <= 1/75 at {sum(r["H1"] for r in rr)}/{len(rr)} depths; values: ' + ' '.join(f'{r["d"]}:{float(F(r["C2x"])):.5f}' for r in rr))
    rec(f'  (H2\') Omega_2 <= C* N_eff(16) (6/5)^(d-16) - 3 at {sum(r["H2"] for r in rr)}/{len(rr)} depths; (d, Omega_2, allowance) at the last 3: '
        + '; '.join(f'({r["d"]}, {float(F(r["Om2"])):.3f}, {float(F(r["allow"])):.3e})' for r in rr[-3:]))
    OUT[m] = R
json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1, default=str)
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n')
