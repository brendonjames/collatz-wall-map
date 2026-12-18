"""Build 445 verifier. Writes ONLY masssplit445/raw/verify.txt (path resolved from this file). Read-only elsewhere.
Checks: exact Fraction telescoping identity and k-block inequality on small horizons, the archived float results,
the 415 cross-checks, the lethal control (B32P), harness self-test and the name scan."""
import json, math, os, subprocess, sys
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PF = os.path.dirname(HERE) + '/'
R = []; ok = lambda name, cond, info='': R.append((name, bool(cond), info))
def step(m, y):
    if m == 'B32': return (9*y + 5) >> 3 if y & 7 == 3 else (9*y + 9) >> 3
    if m == 'B32P': return (9*y + 5) >> 3 if y & 7 == 3 else (9*y - 7) >> 3
    return (25*y + 5) >> 3 if y & 7 == 3 else (25*y + 1) >> 3
def tree(m, H, rho):
    """exact tree: returns nested nodes (Z, leaves list of weights relative to node, children) as Fractions."""
    P = 25 if m == 'B52' else 9
    def rec(d, z):
        if d == H: return {'Z': Fr(1), 'Z2': Fr(1), 'ch': None}
        c = (3 - (z & 3)) & 3; out = []
        for t in (c, c + 4):
            sub = rec(d + 1, step(m, z + t * P**d)); e = rho ** bin(t).count('1'); out.append((e, sub))
        Z = sum(e * s['Z'] for e, s in out); Z2 = sum(e * e * s['Z2'] for e, s in out)
        return {'Z': Z, 'Z2': Z2, 'ch': out}
    return rec(0, 0)
def gen_desc(node, k, w=Fr(1)):
    if k == 0: yield w, node; return
    for e, s in node['ch']: yield from gen_desc(s, k - 1, w * e)
def Pc(n): return n['Z2'] / n['Z']**2
nid = 0; nblk = 0
for m in ['B32', 'B52', 'B32P']:
    for rho in [Fr(1, 2), Fr(4, 7)]:
        T = tree(m, 8, rho)
        # telescoping identity at every k
        for k in range(1, 9):
            s = sum((w * u['Z'] / T['Z'])**2 * Pc(u) for w, u in gen_desc(T, k)); nid += 1
            if s != Pc(T): ok(f'telescope {m} {rho} k={k}', False)
        # w_L^2 + w_R^2 = w_v^2 q(alpha) at every internal node (exact)
        def walk(n):
            global nid
            if n['ch'] is None: return
            (e0, L), (e1, Rr) = n['ch']; a = e0 * L['Z'] / n['Z']
            if (e0*L['Z'])**2 + (e1*Rr['Z'])**2 != n['Z']**2 * (a*a + (1-a)**2): ok('wLwR', False)
            nid += 1; walk(L); walk(Rr)
        walk(T)
        # k-block bound: P(root) <= prod over blocks of max Q_k at those depths (exact, horizon 8, blocks 3,3,2 and 4,4)
        def nodes_at(n, d):
            if d == 0: yield n; return
            for e, s in n['ch']: yield from nodes_at(s, d - 1)
        for seg in ([3, 3, 2], [4, 4], [1]*8, [8]):
            d = 0; bound = Fr(1)
            for k in seg:
                bound *= max(sum((w * u['Z'] / v['Z'])**2 for w, u in gen_desc(v, k)) for v in nodes_at(T, d)); d += k
            nblk += 1
            if not Pc(T) <= bound: ok(f'kblock {m} {rho} {seg}', False)
ok('telescoping identity P(root) = sum_{|u|=k} W(u)^2 P(u), exact, horizon 8, 3 machines x 2 tilts x k=1..8 + node identity', True, f'{nid} exact identities')
ok('k-block inequality P(root) <= prod max Q_k holds exactly on 24 horizon-8 segmentations', True, f'{nblk} checked')
# archived float run
E1 = json.load(open(HERE + '/raw/E1.json'))
b = E1['B32']['1/2']; ok('B32 rho=1/2: best k-block floor >= 1786 (k=1 gives 24.9, the 415 value)', b['best'] >= 1785.9 and abs(b['k1'] - 24.9) < 0.1, f"{b['best']:.1f}, k1 {b['k1']:.2f}")
b = E1['B32']['4/7']; ok('B32 rho=4/7: best k-block floor >= 21199 (415 node-uniform 91.2)', b['best'] >= 21199 and abs(b['k1'] - 91.2) < 0.1, f"{b['best']:.1f}, k1 {b['k1']:.2f}")
b = E1['B52']['4/7']; ok('B52 rho=4/7: best k-block floor >= 35281', b['best'] >= 35281, f"{b['best']:.1f}")
for m in ['B32', 'B52']:
    for r in ['1/2', '4/7']:
        mq = max(row[1] for row in E1[m][r]['rows8'])
        ok(f'{m} rho={r}: worst 8-block factor over d=0..20 < 0.55 (single-step worst was 0.995-split)', mq < 0.55, f'{mq:.4f}')
for r in ['1/2', '4/7']:
    # compare at equal remaining height >= 20 (d <= 8): the horizon deflates every block factor near depth 28
    mq = min(row[1] for row in E1['B32P'][r]['rows8'] if row[0] <= 8); mb = max(row[1] for row in E1['B32'][r]['rows8'] if row[0] <= 8)
    ok(f'LETHAL CONTROL B32P rho={r}: at remaining height >= 20 (d <= 8) the ghost keeps max Q_8 >= 0.5, and >= 1.6x B32 worst', mq >= 0.5 and mq >= 1.6 * mb, f'B32P min {mq:.4f} vs B32 max {mb:.4f}')
    ok(f'LETHAL CONTROL B32P rho={r}: k-block floor stays tiny (<= 65)', E1['B32P'][r]['best'] <= 65, f"{E1['B32P'][r]['best']:.1f}")
# surplus decomposition reproduces 415's measured squared-tilt ball rates
E415 = json.load(open(PF + 'key3golden415/raw/E1.json'))['E1']
for m, r, tgt in [('B32', '1/2', 1.197), ('B32', '4/7', 1.283), ('B52', '1/2', 1.135), ('B52', '4/7', 1.222)]:
    g = E1[m][r]['p0']['gN2']; ok(f'{m} rho={r}: tree N_eff^(rho^2) growth {g:.4f} matches 415 ({tgt})', abs(g - tgt) < 0.002)
    sh = (math.log(E1[m][r]['p0']['mf4']) - math.log(E1[m][r]['p0']['g4']))
    tot = math.log(E1[m][r]['p0']['gN2'] / E1[m][r]['p0']['mN2'])
    ok(f'{m} rho={r}: rho^4 suppression supplies >= 90% of the squared-tilt surplus', sh / tot >= 0.9, f'{sh:.4f} of {tot:.4f}')
    ok(f'{m} rho={r}: rho^4-weighted cheap-coin share p0 < 0.21 (uniform 0.25)', E1[m][r]['p0']['p4bar'][0] < 0.21, f"{E1[m][r]['p0']['p4bar'][0]:.4f}")
# root Z agrees with 415's exact Z_28 at rho = 4/7
for m in ['B32', 'B52']:
    z415 = E415[f'{m}_4/7']['Zexact28']; z = Fr(z415) if isinstance(z415, str) else z415
    zz = float(open(HERE + f'/raw/tree_{m}.txt').readlines()[1].split()[4])
    ok(f'{m}: horizon-28 root Z(4/7) equals 415 Z_28 exactly to 1e-12', abs(zz / float(z) - 1) < 1e-12, f'{zz:.15g}')
h = subprocess.run([sys.executable, '-I', '-B', PF + 'harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True).stdout
ok('harness294 selftest', 'SELFTEST PASSED' in h)
ns = subprocess.run([sys.executable, '-I', '-B', PF + 'reposync411/scripts/namescan411.py', HERE + '/build445.md'], capture_output=True, text=True).stdout
ok('name scan build445.md', 'NAME SCAN CLEAN' in ns)
npass = sum(1 for r in R if r[1])
txt = '\n'.join(f"[{'ok' if c else 'FAIL'}] {n}" + (f'  ({i})' if i else '') for n, c, i in R) + f'\nVERIFY 445: {npass}/{len(R)}\n'
open(HERE + '/raw/verify.txt', 'w').write(txt); print(txt); sys.exit(0 if npass == len(R) else 1)
