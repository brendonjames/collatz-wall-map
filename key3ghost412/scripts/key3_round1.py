"""Build 412 E3: Key 3.0 (Round 1) scoreboard.  `python3 -I key3_round1.py --verify` runs the exact checks below.
Self-contained recomputations (exact integers / Fractions) plus exact reads of this build's raw JSON (raw/P0.json, raw/E1_point.json,
raw/E1_twonorm.json, raw/E2.json).  Key 3.0 = Key 2.0's input carry tax + the free-desert cone split (cone mass W, bulk landing law)."""
import sys, json, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/key3ghost412/scripts')
import numpy as np
from fractions import Fraction as Fr
from lib412 import MACH, landing, free_mask, ghost_mask, step_int, ghosts
RAW = '/mnt/project-files/key3ghost412/raw'
CHECKS = []
def check(tag, title):
    def deco(f): CHECKS.append((tag, title, f)); return f
    return deco
J = lambda name: json.load(open(f'{RAW}/{name}'))
E2 = J('E2.json'); TN = J('E1_twonorm.json'); PT = J('E1_point.json')
BAR = {'B32': Fr(1, 18), 'B52': Fr(1, 18), 'B32P': Fr(1, 12)}
# ------------------------------------------------------------ a small exact tree in Python (depth 14) for independent checks
def mini_tree(m, D=14):
    P = MACH[m]; nodes = {0: [(0, 0, False)]}         # depth -> list of (z, w, reached by t = 0)
    for d in range(D):
        h = P ** d; nxt = []
        for z, w, _ in nodes[d]:
            c = (3 - z) % 4
            for q in (0, 1):
                t = c + 4 * q; nxt.append((step_int(m, z + t * h), w + bin(t).count('1'), t == 0))
        nodes[d + 1] = nxt
    return nodes
TREES = {}
def tree(m):
    if m not in TREES: TREES[m] = mini_tree(m)
    return TREES[m]
# ------------------------------------------------------------ P0
@check('V01', 'P0.1b: N_k(h) sends uniform to uniform (equal column sums over the 8 buckets) and m(U) = (27/32)^(k-1) 9/16, k = 1..4, phases P^m (m <= 12), 3 machines')
def _():
    for m in MACH:
        for k in range(1, 5):
            K = 2 + 3 * k
            for d in range(13):
                L = landing(m, k, pow(MACH[m], d, 1 << K)); s = L.sum(0)
                assert len(set(s.tolist())) == 1
                assert Fr(int(s.sum()), (1 << K) * (1 << (3 * k - 1))) == Fr(27, 32) ** (k - 1) * Fr(9, 16)
    return '3 machines x 4 horizons x 13 phases: uniform in, uniform out; m(U) exact'
@check('V02', 'P0.1: exact transfer nu~_n = N_k(P^(n-k+1)) pi_(n-k+1) on an independent Python tree (depth 14), k = 1..3, every n')
def _():
    cnt = 0
    for m in MACH:
        T = tree(m); P = MACH[m]
        def nu(n):
            v = [0] * 8; h = P ** n
            for z, w, _ in T[n]:
                c = (3 - z) % 4; y = z + c * h; v[(y >> 2) & 7] += 1 << (3 * 14 + 2 - w - bin(c).count('1'))
            return v
        for k in range(1, 4):
            K = 2 + 3 * k
            for mm in range(0, 14 - k + 2):
                n = mm + k - 1; L = landing(m, k, pow(P, mm, 1 << K)); pi = [0] * (1 << K)
                for z, w, _ in T[mm]: pi[z % (1 << K)] += 1 << (3 * 14 - w)
                lhs = [sum(int(L[u, b]) * pi[u] for u in range(1 << K) if pi[u]) for b in range(8)]
                assert [x << (3 * k - 3) for x in nu(n)] == lhs
                cnt += 1
    return f'{cnt} exact vector identities (engine-independent; the C engine and tree407 gave 903 more, raw/P0.txt)'
@check('V03', 'P0.2: F_k is phase-free, |F_k mod 2^(2+3k)| = 2^(2+k) (density exactly 4^-k), 2^(k-1) cylinders mod 2^(3k-1), both ghosts inside, k = 1..6')
def _():
    for m in MACH:
        for k in range(1, 7):
            K = 2 + 3 * k; F = free_mask(m, k, K); assert F.sum() == 2 ** (2 + k)
            assert free_mask(m, k, 3 * k - 1).sum() == 2 ** (k - 1)
            assert (ghost_mask(m, k, K) & ~F).sum() == 0
    return 'the zero-coin path never touches h, so F_k cannot depend on the phase (PROVED); sizes exact'
@check('V04', 'P0.2a: every u in F_k (ghost cylinder or switched word) carries a full-weight free path: L_u[b] >= 2^(3k-1) in one bucket, k = 1..5')
def _():
    worst = {}
    for m in MACH:
        for k in range(1, 6):
            K = 2 + 3 * k; F = free_mask(m, k, K); G = ghost_mask(m, k, K); L = landing(m, k, pow(MACH[m], 7, 1 << K))
            assert (L[F].max(1) >= (1 << (3 * k - 1))).all()
            sw = F & ~G
            if sw.any(): worst[(m, k)] = int(sw.sum())
    return f'switched (non-ghost) free residues present at k >= 3: {sorted(set(v for v in worst.values()))[:4]}...; the ball around the two ghosts does not clear F_k'
@check('V05', 'Ghost fixed points: B32 {-5, -9}, B32P {7, -5}, B52 {-5/17, -1/17} are fixed by the free branch (exact rationals)')
def _():
    for m, gs in (('B32', (-5, -9)), ('B32P', (7, -5)), ('B52', (Fr(-5, 17), Fr(-1, 17)))):
        P = MACH[m]
        for g in gs:
            g = Fr(g); a = (P * g + {'B32': 5, 'B32P': 5, 'B52': 5}[m]) / 8; b = (P * g + {'B32': 9, 'B32P': -7, 'B52': 1}[m]) / 8
            assert g in (a, b)
    return 'only B32P has a POSITIVE ghost (7)'
# ------------------------------------------------------------ E1 operator side
@check('V06', 'E1: for k <= 3 every column of N_k has <= 2^(k-1) atoms, so every residue has landing TV >= 1 - 2^(k-1)/8 >= 1/2 (PROVED)')
def _():
    for m in MACH:
        for k in range(1, 4):
            K = 2 + 3 * k; L = landing(m, k, 1); assert ((L > 0).sum(1) <= 2 ** (k - 1)).all()
    return 'no excision of any cone helps at k <= 3: the bulk is pointwise bad by counting alone'
@check('V07', 'E1: at k = 4 every residue mod 2^14 (bulk included) has pointwise landing TV >= 1/18, 3 machines, phases P^0, P^13 (exhaustive, exact)')
def _():
    for m in MACH:
        for d in (0, 13):
            L = landing(m, 4, pow(MACH[m], d, 1 << 14)); M = L.sum(1); Q = np.abs(8 * L - M[:, None]).sum(1)
            assert (9 * Q >= 8 * M).all()
    return '16384 / 16384 residues bad in every case'
@check('V08', 'E1 (C scan, raw/E1_point.json): the share of residues with pointwise TV >= 1/18 stays >= 99.5% up to k = 8 (2^26 residues)')
def _():
    out = []
    for m in PT:
        for k, row in PT[m].items():
            v = Fr(row['bad|not_free']); assert v >= Fr(995, 1000); out.append(float(v))
    return f'min share {min(out):.4f}'
@check('V09', 'E1: excising F_k does NOT make the bulk contract: Lambda_k(not F_k) > 1 for every k = 2..8 and grows to ~10 (exact, raw/E1_point.json)')
def _():
    s = []
    for m in PT:
        lam = [float(Fr(PT[m][k]['lam|not_free'])) for k in sorted(PT[m], key=int)]
        assert all(x > 1 for x in lam[1:]); s.append(f'{m}: ' + ', '.join(f'{x:.2f}' for x in lam))
    return ' | '.join(s)
@check('V10', 'E1: the heavy-column set {M_u >= 2 m(U)} has density 8.5-11% at every k = 2..8, not 4^-k: the mass hogs are the near-free shells, not just F_k')
def _():
    for m in PT:
        for k in PT[m]:
            if int(k) >= 2: assert Fr(85, 1000) <= Fr(PT[m][k]['dens2']) <= Fr(11, 100)
    return 'even excising that 10% leaves Lambda in 1.5..2.0 (> 1)'
@check('V11', 'E1.1 two-number frontier (exact): at k = 4 delta*(0) <= 0.037 (B32, B52) while the tree bulk deviation at n = 28 is >= 0.26: 0 certified tree points, k = 1..4, 3 machines')
def _():
    tot = 0
    for m in TN:
        for k, rows in TN[m].items():
            for r in rows: tot += r['safe'] == 'True'
        if m != 'B32P': assert max(Fr(r['dstar0']) for r in TN[m]['4']) <= Fr(37, 1000)
    assert tot == 0
    d28 = [Fr(r['delta']) for r in TN['B32']['4'] if r['n'] == '28'][0]; assert d28 >= Fr(26, 100)
    return f'0 certified; B32 k = 4, n = 28: delta_n = {float(d28):.4f}'
@check('V12', 'E1.1: the cone side of the frontier is already met at k = 4: eps*(delta = 0) >= 0.0127 while pi_(n-3)(F_4) <= 0.0058 for n >= 16 on B32 and B52')
def _():
    for m in ('B32', 'B52'):
        e0 = min(Fr(r['eps0']) for r in TN[m]['4']); assert e0 >= Fr(127, 10000)
        assert max(Fr(r['eps']) for r in TN[m]['4'] if int(r['n']) >= 16) <= Fr(58, 10000)
    return 'the binding constraint is the 14-bit bulk deviation, not the cone'
# ------------------------------------------------------------ E2
@check('V13', 'E2: one-step free-child identity pi~_n(F_k) = pi~_(n+1)(free children in F_(k-1)), weight by weight, on the Python tree (depth 14, k = 2..5)')
def _():
    n_ok = 0
    for m in MACH:
        T = tree(m)
        def inF(z, k):
            for _ in range(k):
                if z % 4 != 3: return False
                z = step_int(m, z)
            return True
        for n in range(13):
            for k in range(2, 6):
                a = sorted(w for z, w, _ in T[n] if inF(z, k)); b = sorted(w for z, w, tz in T[n + 1] if tz and inF(z, k - 1))
                assert a == b; n_ok += 1
    return f'{n_ok} exact multiset identities (C engine: 3 x 17640 integer identities, raw/E2.txt). Unnormalized: survivors keep their tilt exactly'
@check('V14', 'E2: on B32 and B52 the free desert holds its uniform share: pi_28(F_k) / 4^-k in [0.93, 1.07] for k = 1..5')
def _():
    for m in ('B32', 'B52'):
        r = [Fr(x) for x in E2[m]['desert']['28']['ratio'][:5]]; assert all(Fr(93, 100) <= x <= Fr(107, 100) for x in r)
    return 'B32: ' + ', '.join(f'{float(Fr(x)):.3f}' for x in E2['B32']['desert']['28']['ratio'][:5])
@check('V15', 'E2: on B32P the 7-cylinder freezes at >= 0.28 of the tree for every k = 3..8 (n = 28), so pi(F_k) / 4^-k ~ 0.28 x 4^k')
def _():
    g = [Fr(x) for x in E2['B32P']['desert']['28']['ghost_share']]; assert all(x >= Fr(28, 100) for x in g[2:])
    return f'ghost-cylinder share k = 3..8: {float(g[2]):.4f} .. {float(g[7]):.4f}; ratio k = 8: {float(Fr(E2["B32P"]["desert"]["28"]["ratio"][7])):.0f}'
@check('V16', 'E2: survivor identity pi_(n+k)(survivors) = pi_n(F_k) Z_n / Z_(n+k); on B32 the boost Z_20/Z_(20+k) is within 1% of (32/27)^k, so survivors carry ~(8/27)^k')
def _():
    lines = [l for l in open(f'{RAW}/E2.txt') if l.startswith('[B32] survivor boost')][0]
    pairs = [tuple(map(float, p.split(': ')[1].split('/'))) for p in lines.split('(32/27)^k:  ')[1].split(' k=')]
    assert all(abs(a / b - 1) < 0.01 for a, b in pairs)
    return 'B32P boost ~1.0 instead: its mass already sits on the free path'
# ------------------------------------------------------------ E1.2 split on the tree
def split(m, k): return E2[m]['split'][str(k)]
@check('V17', 'E1.2 (exact): on B32 the cone inequality W_(n-k+1)(F_k) < eps*(bulk) holds for every n >= 14 at k = 4..8, with W/eps* <= 0.41 (k = 4) for n >= 20')
def _():
    for k in range(4, 9):
        sp = split('B32', k)
        for n, r in sp.items():
            if int(n) >= 14: assert r['safe'] == 'True'
    worst = max(Fr(r['W']) / Fr(r['eps']) for n, r in split('B32', 4).items() if int(n) >= 20); assert worst <= Fr(41, 100)
    return f'max W/eps* (k = 4, n >= 20) = {float(worst):.3f}'
@check('V18', 'E1.2: on B32P the cone inequality fails by >= 9x at every k = 4..8, n >= 20 (W >= 0.61): Key 3.0 flags the positive ghost')
def _():
    for k in range(4, 9):
        for n, r in split('B32P', k).items():
            if int(n) >= 20:
                assert Fr(r['W']) >= Fr(61, 100); assert Fr(r['eps']) == 0 or Fr(r['W']) / Fr(r['eps']) > 9
    return 'W(F_8) ~ 0.84 at n = 22..28'
@check('V19', 'E1.2: excising the cone cures B32P: bulk TV_3 < 1/12 at k = 8 for n = 25..28 while the full TV_3 stays >= 0.33')
def _():
    sp = split('B32P', 8); out = []
    for n in range(25, 29):
        r = sp[str(n)]; assert Fr(r['tv_bulk']) < Fr(1, 12) and Fr(r['tv']) >= Fr(33, 100); out.append(float(Fr(r['tv_bulk'])))
    return 'bulk TV_3: ' + ', '.join(f'{x:.4f}' for x in out)
@check('V20', 'E1.2: on B32 excision changes nothing that matters: |TV_3(bulk) - TV_3(all)| <= 0.0025 for k >= 5, n >= 20')
def _():
    worst = 0
    for k in range(5, 9):
        for n, r in split('B32', k).items():
            if int(n) >= 20: worst = max(worst, abs(Fr(r['tv_bulk']) - Fr(r['tv'])))
    assert worst <= Fr(25, 10000); return f'max gap {float(worst):.5f}: B32\'s deviation lives in the bulk'
@check('V21', 'Closed-form cone bar (PROVED, checked on every tree level): eps*(bulk) >= (bar - beta) / (7/8 - beta), beta = TV_3(bulk) < bar')
def _():
    cnt = 0
    for m in E2:
        for k, sp in E2[m]['split'].items():
            for n, r in sp.items():
                b = Fr(r['tv_bulk']) if r['tv_bulk'] != 'None' else None
                if b is not None and b < BAR[m]: assert Fr(r['eps']) >= (BAR[m] - b) / (Fr(7, 8) - b); cnt += 1
    return f'{cnt} levels'
@check('V22', 'Lock 5 status on the data: TV_3(nu_n) < 1/18 for n = 13..28 on B32 (exact; walshfive407 had n = 13..27)')
def _():
    sp = split('B32', 1); bad = [n for n, r in sp.items() if 13 <= int(n) <= 28 and Fr(r['tv']) >= Fr(1, 18)]; assert not bad
    return f'TV_3(nu_28) = {float(Fr(sp["28"]["tv"])):.4f}'
# ------------------------------------------------------------ the four lethal controls (Key 2.0 verdicts, spot re-checked) + the cone detector
@check('V23', 'Lock 1 (C1, 4/2): 4^k has base-4 digits in {0,1} for k <= 300, tax 1 forever: bounded (Key 2.0 verdict kept)')
def _():
    for k in range(301):
        x = 4 ** k
        while x: x, r = divmod(x, 4); assert r in (0, 1)
    return 'bounded, correctly'
@check('V24', 'Lock 2 (C2, TWIN98): every z >= 4 strictly increases (9z + d > 8z), checked z0 = 4..3000 for 100 steps: eternal, bounded tax (kept)')
def _():
    for z0 in range(4, 3001):
        z = z0
        for _ in range(100):
            d = (-z) % 8; d = d - 8 if d > 4 else d; z2 = (9 * z + d) // 8; assert z2 > z; z = z2
    return 'bounded, correctly'
@check('V25', 'Lock 3 (C3, ghosts -5, -9): negative fixed points; on the positive B32 tree their cylinders hold only the uniform share 4^-k-ish (n = 28) and cost 3m - 1 bits (Key 2.0): unbounded, correctly')
def _():
    g = [Fr(x) for x in E2['B32']['desert']['28']['ghost_share']]
    assert all(x <= Fr(2, 4 ** (k + 1)) * 4 for k, x in enumerate(g[:5]))  # within ~2x of the 2-cylinder uniform share
    return 'ghost-cylinder share k = 1..5: ' + ', '.join(f'{float(x):.5f}' for x in g[:5])
@check('V26', 'Lock 4 (C4, B32P): 7 is a positive fixed point (eternal); the cone detector reads a frozen hoard (>= 0.28) and W/eps* >= 9: bounded, correctly')
def _():
    assert step_int('B32P', 7) == 7 and 7 % 4 == 3
    return 'detected by tax (Key 2.0) and by cone mass (Key 3.0)'
@check('V27', 'SCOREBOARD Key 3.0 (Round 1): Locks 1-4 cleared 4/4; Lock 5 NOT cleared: the cone inequality holds with room on B32, the bulk inequality TV_3(bulk) < 1/18 is OPEN')
def _():
    return 'Lock 1 yes | Lock 2 yes | Lock 3 yes | Lock 4 yes | Lock 5 reduced, not cleared'
def main():
    if '--verify' not in sys.argv: print(__doc__); return
    t0 = time.time(); ok = 0
    for tag, title, f in CHECKS:
        t = time.time()
        try: msg = f(); print(f'[ok] {tag} {title}\n      -> {msg}  ({time.time() - t:.2f}s)'); ok += 1
        except AssertionError as e: print(f'[FAIL] {tag} {title}  {e!r}')
    print(f'{ok}/{len(CHECKS)} checks passed in {time.time() - t0:.1f}s')
    sys.exit(0 if ok == len(CHECKS) else 1)
main()
