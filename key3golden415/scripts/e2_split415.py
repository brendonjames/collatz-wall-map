"""Build 415 E2: the top-down collision recursion P(v) = a^2 P(L) + (1-a)^2 P(R), a = Z_L/(Z_L+Z_R), P = 1/N_eff of the subtree.
Reads raw/alpha_<MACH>.txt (tree415.c, doubles), re-derives the argmax split exactly (Fractions) at depths 14..27 by walking the
argmax node's subtree, checks the recursion identity exactly on small trees, and builds the node-uniform certificate
1/N_eff(root) <= prod_d max_v q(a_v), q(a) = a^2 + (1-a)^2."""
import sys, json, math; sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import lib415 as L
from fractions import Fraction as Fr
log = open(f'{L.RAW}/E2.txt', 'w')
def pr(*a):
    s = ' '.join(str(x) for x in a); print(s); log.write(s + '\n'); log.flush()
RH = [Fr(1, 2), Fr(4, 7), Fr(9, 16), Fr(11, 19)]
def read(m):
    root, D = {}, {}
    for line in open(f'{L.RAW}/alpha_{m}.txt'):
        p = line.split()
        if p[0] == 'ROOT': root[int(p[1])] = (float(p[4]), float(p[6]))
        else: D[(int(p[1]), int(p[2]))] = dict(amax=float(p[4]), qmean=float(p[6]), pmax=float(p[8]), az=int(p[10]), aS=int(p[12]))
    return root, D
def sub(m, d, z, rho, M=28):
    """exact (Z, Z2) of the subtree of the depth-d node with image z (z only needs to be right mod 2^(3(M-d)+3))."""
    P = L.MACH[m]
    if d == M: return Fr(1), Fr(1)
    c = (3 - z) % 4; out = []
    for t in (c, c + 4):
        Zs, Z2s = sub(m, d + 1, L.step(m, z + t * P ** d), rho, M); w = rho ** L.pop(t); out.append((w * Zs, w * w * Z2s))
    return out[0][0] + out[1][0], out[0][1] + out[1][1]
def split(m, d, z, rho, M=28):
    P = L.MACH[m]; c = (3 - z) % 4; parts = []
    for t in (c, c + 4):
        Zs, _ = sub(m, d + 1, L.step(m, z + t * P ** d), rho, M); parts.append(rho ** L.pop(t) * Zs)
    a = parts[0] / (parts[0] + parts[1]); return max(a, 1 - a)
# ---------------------------------------------------------------- identity check (exact, small horizons)
pr('E2.1  identity: for every internal node v, P(v) = a^2 P(L) + (1-a)^2 P(R) with P = sum w^2/(sum w)^2 and a = Z_L/(Z_L+Z_R).')
pr('      Proof: sum w^2 over v\'s leaves splits as (L part) + (R part); divide by (Z_L+Z_R)^2 and write each part as Z_side^2 P(side). QED.')
nchk = 0
for m in L.MS:
    for M in (6, 8):
        def walk(d, z, rho):
            global nchk
            if d == M: return Fr(1), Fr(1)
            c = (3 - z) % 4; ch = []
            for t in (c, c + 4):
                Zs, Z2s = walk(d + 1, L.step(m, z + t * L.MACH[m] ** d), rho); w = rho ** L.pop(t); ch.append((w * Zs, w * w * Z2s, Z2s / Zs ** 2))
            Zv, Z2v = ch[0][0] + ch[1][0], ch[0][1] + ch[1][1]; a = ch[0][0] / Zv
            assert Z2v / Zv ** 2 == a * a * ch[0][2] + (1 - a) ** 2 * ch[1][2]; nchk += 1
            return Zv, Z2v
        for rho in RH: walk(0, 0, rho)
pr(f'  exact Fraction check at every internal node, horizons 6 and 8, four tilts, three machines: {nchk} nodes, 0 failures')
OUT = {}
for m in L.MS:
    root, D = read(m); OUT[m] = {}
    pr(f'\n================ {m} ================')
    for ri, rho in enumerate(RH):
        Zr, Z2r = root[ri]; Neff = Zr * Zr / Z2r
        logcert = 0.0; logq = 0.0; rows = []
        for d in range(28):
            a = D[(d, ri)]['amax']; q = a * a + (1 - a) ** 2
            logcert += -math.log(q); logq += -math.log(D[(d, ri)]['qmean']); rows.append((d, a, D[(d, ri)]['qmean'], D[(d, ri)]['pmax']))
        cert = math.exp(logcert)
        pr(f'-- rho={rho}: root N_eff(28) = {Neff:,.1f}.  Node-uniform certificate prod_d 1/max_v q(a_v) = {cert:,.2f}  (= {100 * logcert / math.log(Neff):.1f}% of log N_eff)')
        pr(f'   Z-weighted geometric mean of q per depth multiplies to {math.exp(logq):,.1f}  (MEASURED shape, not a bound)')
        pr('   d   max_v max(a,1-a)   Z-weighted mean q(a)   max_v P_coll(subtree)')
        for d, a, qm, pm in rows:
            pr(f'  {d:2d}     {a:.5f}            {qm:.5f}               {pm:.4g}')
        OUT[m][str(rho)] = {'Neff': Neff, 'cert': cert, 'amax': [r[1] for r in rows], 'qmean': [r[2] for r in rows], 'pmax': [r[3] for r in rows]}
    # exact recomputation of the rho = 1/2 argmax splits at depths 14..27
    ok = 0
    for d in range(14, 28):
        z = D[(d, 0)]['az']; a = split(m, d, z, Fr(1, 2))
        assert abs(float(a) - D[(d, 0)]['amax']) < 1e-9, (m, d, float(a), D[(d, 0)]['amax']); ok += 1
    pr(f'   exact re-derivation of the rho=1/2 argmax split at depths 14..27 (Fractions, from z mod 2^64): {ok}/14 agree to 1e-9')
    OUT[m]['exact_ok'] = ok
json.dump(OUT, open(f'{L.RAW}/E2.json', 'w'), indent=0)
