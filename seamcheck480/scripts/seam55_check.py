"""Build 480: Key 5.5 seam checkpoint. One fast referee for everything Builds 475-479 added.

    python3 -I -B seam55_check.py --verify          live + stored checks (target: a few seconds of CPU)
    python3 -I -B seam55_check.py --verify --full   also re-runs the Key 5.0 arena (key5arena450) and namescan on the five build reports

Five locks, one per build, plus a lethal-mutation lock and an archive-integrity lock:
  S475  switch cofactor / word-cost law, gap-12 ladder to K = 46
  S476  sliding-height Q_k horizon table (exact max vs run-conditioned transfer bound)
  S477  rho^4 shot bound, trunk/deep split, exact age-j resonance calendar
  S478  pre-seam zero-run caps (size cap, exhaustive budget caps, all-optimal scan), independent tau_m* to m = 82
  S479  F_K = projected switch cube, ghost lattice identity 9^K u + C_w = 8^K u_K, ghost-shadow min gap
Writes nothing (stdout only); the build's raw/verify.txt is written by the caller."""
import sys
sys.dont_write_bytecode = True
import os, re, json, time, itertools, subprocess
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
ARCH = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ARCH, 'harness294')): ARCH = '/mnt/project-files'
CPU0 = time.process_time(); W0 = time.time()
R = []
def check(tag, ok, msg, detail=''):
    R.append((tag, bool(ok), msg, detail)); print(f'[{"PASS" if ok else "FAIL"}] {tag} {msg}' + (f'\n      -> {detail}' if detail else ''))
def P(*a): return os.path.join(ARCH, *a)
def J(*a): return json.load(open(P(*a)))
def step(y, e3, e7): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def freelen(y, e3=5, e7=9, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = step(y, e3, e7); k += 1
    return k
def classes(e3, e7, K):
    """F_K by lifting: classes mod 2^(3K-1) whose members survive K free steps"""
    lev = [3]
    for k in range(1, K):
        mod = 1 << (3*k - 1); lev = [r + a*mod for r in lev for a in range(8) if freelen(r + a*mod, e3, e7, k + 1) == k + 1]
    return lev
def cube(e3, e7, K):
    M = 1 << (3*K - 1); D = [(-(e7 - e3) * 8**j * pow(9, -(j + 1), M)) % M for j in range(K - 1)]
    C0 = sum(e3 * 9**(K - 2 - t) * 8**t for t in range(K - 1)); r0 = (pow(9, -(K - 1), M) * (3 * 8**(K - 1) - C0)) % M
    s = {r0}
    for d in D: s |= {(x + d) % M for x in s}
    return s, D, M
RELAYS = {'B32': (5, 9), 'p5p1': (5, 1), 'gap12': (5, 17), 'B32P': (5, -7)}

# ---------------------------------------------------------------- 475
def s475():
    print('=== S475  word cost, cofactor law, gap-12 ladder (cofactor475)')
    ok = True; det = []
    for nm, (e3, e7) in RELAYS.items():
        for K in range(2, 7):
            M = 1 << (3*K - 1)
            brute = {r for r in range(3, M, 4) if freelen(r, e3, e7, K) >= K}
            shift = all(freelen(r + M, e3, e7, K) >= K for r in brute)
            coarse = {r % (M // 2) for r in brute}
            ok &= len(brute) == 1 << (K - 1) and shift and brute == set(classes(e3, e7, K)) and len(coarse) == len(brute)
    check('S475-1', ok, 'live: every K-letter word costs exactly 3K - 1 bits (2^(K-1) classes mod 2^(3K-1), none decided by 3K - 2 bits), K = 2..6, four relays')
    d = J('cofactor475', 'raw', 'P0_E1.json')
    a, b = d['B32 (+5,+9)'], d['gap12 (+5,+17)']
    check('S475-2', a['form'][0] == a['form'][1] and b['form'][0] == b['form'][1] and a['sib'][0] == a['sib'][1] and b['brk'][0] == b['brk'][1],
          'stored: r_w closed form, sibling digit law and branch law hold on every word (B32 16382/8191, gap12 16382/16382)')
    check('S475-3', a['cofactor'] == [498, 498] and b['cofactor'] == [556, 556],
          'stored: switch cofactor law v2(9^l u + (e\' - e)/4) = 3l\' (final run >= 3l - 2) on 498 + 556 record switches')
    check('S475-4', abs(a['Pzz'][2] - 0.25) < 0.001 and abs(b['Pzz'][2] - 0.25) < 0.001,
          f'stored: zero-digit coin is fair, P(zero | zero) = {a["Pzz"][2]:.5f}, {b["Pzz"][2]:.5f}')
    lad = {}
    for l in open(P('cofactor475', 'raw', 'E2_ladder_517.txt')):
        m = re.match(r'K (\d+) m_K (\d+)', l)
        if m: lad[int(m.group(1))] = int(m.group(2))
    live = all(freelen(m, 5, 17, 200) >= K for K, m in lad.items())
    mono = all(lad[k] <= lad[k + 1] for k in range(1, max(lad)))
    small = all(min(r for r in range(3, 1 << (3*K - 1), 4) if freelen(r, 5, 17, K) >= K) == lad[K] for K in range(1, 6))
    check('S475-5', live and mono and small and max(lad) == 46 and lad[46] == 7439548849147363896397768091,
          'live: every gap-12 ladder entry m_K (K = 1..46) free-runs >= K steps, ladder is monotone, K <= 5 entries are the true minima; m_46 = 7439548849147363896397768091')
    import math
    xs = [k for k in lad if k >= 8]; ys = [math.log2(lad[k]) for k in xs]
    n = len(xs); mx = sum(xs)/n; my = sum(ys)/n
    sl = sum((x - mx)*(y - my) for x, y in zip(xs, ys)) / sum((x - mx)**2 for x in xs)
    check('S475-6', 2.0 < sl < 2.15, f'live: gap-12 ladder slope log2 m_K ~ {sl:.3f} K (the old 1.66 was a short-range fluke)')
    return lad

# ---------------------------------------------------------------- 476
def s476():
    print('=== S476  sliding-height Q_k (horizonfree476)')
    rows = []
    for l in open(P('horizonfree476', 'raw', 'E2.txt')):
        m = re.match(r'(\S+)\s+rho=(\S+) k=(\d+) H=\s*(\d+): exact max over all depths ([\d.]+) \| run-conditioned transfer bound ([\d.]+) \| memoryless product ([\d.]+)', l)
        if m: rows.append((m.group(1), m.group(2), int(m.group(3)), int(m.group(4)), float(m.group(5)), float(m.group(6)), float(m.group(7))))
    check('S476-1', len(rows) >= 28 and all(ex <= tb + 1e-9 and tb <= mp + 1e-9 for *_, ex, tb, mp in rows),
          f'stored: on all {len(rows)} (relay, rho, k, H) rows, exact max <= run-conditioned transfer bound <= memoryless product')
    g = {(r[0], r[1], r[2], r[3]): r[4] for r in rows}
    check('S476-2', abs(g[('B32', '1/2', 8, 18)] - 0.5021) < 1e-4 and abs(g[('B32', '4/7', 8, 18)] - 0.2226) < 1e-4,
          'stored: B32 horizon H = 18, k = 8: max Q = 0.502 (rho 1/2), 0.223 (rho 4/7)')
    check('S476-3', g[('B32P', '1/2', 8, 18)] > 0.8 and g[('B32P', '1/2', 8, 18)] > g[('B32P', '1/2', 8, 12)],
          f'lethal: ghost relay B32P stays high and RISES with H (k = 8: {g[("B32P","1/2",8,12)]:.3f} -> {g[("B32P","1/2",8,18)]:.3f}); never under the 0.8 bar')
    a = J('horizonfree476', 'raw', 'ana.json')
    b32 = a['B32']['8,18,0']['max'] if '8,18,0' in a['B32'] else None
    check('S476-4', b32 is not None and len(b32) >= 5 and max(b32) <= 0.51,
          'stored: B32 sliding Q_8(H = 18) stays <= 0.51 at every start depth recorded')

# ---------------------------------------------------------------- 477
def zlive(d_max, rho):
    """exact Z_d(rho^2) and Z_d(rho^4) on the B32 digit tree (root image 0, phase 9^d, coin (3 - z) mod 4, children c, c + 4)"""
    lvl = {0: Fr(1)}; out = []
    lv4 = {0: Fr(1)}
    for d in range(d_max + 1):
        out.append((sum(lvl.values()), sum(lv4.values())))
        nl, n4 = {}, {}
        for z, w in lvl.items():
            c = (3 - z) % 4
            for t in (c, c + 4):
                zz = step(z + t * 9**d, 5, 9); pc = bin(t).count('1')
                nl[zz] = nl.get(zz, 0) + w * rho**(2*pc); n4[zz] = n4.get(zz, 0) + lv4[z] * rho**(4*pc)
        lvl, lv4 = nl, n4
    return out
def s477():
    print('=== S477  rho^4 shot bound, trunk split, calendar (rho4shot477)')
    st = [tuple(map(float, l.split()[2:4])) for l in open(P('rho4shot477', 'raw', 'bound_B32_1-2.txt')) if l.startswith('Z ')]
    lz = zlive(9, Fr(1, 2))
    ok = all(abs(float(a) - b) <= 1e-12 * max(1, b) and abs(float(c) - e) <= 1e-12 * max(1, e) for (a, c), (b, e) in zip(lz, st))
    check('S477-1', ok and len(st) >= 10, 'live: exact Z_d(rho^2), Z_d(rho^4) on the B32 tree, d = 0..9, match the stored C run (Z_1 = 5/64, 17/4096)')
    a = J('rho4shot477', 'raw', 'ana.json')
    rows = [r for v in a.values() for r in v['rows']]
    check('S477-2', len(rows) >= 700 and all(r['shot'] <= r['bound'] * (1 + 1e-12) for r in rows),
          f'stored: shot <= 2 (maxdev / g_j) / sqrt(N_d) at {len(rows)}/{len(rows)} points')
    nr = a['B32_1-2']['nrate']; nrp = a['B32P_1-2']['nrate']
    check('S477-3', 1.25 < nr < 1.35 and nrp < nr, f'stored: B32 ball count grows x{nr:.3f}/level (bound shrinks x{nr**-0.5:.3f}); ghost B32P slower (x{nrp:.3f})')
    txt = open(P('rho4shot477', 'raw', 'E1.txt')).read()
    m = re.search(r'r0 = 4: deep bulk sum\|cross\| = ([\d.]+) .*?worst single point deep sum\|cross\|/shot\^2 = ([\d.]+)', txt)
    check('S477-4', m and float(m.group(1)) < 1.2 and float(m.group(2)) < 3.5,
          f'stored: trunk cut at r0 = 4 leaves pooled deep sum|cross| = {m.group(1) if m else "?"} shot units, worst point {m.group(2) if m else "?"}')
    c = J('rho4shot477', 'raw', 'E2_calendar.json')
    ok = all(v['period_is_8j'] and v['phase_sum_zero'] for rel in c.values() for v in rel.values() if isinstance(v, dict) and 'period' in v)
    per5 = c['B32']['5']['period'] if '5' in c['B32'] else None
    check('S477-5', ok and per5 == 32768, f'stored: age-j calendar is exact, period 8^j (age 5: {per5}), phases sum to zero, all three relays')

# ---------------------------------------------------------------- 478
def budget_walk(W):
    n = 0; pre = 0; st = [(0, 0, 0, 0)]
    while st:
        z, d, cost, run = st.pop(); n += 1; c = (3 - z) % 4
        for t in (c, c + 4):
            nc = cost + bin(t).count('1')
            if nc > W: continue
            zz = step(z + t * 9**d, 5, 9)
            if t == 0: st.append((zz, d + 1, nc, run + 1))
            else: pre = max(pre, run); st.append((zz, d + 1, nc, 0))
    return n, pre
def s478():
    print('=== S478  pre-seam zero-run caps and tau_m* (freecap8_478)')
    mk = {}
    for f in ('E1_ladder_K1_34.txt', 'E1_ladder_K35plus.txt'):
        for l in open(P('freecarry447', 'raw', f)):
            m = re.match(r'K (\d+) m_K (\d+)', l)
            if m: mk[int(m.group(1))] = int(m.group(2))
    def ksize(d):
        zmax = (9**d * (8**d + 8)) // 8**d - 9; k = 0
        while k + 1 in mk and mk[k + 1] <= zmax: k += 1
        return k
    a = J('freecap8_478', 'raw', 'ana.json')
    ks = [ksize(d) for d in range(1, 9)]
    check('S478-1', ks == [1, 3, 5, 5, 8, 9, 10, 15] and all(a['ksize'][str(d)] == ksize(d) for d in range(0, 31)),
          f'live: proved size cap k_size(d) from the exact free-run ladder, d = 1..8: {ks}; matches stored d = 0..30')
    caps = {c['W']: c for c in a['caps']}
    live = {W: budget_walk(W) for W in (8, 10, 12, 14, 16, 18)}
    check('S478-2', all(live[W] == (caps[W]['nodes'], caps[W]['premax']) for W in live),
          'live: exhaustive budget-tree walk W = 8..18 reproduces node counts and pre-seam caps ' + str({W: live[W][1] for W in live}))
    Ws = sorted(caps)
    check('S478-3', caps[46]['premax'] == 16 and all(caps[W]['premax'] <= 8 for W in Ws if W <= 28) and all(caps[Ws[i]]['premax'] <= caps[Ws[i + 1]]['premax'] for i in range(len(Ws) - 1)),
          'stored: exhaustive cap is monotone in W, <= 8 through W = 28, and 16 at W = 46 (every input of weight <= 46)')
    viol = [(c['W'], d, k) for c in a['caps'] for d, k in enumerate(c['bydepth']) if d <= 30 and k > a['ksize'][str(d)]]
    check('S478-4', not viol, 'stored vs proved: no by-depth exhaustive cap exceeds the size cap k_size(d)')
    al = a['allsat']; mx = max(x['premax'] for x in al)
    check('S478-5', mx == 10 and sorted(x['m'] for x in al if x['premax'] == 10) == [58, 59] and [x['m'] for x in al] == list(range(35, 79)),
          'stored: over ALL optimal inputs, m = 35..78, the longest pre-seam zero run is 10 (m = 58, 59); the old "<= 8" was a witness artifact')
    cert = a['cert']; tau = {}
    for e in cert:
        if e['found'] == 'yes': tau[e['m']] = e['weight']
    wit = [e for e in cert if e['digits']]
    wl = all(bin(sum(t * 8**i for i, t in enumerate(e['digits']))).count('1') == e['weight'] and
             freelen(sum(t * 8**i for i, t in enumerate(e['digits'])), 5, 9, 500) >= e['m'] for e in wit)
    check('S478-6', wl and len(wit) == 2, 'live: the SAT witnesses for m = 81 (weight 50) and m = 82 (weight 51) are replayed: right weight, survive m free steps')
    inc = {int(l.split()[0]): int(l.split()[1]) for l in open(P('freecap8_478', 'raw', 'incumbents_frontslice370.txt')) if l.strip() and l.split()[0].isdigit()}
    unsat = all(e['ok'] == 'OK' for e in cert)
    check('S478-7', unsat and [x[1] for x in J('freecap8_478', 'raw', 'E1_certified.json')] == [50, 50, 50, 51] and all(inc.get(m) == w for m, w in J('freecap8_478', 'raw', 'E1_certified.json')),
          'stored: independent certifier gives tau_79..82 = 50, 50, 50, 51 (UNSAT legs all OK), matching the archive incumbents')
    hz = max(m for m, _ in J('freecap8_478', 'raw', 'E1_certified.json'))
    capline = 'CAP' in open(P('freecap8_478', 'raw', 'E1_cert_m79_86.txt')).read()
    check('S478-8', hz == 82 and capline, f'honesty: the independent tau horizon is m = {hz}, not 86 (the run hit its start deadline before m = 83; recorded as a CAP line). m = 83..86 stay OPEN')

# ---------------------------------------------------------------- 479
def s479():
    print('=== S479  F_K switch cube and ghost lattice (aperiodic479)')
    ok = True
    for nm, (e3, e7) in RELAYS.items():
        for K in range(2, 11):
            cb, D, M = cube(e3, e7, K); ok &= cb == set(classes(e3, e7, K)) and (sum(D) + (e7 - e3)) % 8**(K - 1) == 0
    check('S479-1', ok, 'live: F_K = r_0 + sum eps_j D_j mod 2^(3K-1), D_j = -(e7-e3) 8^j 9^-(j+1), K = 2..10, four relays; generators sum to -(e7-e3) mod 8^(K-1)')
    good = tot = 0; hull = True
    for nm, (e3, e7) in RELAYS.items():
        for K in range(1, 9):
            den = 9**K - 8**K
            for w in itertools.product((0, 1), repeat=K):
                Cw = sum((e7 if w[t] else e3) * 9**(K - 1 - t) * 8**t for t in range(K)); ys = Fr(-Cw, den)
                hull &= min(-e3, -e7) <= ys <= max(-e3, -e7)
                u = (-Cw * pow(den, -1, 8**K)) % 8**K; y = u; okw = True
                for t in range(K):
                    if y % 8 != (7 if w[t] else 3): okw = False; break
                    y = step(y, e3, e7)
                tot += 1; good += okw and 9**K * u + Cw == 8**K * y and Fr(y) == Fr(9, 8)**K * (u - ys) + ys
    check('S479-2', good == tot and hull, f'live: ghost lattice identity 9^K u + C_w = 8^K u_K, u = y*_w mod 8^K, u_K = (9/8)^K (u - y*) + y*, on {good}/{tot} words (K <= 8, four relays); y*_w in the hull')
    ok = True; det = []
    for nm in ('B32', 'p5p1', 'gap12'):
        e3, e7 = RELAYS[nm]
        for K in range(3, 13):
            s, _, M = cube(e3, e7, K); s = sorted(s)
            gaps = [(s[i + 1] - s[i], s[i]) for i in range(len(s) - 1)]
            g, lo = min(gaps); ok &= g == abs(e7 - e3) and {lo, lo + g} == {(-e3) % M, (-e7) % M}
    check('S479-3', ok, 'live: overall min gap of F_K is exactly |e7 - e3| (4, 4, 12), achieved only by the two ghost shadows -e3, -e7 mod 2^(3K-1), K = 3..12')
    ok = True
    for nm in ('B32', 'p5p1', 'gap12'):
        e3, e7 = RELAYS[nm]
        for K in range(2, 11):
            for r in cube(e3, e7, K)[0]:
                e = e3 if r % 8 == 3 else e7; a = 0; y = r
                while a < K - 1 and y % 8 == r % 8: y = step(y, e3, e7); a += 1
                ok &= (r + e) % 8**a == 0 and r + e >= 4 * 8**a
    check('S479-4', ok, 'live: initial-run law: a word opening with a equal letters (constant e) (a <= K - 1) has r + e = 0 mod 8^a and r + e >= 4 * 8^a, K <= 10')
    ok = all(sorted(cube(5, 1, K)[0]) == sorted((x + 4) % (1 << (3*K - 1)) for x in cube(5, 9, K)[0]) for K in range(2, 12))
    check('S479-5', ok, 'live: letter-swap conjugacy y -> y + 4 maps F_K(+5,+9) onto F_K(+5,+1), K = 2..11')
    ok = all(min(cube(5, -7, K)[0]) == 7 for K in range(3, 12))
    gb = all(sorted(b - a for a, b in zip(sorted(cube(5, -7, K)[0]), sorted(cube(5, -7, K)[0])[1:])) ==
             sorted(b - a for a, b in zip(sorted(cube(5, 17, K)[0]), sorted(cube(5, 17, K)[0])[1:])) for K in range(3, 10))
    check('S479-6', ok and not gb, 'lethal: B32P has min F_K = 7 (its positive ghost) for every K = 3..11; gap multisets differ from gap12 (the ghost moves r_0, not just the spacing)')
    txt = open(P('aperiodic479', 'raw', 'E1.txt')).read()
    sl = [float(x) for x in re.findall(r'bulk min gap slope log2 ~ ([\d.]+)', txt)]
    check('S479-7', len(sl) == 4 and all(1.38 < x < 1.50 for x in sl), f'stored: bulk min-gap slope {sl} sits on the cube count log2(8/3) = 1.415, K <= 23')

# ---------------------------------------------------------------- lethal mutations
def lethal(lad):
    print('=== LETHAL  mutated inputs must be caught')
    e3, e7 = 5, 9; K = 7
    s, D, M = cube(e3, e7, K); bad = {(x + 8**(K - 1)) % M for x in s}
    check('L-1', bad != set(classes(e3, e7, K)), 'a cube shifted by 8^(K-1) is NOT F_K (the cube test can fail)')
    D2 = [(-(e7 - e3) * 8**j * pow(9, -j, M)) % M for j in range(K - 1)]
    check('L-2', (sum(D2) + (e7 - e3)) % 8**(K - 1) != 0, 'generators with the wrong 9-power fail the generator-sum identity')
    m46 = lad[46]
    check('L-3', freelen(m46 - 8, 5, 17, 200) < 46 and freelen(m46 + 2, 5, 17, 200) == 0, 'perturbed m_46 (minus 8, plus 2) does not survive 46 gap-12 steps')
    w = J('freecap8_478', 'raw', 'ana.json')['cert']; dg = next(e for e in w if e['m'] == 81)['digits'][:]
    dg[5] ^= 1
    check('L-4', freelen(sum(t * 8**i for i, t in enumerate(dg)), 5, 9, 500) < 81, 'flipping one bit of the m = 81 witness kills it before 81 steps')
    check('L-5', budget_walk(12) != budget_walk(14), 'budget walk distinguishes W = 12 from W = 14 (cap table is not a constant)')
    Cw = 5 * 9 + 9 * 8; u_bad = (-Cw * pow(9**2 - 8**2, -1, 64)) % 64 + 1
    check('L-6', not (step(step(u_bad, 5, 9), 5, 9) * 64 == 81 * u_bad + Cw and u_bad % 8 == 3), 'u off by one breaks the ghost lattice identity')

# ---------------------------------------------------------------- archive
def archive(full):
    print('=== ARCHIVE  per-build verifiers and (optionally) the Key 5.0 arena')
    for b, n in (('cofactor475', 16), ('horizonfree476', 17), ('rho4shot477', 28), ('freecap8_478', 14), ('aperiodic479', 24)):
        t = open(P(b, 'raw', 'verify.txt')).read()
        np_ = len(re.findall(r'^\[PASS\]', t, re.M)); nf = len(re.findall(r'^\[FAIL\]', t, re.M))
        check(f'A-{b[-3:]}', np_ >= n and nf == 0, f'{b}/raw/verify.txt: {np_} PASS, {nf} FAIL')
    if full:
        r = subprocess.run([sys.executable, '-I', '-B', P('key5arena450', 'scripts', 'key5_arena.py'), '--verify'], capture_output=True, text=True, timeout=600)
        m = re.search(r'KEY 5.0 ARENA: (\d+)/(\d+) passed', r.stdout)
        check('A-key5', m and m.group(1) == m.group(2), f'Key 5.0 arena re-run: {m.group(0) if m else "no score line"}')
        for b in ('cofactor475/build475.md', 'horizonfree476/build476.md', 'rho4shot477/build477.md', 'freecap8_478/build478.md', 'aperiodic479/build479.md'):
            r = subprocess.run([sys.executable, '-I', '-B', P('reposync411', 'scripts', 'namescan411.py'), P(b)], capture_output=True, text=True)
            check('A-name-' + b.split('/')[0][-3:], ' 0 hits' in r.stdout, f'namescan {b}: {r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "?"}')

def main():
    full = '--full' in sys.argv
    if '--verify' not in sys.argv: print(__doc__); return
    lad = s475(); s476(); s477(); s478(); s479(); lethal(lad); archive(full)
    cpu = time.process_time() - CPU0
    check('T-TIME', cpu < 30, f'referee CPU {cpu:.2f} s < 30 s (wall {time.time() - W0:.2f} s)')
    p = sum(r[1] for r in R)
    print(f'\nKEY 5.5 SEAM CHECK: {p}/{len(R)} passed')
    sys.exit(0 if p == len(R) else 1)
if __name__ == '__main__': main()
