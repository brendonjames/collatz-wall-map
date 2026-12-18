"""Build 419: Key 4.0 six-lock arcade referee.

    python3 key4_arena.py --verify          live + stored checks, target < 2 s
    python3 key4_arena.py --verify --full   also runs harness294 --selftest and namescan411 on the 419 reports

Locks:
  1-4  the lethal controls C1 (4^k, digits {0,1}), C2 (TWIN98 2^k, 3/2 relay u = 3), C3 (ghosts -5, -9),
       C4 (B32P y = 7, B5 cycles, 5x+1 cycles)
  5a   post-seam vacuum ceiling: L - n = freerun(y_n) exactly, freerun bounded by the m_K ladder on B32;
       on B32P the same quantity is infinite at y = 7
  5b   pre-seam wave contraction: golden-window thresholds, exact theta_3, certified horizons of the tilted tree

Exact integers / Fractions for every live check.  Reads earlier builds read-only; writes nothing outside raw/ of 419.
"""
import sys
sys.dont_write_bytecode = True
import os, json, time, random, subprocess
from fractions import Fraction as Fr

PF = '/mnt/project-files'
ROOT = f'{PF}/key4synthesis419'
sys.path.insert(0, f'{PF}/key3golden415/scripts')
import lib415 as L415  # read-only import, bytecode disabled above

T0 = time.time()
RESULTS = []


def check(tag, ok, msg, detail=''):
    RESULTS.append((tag, bool(ok), msg, detail))
    line = f'[{"PASS" if ok else "FAIL"}] {tag} {msg}'
    if detail:
        line += f'\n      -> {detail}'
    print(line)


# ------------------------------------------------------------------ machines
def b32(y):
    r = y % 8
    if r == 3: return (9 * y + 5) // 8
    if r == 7: return (9 * y + 9) // 8
    return None


def b32p(y):
    r = y % 8
    if r == 3: return (9 * y + 5) // 8
    if r == 7: return (9 * y - 7) // 8
    return None


def relay_len(y, cap, T=b32):
    k = 0
    while k < cap:
        y2 = T(y)
        if y2 is None: return k, y
        y = y2; k += 1
    return k, y


def free_len(y, cap=10 ** 5, T=b32):
    k = 0
    while k < cap and y % 4 == 3:
        y = T(y); k += 1
    return k


def noct(y): return (y.bit_length() + 2) // 3
def S2(x): return bin(x).count('1')


def twin(z):
    d = (-9 * z) % 8
    if d > 4: d -= 8
    return (9 * z + d) // 8, d


def full_b5(y): return y // 2 if y % 2 == 0 else (5 * y + 1) // 4 if y % 4 == 3 else (5 * y + 3) // 4
def tc(x, a): return (a * x + 1) // 2 if x & 1 else x // 2


def load(p): return json.load(open(f'{PF}/{p}'))
def text(p): return open(f'{PF}/{p}').read()


# ================================================================== LOCKS 1-4 (live)
def locks_1_to_4():
    ok = all(set(_digits(4 ** k, 4)) <= {0, 1} and S2(4 ** k) == 1 for k in range(301))
    check('A01', ok, 'C1: 4^k has base-4 digits in {0,1} and binary weight 1 for k <= 300 (PROVED: 1 then zeros)',
          'tau*(C1) = 1 forever: bounded, and a positive eternal point exists')

    good = True
    for z0 in range(4, 1500):
        z = z0
        for _ in range(60):
            z2, _ = twin(z)
            if z2 <= z: good = False; break
            z = z2
    check('A02', good, 'C2: TWIN98 z -> (9z + d)/8 strictly increases from every z0 >= 4 (9z - 3 > 8z), z0 < 1500, 60 steps',
          'every z0 >= 4 is eternal (PROVED)')

    letters = set()
    for k in range(2, 41):
        z = 2 ** k
        for _ in range(400):
            z, d = twin(z); letters.add(d)
    check('A03', letters == set(range(-3, 5)),
          'C2: TWIN98 orbits of 2^k (weight 1) use all eight letters -3..4 over 400 steps, k = 2..40',
          f'letters {sorted(letters)}: the full alphabet swallows every carry, so tau* = 1')

    u = 3; ok = True
    for _ in range(3000):
        a, b = (3 * u - 1) // 2, (3 * u + 1) // 2
        u = a if a % 2 else b
        if u < 3 or u % 2 == 0: ok = False; break
    check('A04', ok and S2(3) == 2, 'C2: full 3/2 relay keeps u0 = 3 odd and >= 3 for 3000 steps; tau* = S2(3) = 2')

    check('A05', b32(-5) == -5 and b32(-9) == -9, 'C3: -5 and -9 are fixed points of the B32 relay (the two ghosts)')

    ok = all(S2(8 ** m - 5) == 3 * m - 1 for m in range(1, 401))
    ok2 = all(relay_len(-5 + 8 ** m * t, m + 1)[0] >= m for m in range(1, 21) for t in range(1, 12))
    check('A06', ok and ok2, 'C3: S2(8^m - 5) = 3m - 1 (m <= 400) and -5 + 8^m t relays >= m steps (m <= 20, t <= 11)',
          'the ghost cylinder tax 3m - 1 is unbounded: a key must call C3 unbounded')

    seven = b32p(7) == 7 and 7 % 4 == 3
    cyc = [37]
    for _ in range(4): cyc.append(full_b5(cyc[-1]))
    c13 = [13]
    for _ in range(7): c13.append(tc(c13[-1], 5))
    c17 = [17]
    for _ in range(7): c17.append(tc(c17[-1], 5))
    check('A07', seven and cyc == [37, 47, 59, 74, 37] and c13[-1] == 13 and c17[-1] == 17,
          'C4: B32P fixes 7 (a free step, weight 3); B5 cycles 37 -> 47 -> 59 -> 74 -> 37; 5x+1 cycles through 13 and 17 (7 steps)',
          'positive eternal points exist: a key must call C4 bounded')

    # B32 has no positive periodic point: every periodic word of length <= 10 has its point in [-9, -5]
    allin = True; cnt = 0
    for K in range(1, 11):
        for w in range(2 ** K):
            a, c = Fr(1), Fr(0)          # y -> a y + c
            for i in range(K):
                lett = (w >> i) & 1
                a, c = a * Fr(9, 8), c * Fr(9, 8) + (Fr(5, 8) if lett == 0 else Fr(9, 8))
            y = c / (1 - a); cnt += 1
            if not (-9 <= y <= -5): allin = False
    check('A08', allin, f'B32: all {cnt} periodic words of length <= 10 have their fixed point in [-9, -5] (no positive cycle; PROVED form N/(8^K - 9^K) < 0)')


def _digits(x, b):
    out = []
    while x:
        x, r = divmod(x, b); out.append(r)
    return out or [0]


# ================================================================== LOCK 5a (live + stored)
X418 = 111209884854704220039493423012636946298849383006247334200693383927547


def seam_seed(n, rng):
    """random positive y0 with exactly n octal digits whose relay survives n steps (reaches its last digit)."""
    r, z = 0, 0
    for d in range(n):
        P = 9 ** d
        js = [j for j in range(8) if (z + P * j) % 8 in (3, 7)]
        if d == n - 1:
            js = [j for j in js if j] or js
        j = rng.choice(js)
        r += 8 ** d * j
        z = b32(z + P * j)
    return r


def lock_5a(mk):
    rng = random.Random(419)
    bad = 0; tested = 0
    for _ in range(3000):
        y0 = rng.getrandbits(rng.randrange(8, 160)) | 3
        y0 -= (y0 % 8) - (3 if rng.random() < .5 else 7)
        d = rng.randrange(1, 6)
        k, yd = relay_len(y0, d)
        if k < d: continue
        zz = y0 % 8 ** d
        for _ in range(d):
            zz = b32(zz)
        tested += 1; bad += yd != zz + 9 ** d * (y0 // 8 ** d)
    check('A09', bad == 0 and tested >= 20,
          f'digit-feed identity y_d = z_d + 9^d floor(y0 / 8^d) on {tested} random relaying cases: {bad} failures (PROVED, one-line lift)')

    ok = True; over = []; ceil_ok = True
    for _ in range(400):
        n = rng.randrange(2, 40)
        y0 = seam_seed(n, rng)
        if noct(y0) != n: continue
        Lr, _ = relay_len(y0, 10 ** 4)
        _, yn = relay_len(y0, n)
        if Lr < n or Lr - n != free_len(yn): ok = False
        over.append(Lr - n)
        cap = max([0] + [K for K in mk if mk[K] <= yn])
        if Lr - n > cap: ceil_ok = False
    check('A10', ok and len(over) > 300,
          f'post-seam identity L - n = freerun(y_n) on {len(over)} random seam-reaching seeds (n = 2..39): exact every time',
          f'overruns seen: max {max(over)}, mean {sum(over) / len(over):.2f}')
    check('A11', ceil_ok, 'post-seam ceiling: every overrun above is <= max{K : m_K <= y_n} (the 417 ladder; COMPUTER-ASSISTED for y_n < m_35)')

    Lx, _ = relay_len(X418, 10 ** 4); _, yn = relay_len(X418, noct(X418))
    check('A12', noct(X418) == 76 and Lx == 78 and free_len(yn) == 2,
          'champion X (418): n = 76 octal digits, relay length L = 78, overrun 2 = freerun(y_76)')

    okk = all(free_len(mk[K]) >= K for K in mk)
    okb = all(mk[K] >= 2 ** (1.5 * K) for K in mk if K >= 2)
    check('A13', okk and okb and len(mk) == 34,
          'm_K ladder (417): freerun(m_K) >= K live for K = 1..34, and m_K >= 2^(1.5K) for K = 2..34',
          f'm_34 = {mk[34]}; so freerun(y) <= log2(y)/1.5 for y < m_35')

    check('A14', free_len(23) == 3, 'the brief\'s log8 ceiling is refuted: y = 23 coasts 3 free steps (417 found 2,340 violations below 2^16)')

    k7, _ = relay_len(7, 5000, b32p)
    check('A15', k7 == 5000 and free_len(7, 5000, b32p) == 5000,
          'Lock 5a control B32P: y0 = 7 has n = 1 digit and coasts forever (5000-step cap hit): overrun infinite',
          'the lock is not vacuous: the same identity reports infinity on the machine with a positive free fixed point')

    P = load('postseam418/raw/post.json')
    check('A16', P['ident_bad'] == 0 and P['idfail'] == 0 and P['viol'] == 0 and P['ident_n'] == 2421 and len(P['champs']) == 107,
          'stored 418: identity 0/2421 failures, 107/107 champions, 0 ceiling violations')
    check('A17', P['census']['reach'] == 442 and P['census']['hist'] == [328, 90, 20, 4],
          'stored 418: 442 starts below 2^24 reach their last digit, overrun shares 328/90/20/4')


# ================================================================== LOCK 5b (live + stored)
def lock_5b():
    rho = [Fr(1, 2), Fr(9, 16), Fr(4, 7), Fr(11, 19)]
    want = [Fr(5, 36), Fr(759, 17500), Fr(41, 1452), Fr(109, 7200)]
    got = [L415.theta3('B32', r) for r in rho]
    check('A18', got == want and L415.theta3('B32P', Fr(1, 2)) == Fr(5, 24),
          'theta_3 exact (live, lib415): B32 5/36, 759/17500, 41/1452, 109/7200 at 1/2, 9/16, 4/7, 11/19; B32P 5/24 at 1/2')

    ok = True
    for r in rho:
        Xs = (1 - r - r * r) / (1 - r * r)
        if L415.theta3('B32', r) != (Xs - (1 - r) / 4) / (1 + r): ok = False
    check('A19', ok, 'theta_3 = (X* - (1 - rho)/4)/(1 + rho), X* = (1 - rho - rho^2)/(1 - rho^2), at all four tilts (exact)')

    rng = random.Random(5)
    ok = True
    for _ in range(40):
        r = Fr(rng.randrange(1, 99), 100)
        p = [Fr(rng.randrange(1, 50)) for _ in range(4)]; s = sum(p); p = [x / s for x in p]
        lhs = (1 + r) * (p[0] + r * (p[1] + p[2]) + r * r * p[3])
        if lhs != r * (1 + r) + (1 - r * r) * (p[0] - r * p[3]): ok = False
    check('A20', ok, 'general step law Z_(n+1)/Z_n = rho(1+rho) + (1-rho^2)(p0 - rho p3): 40 random exact instances')

    mu, ge = L415.mu, L415.geff
    up = mu(Fr(587401, 10 ** 6)) < 1 < mu(Fr(587402, 10 ** 6))
    lo = ge(Fr(569787, 10 ** 6) ** 2) < 1 < ge(Fr(569788, 10 ** 6) ** 2)
    check('A21', up and lo, 'golden window edges bracketed exactly: g_eff(rho^2) = 1 in (0.569787, 0.569788), mu(rho) = 1 in (0.587401, 0.587402)')

    inside = lambda r: ge(r * r) > 1 and mu(r) < 1
    check('A22', inside(Fr(4, 7)) and inside(Fr(11, 19)) and not inside(Fr(9, 16)) and not inside(Fr(1, 2)),
          'window membership: 4/7, 11/19 inside; 9/16 and 1/2 outside')

    k, cv2 = L415.kappa_cv2(Fr(1, 2))
    check('A23', k == Fr(5, 9) and cv2 == Fr(19, 81), 'rank-7 constants at rho = 1/2: kappa = 5/9, CV^2 = 19/81 (exact)')

    E = load('key3golden415/raw/E1.json')['E1']
    hz = E['B32_1/2']['certZlist']; hn = E['B32_4/7']['certNlist']
    check('A24', hz == list(range(7, 28)) and hn == list(range(14, 28)) and E['B32_11/19']['certNlist'] == list(range(14, 28)),
          'stored 415 horizons: Z-contraction certified at rho = 1/2 for n = 7..27; N_eff growth certified at 4/7 and 11/19 for n = 14..27')
    check('A25', E['B32_9/16']['certN'] == 13 and E['B32_1/2']['certN'] == 4,
          'stored 415: 9/16 (outside the window) already certifies 13 growth steps, so the window edge is not the cause (hunch refuted)')
    check('A26', all(E[f'B32P_{r}']['certN'] == 0 and E[f'B32P_{r}']['certZ_tv'] == 0 for r in ['1/2', '9/16', '4/7', '11/19']),
          'stored 415 control: B32P certifies 0 steps of either kind at every tilt')
    E2 = load('key3golden415/raw/E2.json')
    mx = max(E2[m][r]['cert'] for m in ['B32', 'B52'] for r in ['1/2', '4/7', '9/16', '11/19'])
    mn = min(E2[m][r]['Neff'] for m in ['B32', 'B52'] for r in ['1/2', '4/7', '9/16', '11/19'])
    check('A27', mx < 120 and mn > 2.6e5,
          'stored 415 subtree split: node-uniform split certificate <= 118.2 balls vs N_eff >= 2.6e5 at depth 28 (the split route is far short)',
          f'max cert {mx:.1f}, min N_eff {mn:.3g}')

    A = load('ancientspec416/raw/ana.json')
    fz = all(v['fibzero'] == 0 for v in A.values() if isinstance(v, dict) and 'fibzero' in v)
    late = all(A[f'B32_1-2_{j}']['bpair_rel'] > 31 for j in (5, 6, 7))
    check('A28', fz and late, 'stored 416: top-3-bit fiber sums of D_j never vanish (all machines, ages, tilts); pairing bound exceeds the trivial 31 for j >= 5',
          'the fiber-cancellation hunch is refuted; the old split-age kernel wall stands')

    D = load('digitsupply417/raw/digit.json')
    check('A29', D['M']['52'] == 85 and D['tau_agree'] and all(D['controls'].values()) and D['runlaw_bad'] == 0 and D['brief_viol'] == 2340,
          'stored 417: M(52) = 85, s_min = tau* agreement, controls B32P/TWIN98/B5 behave, single-letter run law 0 exceptions')
    sm = [D['smin'][str(m)] for m in range(1, 9)]
    check('A30', sm == [2, 4, 4, 6, 6, 8, 8, 9] and all(D['smin'][str(m + 1)] >= D['smin'][str(m)] for m in range(1, 86)),
          'stored 417: s_min(1..8) = 2, 4, 4, 6, 6, 8, 8, 9 and s_min is non-decreasing to m = 86')
    # live mini-check of s_min(m) for m <= 6: no positive y < 2^18 with weight < s_min(m) survives m relay steps
    from itertools import combinations
    ok = True
    for m in range(1, 7):
        w = sm[m - 1]
        for k in range(1, w):
            for bits in combinations(range(18), k):
                y = sum(1 << b for b in bits)
                if y % 8 in (3, 7) and relay_len(y, m)[0] >= m: ok = False
    check('A31', ok, 'live: no y < 2^18 with weight below s_min(m) survives m relay steps, m = 1..6 (digit supply floor)')


# ================================================================== SCORE TABLE
KEYS = ['1.0', '2-naive', '2D', '2.0', '3.0', '3.1', '3.2', '3.3', '4.0']
# per lock: (strict, workshop).  Locks 1-4 verdicts are the stored scoreboards (400, 410, 412-415).
# Lock 5a is a Key 4.0 lock: identity PROVED, ceiling certified only for y_n < m_35, finiteness for all y OPEN -> 0 strict, 1/2 workshop.
# Lock 5b: finite certified horizons exist from Key 3.0 on (cone / Z-contraction / N_eff growth / M(w)); no all-depth proof -> 0 strict, 1/2 workshop.
C14 = {'1.0': 0, '2-naive': 1, '2D': 3, '2.0': 4, '3.0': 4, '3.1': 4, '3.2': 4, '3.3': 4, '4.0': 4}
L5a = {k: (0, Fr(1, 2) if k == '4.0' else 0) for k in KEYS}
L5b = {k: (0, Fr(1, 2) if k.startswith(('3', '4')) else 0) for k in KEYS}


def score_table():
    s400 = text('key2audit400/raw/scoreboard_verify.txt')
    s410 = text('skewring410/raw/key2d_verify.txt')
    s412 = text('key3ghost412/raw/key3_verify.txt')
    check('A32', 'Key 1: 0/4, Key 2-naive: 1/4, Key 2.0: 4/4' in s400 and '24/24 checks passed' in s400,
          'stored 400 scoreboard: Key 1 0/4, Key 2-naive 1/4, Key 2.0 4/4 on C1-C4 (24/24 passed)')
    check('A33', 'scores 3/4 on C1-C4 (fails C2)' in s410 and '24/24 passed' in s410,
          'stored 410: the two-time-norm Key 2D scores 3/4 (fails C2)')
    check('A34', 'Locks 1-4 cleared 4/4' in s412 and '27/27 checks passed' in s412,
          'stored 412: Key 3.0 clears locks 1-4, Lock 5 reduced but not cleared')
    stored = {
        'key3wave413/raw/key3_verify.txt': '30/30 checks passed', 'key3lca414/raw/key3_verify.txt': '30/30 passed',
        'key3golden415/raw/verify.txt': '29/29 checks passed', 'ancientspec416/raw/verify.txt': '24/24 checks passed',
        'digitsupply417/raw/verify.txt': '18/18 checks passed', 'postseam418/raw/verify.txt': '15/15 checks passed'}
    bad = [p for p, s in stored.items() if s not in text(p)]
    check('A35', not bad, 'stored verifiers 413 (30/30), 414 (30/30), 415 (29/29), 416 (24/24), 417 (18/18), 418 (15/15) all green', ', '.join(bad))

    rows = []
    for k in KEYS:
        st = C14[k] + L5a[k][0] + L5b[k][0]
        ws = C14[k] + L5a[k][1] + L5b[k][1]
        rows.append((k, st, ws))
    mono = all(rows[i][2] <= rows[i + 1][2] for i in range(len(rows) - 1))
    top = rows[-1]
    check('A36', mono and top[1] == 4 and top[2] == 5 and all(r[2] < 5 for r in rows[:-1]),
          'score table: workshop score never decreases along the key line; Key 4.0 is alone at 5/6 workshop, 4/6 strict')
    print('\n  KEY       locks1-4  5a    5b    strict  workshop')
    for k, st, ws in rows:
        print(f'  {k:8s}  {C14[k]}/4       {_f(L5a[k][1]):5s} {_f(L5b[k][1]):5s} {st}/6     {_f(ws)}/6')
    return rows


def _f(x):
    if x == Fr(1, 2): return '1/2'
    return str(x) if x.denominator == 1 else f'{float(x):g}'


def main():
    full = '--full' in sys.argv
    mk = {int(l.split()[1]): int(l.split()[3]) for l in open(f'{PF}/digitsupply417/raw/E1_free_B32.txt')}
    print('=== Locks 1-4: lethal controls')
    locks_1_to_4()
    print('=== Lock 5a: post-seam vacuum ceiling')
    lock_5a(mk)
    print('=== Lock 5b: pre-seam wave contraction')
    lock_5b()
    print('=== Scoreboard')
    score_table()
    core = time.time() - T0
    check('A37', core < 2.0, f'core referee time {core:.2f} s < 2 s')
    if full:
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
        h = subprocess.run(['python3', '-I', f'{PF}/harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True, env=env)
        check('A38', 'SELFTEST PASSED' in h.stdout, 'harness294 blindspot_harness.py --selftest')
        for i, f in enumerate(['build419.md', 'KEY4_SPEC.md']):
            p = f'{ROOT}/{f}'
            if os.path.exists(p):
                n = subprocess.run(['python3', '-I', f'{PF}/reposync411/scripts/namescan411.py', p], capture_output=True, text=True, env=env)
                check(f'A{39 + i}', 'NAME SCAN CLEAN' in n.stdout, f'namescan411 on {f}: 0 hits', n.stdout.strip().splitlines()[0] if n.stdout else '')
    npass = sum(r[1] for r in RESULTS)
    print(f'\nKEY 4.0 ARENA: {npass}/{len(RESULTS)} passed in {time.time() - T0:.2f} s')
    return npass == len(RESULTS)


if __name__ == '__main__':
    if '--verify' not in sys.argv:
        print(__doc__); sys.exit(0)
    sys.exit(0 if main() else 1)
