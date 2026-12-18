# Build 512 verifier. Writes raw/verify.txt.   python3 -I -B scripts/verify512.py
# Re-reads the stored analysis and re-checks the structural claims on a fresh pure-Python depth-14 tree.
import os, json
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
A = json.load(open(os.path.join(RAW, 'ana.json'))); E = json.load(open(os.path.join(RAW, 'E1.json')))
b = A['bridge']
chk('P0 bridge: every depth-d node in F_r has image z >= m_r (B32, d = 1..30, r = 1..40)', b['ok_min'])
chk('P0 bridge: every depth-d image obeys z <= 9^d + 8 (9/8)^d - 9 (d = 1..30)', b['ok_max'])
chk('P0 bridge: the deepest occupied shell at depth d is <= the Lock 5a cutoff r_max(d) (d = 1..30), so pi_d(F_r) = 0 for r > r_max(d)', b['ok_r'])
chk('P0 bridge: r_max(30) = 46 (m_47 > 9^30 + 8 (9/8)^30 - 9 >= m_46)', [r for r in b['rows'] if r[0] == 30][0][1] == 46)
o = A['occ']
chk('P0 occupancy: B32 pi_30^(1/4)(F_4) < 0.01 and B32P pi_30^(1/4)(F_4) > 0.6 (rho = 1/2)', o['B32|1/2']['30,4'] < 0.01 and o['B32P|1/2']['30,4'] > 0.6)
chk('P0 occupancy: B32P plateau: pi_d^(rho^2)(F_r) is flat in r = 4..12 to 0.1% at every d = 10..30 (both tilts)', all(abs(o[f'B32P|{t}'][f'{d},{r}'] / o[f'B32P|{t}'][f'{d},12'] - 1) < 0.001 for t in ('1/2', '4/7') for d in range(10, 31) for r in range(4, 13)))
chk('P0 occupancy: B32 pi_d^(rho^2)(F_r) <= 4 * 4^-r for every d = 1..30, r = 1..12 (both tilts)', all(o[f'B32|{t}'][f'{d},{r}'] <= 4 * 4.0**-r for t in ('1/2', '4/7') for d in range(1, 31) for r in range(1, 13)))
for m in ('B32', 'B52', 'B32P'):
    chk(f'E2 {m}: one-step recursion Z_(d+1)(x; F_r) = Z_d(x; F_(r+1)) + I_(d+1)(x; F_r) exact as integer polynomials ({A["rec_" + m][0]}/{A["rec_" + m][1]})', A['rec_' + m][0] == A['rec_' + m][1] > 300)
    chk(f'E2 {m}: telescoped ladder Z_d(F_r) = sum_(j<d) I_(d-j)(F_(r+j)) exact ({A["tel_" + m][0]}/{A["tel_" + m][1]})', A['tel_' + m][0] == A['tel_' + m][1] > 70)
chk('E2: B32 injection constant c = I/(w Z 4^-r) stays <= 3.94 (rho = 1/2) and <= 6.36 (rho = 4/7) over the WHOLE triangle d <= 30, r <= 39', A['injfull_B32|1/2'][0] < 4 and A['injfull_B32|4/7'][0] < 6.4)
chk('E2 lethal: B32P injection constant over the triangle is > 10^20 (one shallow landing on the eternal cell 7 counts in every F_r)', A['injfull_B32P|1/2'][0] > 1e20 and A['injfull_B32P|1/2'][1][0] <= 2)
# E1 certificates
g = lambda m, rho, k: E[f'{m}|{rho}|{k}']
chk('E1 regression: shell certificates reproduce Build 509 (B32 k = 1: 21/27 at 1/2, 25/27 at 4/7; k = 2: 13/26 at 4/7)', g('B32', '0.5000', 1)['cert']['shell'] == 21 and g('B32', '0.5714', 1)['cert']['shell'] == 25 and g('B32', '0.5714', 2)['cert']['shell'] == 13)
chk('E1: two-level shell tuple lifts B32 k = 2 from 1 -> 13 (1/2) and 13 -> 19 (4/7); k = 3 from 0 -> 5 and 2 -> 9', g('B32', '0.5000', 2)['cert']['two'] == 13 and g('B32', '0.5714', 2)['cert']['two'] == 19 and g('B32', '0.5000', 3)['cert']['two'] == 5 and g('B32', '0.5714', 3)['cert']['two'] == 9)
chk('E1: 8-cell profile partition closes B32 at rho = 4/7: k = 2 26/26, k = 3 25/25, and k = 4 21/24', g('B32', '0.5714', 2)['cert']['q8'] == 26 and g('B32', '0.5714', 3)['cert']['q8'] == 25 and g('B32', '0.5714', 4)['cert']['q8'] == 21)
chk('E1: 32-cell profile partition closes B32 at every k = 2, 3, 4 and both tilts (26/26, 25/25, 24/24)', all(g('B32', t, k)['cert']['q32'] == g('B32', t, k)['n'] for t in ('0.5000', '0.5714') for k in (2, 3, 4)))
chk('E1 lethal: 0 deep (d >= 6) B32P certifications for the shell and two-level partitions at every k, and for the 8-cell profile at every k >= 2', all(g('B32P', t, k)['deep_ghost']['shell'] == 0 and g('B32P', t, k)['deep_ghost']['two'] == 0 for t in ('0.5000', '0.5714') for k in (1, 2, 3, 4)) and all(g('B32P', t, k)['deep_ghost']['q8'] == 0 for t in ('0.5000', '0.5714') for k in (2, 3, 4)))
chk('E1 lethal: the 32-cell profile at k = 4 closes B32 24/24 and certifies 0 deep B32P transitions (both tilts)', all(g('B32', t, 4)['cert']['q32'] == 24 and g('B32P', t, 4)['deep_ghost']['q32'] == 0 for t in ('0.5000', '0.5714')))
chk('E1: 0 false certifications (certified while the true ratio <= 1) and 0 identity mismatches anywhere', all(sum(v['false'].values()) == 0 and v['idbad'] == 0 for v in E.values()))
# fresh pure-Python tree (depth 14) for the recursion, the bridge and the plateau
def mk(m):
    e7 = 9 if m == 'B32' else -7
    return lambda y: (9*y + (5 if y % 8 == 3 else e7)) // 8
def fr(st, z, cap=60):
    k = 0
    while k < cap and z % 4 == 3: z = st(z); k += 1
    return k
LAD = {1: 3}
for ln in open(os.path.join(ROOT, 'hypercarry510', 'raw', 'E1_small_ladder.txt')):
    t = ln.split()
    if ln.startswith('K ') and t[2] == 'm_K': LAD[int(t[1])] = int(t[3])
for m in ('B32', 'B32P'):
    st = mk(m); DM = 14; lev = [(0, 0, 0)]; okrec = okbr = True; Z = {}
    for d in range(DM + 1):
        for (z, S, paid) in lev:
            r = fr(st, z); Z.setdefault(d, []).append((r, S, paid))
            if m == 'B32' and r >= 1: okbr &= z >= LAD[r]
        if d == DM: break
        nxt = []
        for (z, S, paid) in lev:
            c = (3 - z) % 4
            for t in (c, c + 4): nxt.append((st(z + t * 9**d), S + bin(t).count('1'), t != 0))
        lev = nxt
    for d in range(DM):
        for r in range(0, 12):
            lhs = {}; rhs = {}
            for (rr, S, p) in Z[d + 1]:
                if rr >= r: lhs[S] = lhs.get(S, 0) + 1
                if rr >= r and p: rhs[S] = rhs.get(S, 0) + 1
            for (rr, S, p) in Z[d]:
                if rr >= r + 1: rhs[S] = rhs.get(S, 0) + 1
            okrec &= lhs == rhs
    chk(f'fresh Python tree {m} (depth 14): recursion exact for d < 14, r < 12' + (' and every F_r image z >= m_r' if m == 'B32' else ''), okrec and okbr)
    if m == 'B32P':
        w = Fr(1, 4); num = sum(w**S for (r, S, p) in Z[DM] if r >= 8); den = sum(w**S for (r, S, p) in Z[DM])
        chk(f'fresh Python tree B32P: pi_14^(1/4)(F_8) = {float(num/den):.3f} > 0.6 (the ghost chain)', num / den > Fr(3, 5))
Hh = open(os.path.join(RAW, 'harness.txt')).read(); chk('harness294 blindspot selftest passed', 'SELFTEST PASSED' in Hh)
Nn = open(os.path.join(RAW, 'namescan.txt')).read() if os.path.exists(os.path.join(RAW, 'namescan.txt')) else ''
chk('namescan411 on build512.md: 0 hits', 'NAME SCAN CLEAN' in Nn and ': 0 hits' in Nn)
L.append(f'\nverify512: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
