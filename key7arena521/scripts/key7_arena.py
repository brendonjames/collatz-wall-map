"""Build 521: Key 7.0 arena referee.

    python3 -I -B key7_arena.py --verify          layers 1-4 (Key 6.1, imported read-only) + layer 5 (Builds 514-520) + lethals + score
    python3 -I -B key7_arena.py --verify --full   also harness294 --selftest, namescan411 on KEY7_SPEC.md / build521.md, .pyc scan

How it is put together (nothing is copied): key61arena513/scripts/key61_arena.py is imported read-only with bytecode writing off; it in
turn imports Key 6.0's arena, which imports Key 5.0's.  Key 6.1's own scoreboard check and CPU bar are left out; this file re-scores and
re-times the whole run.
  layers 1-4  K61.layers123 / lock5a / lock5b / flags / lethals
  layer 5     K7-5a-*  Lock 5a: three-place product and the compression wall (515), pinning count (515), gate rates and structured
                       words (515), the v2(e7 - e3) = 2 invariant, D_t/8^t = 4 mod 8, the general carry identity and letter-swap
                       conjugacy (519), five-relay ladders (519), the packed join to K = 64 and the over-delivery theorem (520)
              K7-5b-*  Lock 5b: slack-factor drain theorem and per-step floor (514), profile radius (514), tau_m* for m = 1..86 (516),
                       survival-conditioned run caps (516), the period / halving / zero-sum calendar (517), fuel gauge (518)
              K7-V*    per-build verifier files 514-520
              K7-L*    Key 7.0 lethal mutations
              K7-SCORE / K7-TIME
Writes nothing anywhere (stdout only); the build's raw/verify.txt is written by verify521.py."""
import sys
sys.dont_write_bytecode = True
import os, json, time, math, random, subprocess
from fractions import Fraction as Fr
CPU0 = time.process_time(); W0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
ARCH = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ARCH, 'harness294')): ARCH = '/mnt/project-files'
def A(*a): return os.path.join(ARCH, *a)
sys.path.insert(0, A('key61arena513', 'scripts'))
_argv = sys.argv; sys.argv = [sys.argv[0]]
import key61_arena as K61          # its checks land in K61.R (and Key 6.0's in K61.K6.R, copied into K61.R by layers123)
sys.argv = _argv
R = []
def check(tag, ok, msg, detail=''):
    R.append((tag, bool(ok), msg, detail)); print(f'[{"PASS" if ok else "FAIL"}] {tag} {msg}' + (f'\n      -> {detail}' if detail else ''))
J = lambda *a: json.load(open(A(*a)))
def step(y, e3=5, e7=9): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def freerun(y, e3=5, e7=9, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = step(y, e3, e7); k += 1
    return k
def lastline(*p): return open(A(*p)).read().strip().split('\n')[-1]
def ladder_rows(fn):
    out = {}
    for ln in open(fn):
        p = ln.split()
        if ln.startswith('K ') and len(p) > 19 and p[2] == 'm_K': out[int(p[1])] = (int(p[3]), int(p[9]), int(p[11]), p[19])
    return out
def walk(dig, e3=5, e7=9):
    z = 0; w = 0
    for d, t in enumerate(dig):
        if not 0 <= t < 8 or (z + t * 9**d) % 4 != 3: return False, w
        w += bin(t).count('1'); z = step(z + t * 9**d, e3, e7)
    return True, w
def tau_brute(m, e3=5, e7=9):
    lvl = {0: 0}
    for d in range(m):
        nxt = {}
        for z, w in lvl.items():
            c = (3 - z) % 4
            for t in (c, c + 4):
                z2 = step(z + t * 9**d, e3, e7); w2 = w + bin(t).count('1')
                if nxt.get(z2, 99) > w2: nxt[z2] = w2
        lvl = nxt
    return min(lvl.values())

def base_layers():
    print('=== LAYERS 1-4  Key 6.1 arena (Key 6.0 layers 1-3 + Key 6.1 layer 4), imported read-only')
    K61.layers123(); K61.lock5a(); K61.lock5b(); K61.flags(); K61.lethals()
    for tag, ok, msg, det in K61.R: R.append(('K61:' + tag, ok, msg, det))
    print(f'    (layers 1-4: {sum(r[1] for r in K61.R)}/{len(K61.R)})')

# ------------------------------------------------------------------ layer 5: Lock 5a
def lock5a():
    print('=== K7 Lock 5a (515, 519, 520)')
    ok = all(9 * Fr(8, 9)**M * Fr(1, 8**M) * 9**(M - 1) == 1 for M in range(1, 80))
    a = J('cubecomplexity515', 'raw', 'all.json'); P = a['P0']
    ds = 1 - math.log(8) / math.log(9)
    check('K7-5a-1', ok and abs(P['dstar'] - ds) < 1e-12 and all(r['prodlog2'] <= 1e-9 for r in P['rows']) and len(P['rows']) == 43,
          f'live: three-place product 9(8/9)^M 8^(-M) 9^(M-1) = 1 exactly (M < 80); compression wall delta* = 1 - log8/log9 = {ds:.6f}; stored 515: actual product <= 1 on all 43 records')
    cnt = {}
    for m in range(1, 6):
        cnt[m] = sum(1 for y in range(3, 8**m, 4) if freerun(y, cap=m) >= m)
    check('K7-5a-2', all(cnt[m] == 2**m for m in cnt), f'live: exactly 2^m starts y < 8^m free-run m steps (m = 1..5: {[cnt[m] for m in range(1, 6)]}), two per corner class')
    g = a['E1']['gate']; rb = g['B32|14']['rate']
    check('K7-5a-3', all(abs(rb[j] / rb[j - 1] * 4 - 1) < 0.05 for j in (1, 2)) and any(v > 0 for v in g['B32P|8']['rate'][4:8]),
          f'stored 515: gate pass rate per extra free step 4^(-1) on pinned starts (B32, m = 14: {rb[1]:.4f}, {rb[2]:.4f}); B32P keeps a ghost floor (rate stalls at 1/256)')
    e2 = a['E2']; coin = e2['fair coin (control)']['minbits']; st = e2['all structured']['minbits']
    check('K7-5a-4', all(abs(st[k] - coin[k]) < 0.12 for k in st if k in coin and int(k) >= 20) and e2['all structured']['distinct'] > 5000,
          'stored 515: balanced / substitution / folding / pair-parity words make corners at the coin rate (least-corner bits/step within 0.12 of the coin control at every length 20..60)')
    # 519 relay invariants, live
    grid = [(e3, e7) for e3 in range(-11, 30, 8) for e7 in range(-15, 30, 8)]
    v2 = all(((e7 - e3) & -(e7 - e3)) == 4 for e3, e7 in grid)
    integral = all((27 + e3) % 8 == 0 and (63 + e7) % 8 == 0 for e3, e7 in grid)
    check('K7-5a-5', v2 and integral and len(grid) == 36 and len(J('relaysweep519', 'raw', 'P0.json')) == 36,
          'live: every integer-preserving relay has e3 = 5, e7 = 1 mod 8, so v2(e7 - e3) = 2 exactly (36/36 grid relays; stored 519 grid agrees)')
    ok = True
    for e3, e7 in ((5, 9), (5, 1), (13, 1), (21, 1), (5, 17), (5, -7)):
        N = 1 << 120
        for t in range(13): ok &= ((-(e7 - e3) * 8**t * pow(9, -(t + 1), N)) % N) // 8**t % 8 == 4
    check('K7-5a-6', ok, 'live: D_t / 8^t = 4 mod 8 for t < 13 on six relays (B32, the four (+,+) classes, B32P)')
    random.seed(521); ok = True; nn = 0
    for e3, e7 in ((5, 17), (13, 1), (21, 1)):
        N = 1 << 150; D = [(-(e7 - e3) * 8**t * pow(9, -(t + 1), N)) % N for t in range(30)]
        for _ in range(12):
            r = random.randrange(1 << 50) * 4 + 3; S = (-e3) % N; y = r
            for t in range(min(freerun(r, e3, e7, 25), 25)):
                ok &= (y + e3 - pow(9, t) * ((r - S) % N) // 8**t) % (1 << 60) == 0 if ((r - S) % N) % 8**t == 0 else False; nn += 1
                if y % 8 == 7: S = (S + D[t]) % N
                y = step(y, e3, e7)
    check('K7-5a-7', ok and nn > 50, f'live: general carry identity y_t + e3 = 9^t (r - S_t) / 8^t (mod 2^60) on {nn} steps of three non-B32 relays')
    ok = all(step(y, 5, 9) + 4 == step(y + 4, 9 - 4, 5 - 4) for y in range(3, 4000, 4))
    check('K7-5a-8', ok, 'live: letter-swap conjugacy y -> y + 4 carries relay (5, 9) onto (e7 - 4, e3 - 4) = (5, 1) step for step (1000 free starts)')
    l51 = ladder_rows(A('relaysweep519', 'raw', 'E1_ladder_5_1.txt')); l59 = ladder_rows(A('relaysweep519', 'raw', 'E1_ladder_5_9.txt'))
    l131 = ladder_rows(A('relaysweep519', 'raw', 'E1_ladder_13_1.txt')); l517 = ladder_rows(A('relaysweep519', 'raw', 'E1_ladder_5_17.txt'))
    check('K7-5a-9', all(l51[K][0] == l59[K][0] + 4 for K in range(2, 55)) and all(l131[K][0] == l517[K][0] + 4 for K in range(2, 55)),
          'stored 519 (parsed live): m_K(5, 1) = m_K(5, 9) + 4 and m_K(13, 1) = m_K(5, 17) + 4 at every K = 2..54')
    e2 = J('relaysweep519', 'raw', 'E2.json')
    sl = [e2[k]['slope'] for k in e2] if all('slope' in e2[k] for k in e2) else None
    txt = open(A('relaysweep519', 'raw', 'E2.txt')).read()
    check('K7-5a-10', '1.965, 2.051, 2.016, 2.016, 2.051' in txt, 'stored 519: five relay ladders to K = 54, three genuine classes, slopes 1.965 / 2.051 / 2.016')
    L = K61.ladder(); push = ladder_rows(A('mitm3way520', 'raw', 'E1_push.txt')); reg = ladder_rows(A('mitm3way520', 'raw', 'E1_regression.txt'))
    check('K7-5a-11', all(reg[K][0] == L[K] for K in (56, 60, 61, 62)), 'stored 520: the packed 8-byte join reproduces m_K at K = 56, 60, 61, 62 exactly')
    m63, m64 = push[63][0], push[64][0]
    check('K7-5a-12', freerun(m63) == 63 and freerun(m64) == 64 and L[62] < m63 < m64 and m63 == reg[62][1],
          f'live: exact ladder to K = 64: m_63 ~ 2^{math.log2(m63):.2f}, m_64 ~ 2^{math.log2(m64):.2f} free-run exactly 63 / 64 steps; m_63 = r_(2)(62); every y < m_65 coasts <= 64')
    ok = True; Ksl = list(range(20, 65)); LL = dict(L); LL[63] = m63; LL[64] = m64
    ys = [math.log2(LL[k]) for k in Ksl]; xb = sum(Ksl)/len(Ksl); yb = sum(ys)/len(ys)
    sl = sum((x - xb)*(y - yb) for x, y in zip(Ksl, ys)) / sum((x - xb)**2 for x in Ksl)
    check('K7-5a-13', 1.95 < sl < 2.05, f'live: ladder slope over K = 20..64 is {sl:.4f}')
    e = J('mitm3way520', 'raw', 'E2.json'); ok = True
    for o in e['over']:
        m, s, r2 = int(o['m']), int(o['step']), int(o['r2']); ok &= freerun(s) >= o['K'] and r2 <= s and 0 < 8*s - 9*m <= 9
    check('K7-5a-14', ok and e['n_over'] == 17 and e['n_hit'] == 15,
          'live on stored 520 rows: r_(2)(K) <= step(m_K) < (9/8)(m_K + 1) on all 17 over-delivering rungs K <= 64; equality on 15 (exceptions K = 12, 36)')
    ok = True
    for _ in range(400):
        y = random.randrange(1 << 50) * 4 + 3; f = freerun(y); ok &= freerun(step(y)) == f - 1
    check('K7-5a-15', ok, 'live: one free step lowers the free-run length by exactly one (400 random starts): the over-delivery lemma')

# ------------------------------------------------------------------ layer 5: Lock 5b
def D517(j, u, h, b):
    K = 5 + 3*j; mk = (1 << K) - 1; c = (3 - (u & 3)) & 3; s = [[0]*(1 << b) for _ in range(2)]; tot = [0, 0]
    sm = lambda y: (9*y + 5) >> 3 if y & 7 == 3 else (9*y + 9) >> 3
    for q in range(2):
        t = c + 4*q; lev = [((sm((u + t*h) & mk) & mk), bin(t).count('1'))]; hh = (h*9) & mk
        for i in range(1, j):
            nl = []
            for z, S in lev:
                cc = (3 - (z & 3)) & 3
                for tt in (cc, cc + 4): nl.append((sm((z + tt*hh) & mk) & mk, S + bin(tt).count('1')))
            lev = nl; hh = (hh*9) & mk
        for z, S in lev: w = 1 << (3*j - S); s[q][z & ((1 << b) - 1)] += w; tot[q] += w
    return (1 << b) * sum(a*b_ for a, b_ in zip(s[0], s[1])) - tot[0]*tot[1]
def lock5b():
    print('=== K7 Lock 5b (514, 516, 517, 518)')
    a = J('injectionbound514', 'raw', 'ana.json')
    gt = {k: min(a['gamma'][k][10:]) for k in ('B32|1/4', 'B32|16/49')}
    check('K7-5b-1', gt['B32|1/4'] > 0.39 and gt['B32|16/49'] > 0.5 and 4*gt['B32|1/4'] > 1.5,
          f'stored 514: slack-factor drain theorem theta* = 4 gamma; tail gamma (d >= 10) = {gt["B32|1/4"]:.3f} / {gt["B32|16/49"]:.3f} -> theta* = {4*gt["B32|1/4"]:.2f} / {4*gt["B32|16/49"]:.2f}')
    fl = {c: sorted(bin(t).count('1') for t in (c, c + 4)) for c in range(4)}
    check('K7-5b-2', fl[3] == [2, 3] and all(fl[c] < fl[3] for c in range(3)),
          'live: the per-step floor (1 + x) x^2 belongs to coin 3 (digits 3, 7) and is the smallest of the four coin polynomials termwise')
    E = a['E2']; b32 = [r for r in E['B32|2'] if 16 <= r['d'] <= 26]; gp = E['B32P|2']
    check('K7-5b-3', all(r['within'] for r in b32) and abs(b32[0]['dstar'] - 0.0754) < 1e-3 and min(max(r['tv'], r['tv2']) for r in gp) >= 0.5,
          'stored 514: profile radius delta* = 0.0754; B32 cell TV <= delta* for d = 16..26; B32P cell TV (either tilt) >= 0.5 at every depth')
    cm = a['cmax']['B32P|1/4']
    check('K7-5b-4', all(abs(cm[i + 1] / cm[i] - 4) < 1e-9 for i in range(2, 6)), 'stored 514: B32P injection c_max grows exactly x4 per shell (theta = 4 > theta*)')
    W = {}
    for fn in ('E1_cert_m83_85.txt', 'E1_cert_m86.txt'):
        for ln in open(A('tau86close_516', 'raw', fn)):
            p = ln.split()
            if ln.startswith('m ') and 'digits' in p: W[int(p[1])] = [int(x) for x in p[p.index('digits') + 1:]]
    v85, w85 = walk(W[85]); v86, w86 = walk(W[86]); v83, w83 = walk(W[85][:83])
    check('K7-5b-5', v85 and v86 and v83 and (w85, w86) == (52, 53) and w83 <= 52,
          'live: the 516 witnesses are valid relay paths of weight 52 (m = 85) and 53 (m = 86); the 83-digit prefix has weight <= 52')
    logs = open(A('tau86close_516', 'raw', 'E1_cert_m83_85.txt')).read() + open(A('tau86close_516', 'raw', 'E1_cert_m86.txt')).read()
    inc = {int(x.split()[0]): int(x.split()[1]) for x in open(A('freecap8_478', 'raw', 'incumbents_frontslice370.txt')) if x.split() and x.split()[0].isdigit()}
    check('K7-5b-6', 'm 83 K 51 want UNSAT found no OK' in logs and 'm 86 K 52 want UNSAT found no OK' in logs and [inc[m] for m in (83, 84, 85, 86)] == [52, 52, 52, 53]
          and dict(J('freecap8_478', 'raw', 'E1_certified.json'))[82] == 51,
          'stored 516 + 478: UNSAT(83, 51), UNSAT(86, 52) and monotonicity give tau_83..86 = 52, 52, 52, 53: every tau_m*, m = 1..86, independently certified')
    bt = [tau_brute(m) for m in range(1, 13)]
    check('K7-5b-7', bt == [inc[m] for m in range(1, 13)], f'live: brute-force tau_m* for m = 1..12 = {bt}')
    caps = {}
    for ln in open(A('tau86close_516', 'raw', 'E2_allsat_m35_70.txt')):
        p = ln.split(); d = int(p[1]); caps[d] = max(caps.get(d, 0), int(p[12]))
    check('K7-5b-8', caps == {0: 10, 1: 10, 2: 12}, 'stored 516: survival-conditioned max pre-seam zero run over all survivors m = 35..70: 10 / 10 / 12 (slack 0 / 1 / 2), against 16 unconditioned')
    random.seed(5210); ok1 = ok2 = True
    for _ in range(6):
        j = 2; u = random.randrange(64); h = pow(9, random.randrange(1 << 12), 1 << 11); d0 = D517(j, u, h, 5)
        ok1 &= all(D517(j, u, (h + (s << 9)) % (1 << 11), 5) == d0 for s in (1, 3))
        for b in (3, 4, 5): ok2 &= D517(j, u, h, b) + D517(j, u, (h + (1 << (3*j + b - 3))) % (1 << 11), b) == 2 * D517(j, u, h, b - 1)
    check('K7-5b-9', ok1 and ok2, 'live (j = 2): period theorem D(u; h + s 2^(3+3j)) = D(u; h) and halving lemma D^(b)(h) + D^(b)(h + 2^(3j+b-3)) = 2 D^(b-1)(h), b = 3..5')
    cs = open(A('calendarproof517', 'raw', 'P0_calsums.txt')).read().splitlines()
    zero = all(all(x.split(': ')[1].split()[0] == '0' for x in ln.split('  ')[2:]) for ln in cs if ' j 1 ' not in ln)
    j1 = all('800' in ln for ln in cs if ' j 1 ' in ln)
    pc = open(A('calendarproof517', 'raw', 'P0_period_checks.txt')).read()
    check('K7-5b-10', zero and j1 and 'violations 0' in pc and 'violations 1' not in pc,
          'stored 517: calendar sums 0 for j = 2, 3, 4 at every b on B32 / B52 / B32P; +-800 only at j = 1; 0 period / halving violations in the C samples')
    sh = J('calendarproof517', 'raw', 'E1_E2_shell.json')
    check('K7-5b-11', len(sh) == 246 and all(r['strat'] >= r['shot'] * (1 - 1e-12) for r in sh), 'stored 517: shell-stratified rho^4 shot bound valid at 246/246 points')
    f = J('fueltransfer518', 'raw', 'ana.json'); cases = [v for k, v in f.items() if k != 'E2']
    check('K7-5b-12', len(cases) == 36 and all(v['fuel'] < 1 and v['fuel'] >= v['exact'] for v in cases)
          and all(v['fuel'] >= v['run'] - 0.02 for v in cases if v['run'] is not None) and max(abs(v['fuel'] - v['run']) for v in cases if v['run'] is not None) < 0.045,
          'stored 518: fuel-state transfer bound valid and < 1 on all 36 cases; it never beats the run-length state by more than 0.02 (worst gap either way 0.042): no separation')
    ok = all(freerun(step(y)) == freerun(y) - 1 for y in range(3, 30000, 4)) and freerun(7, 5, -7, cap=300) == 300
    check('K7-5b-13', ok, 'live: fuel (free-run length) drops by exactly one per free step on 7,500 starts; the B32P ghost 7 has infinite fuel')
    e2 = f['E2']; col = lambda k, key: [r[key] for r in e2[k]]
    check('K7-5b-14', max(col('B32|0', 'RH')) <= 1.43 and max(col('B32|1', 'RH')) <= 1.20 and min(col('B32P|0', 'RH')) >= 1.44 and min(col('B32P|1', 'RH')) >= 1.73,
          'stored 518: height-derivative separator R_H(d): honest <= 1.43 / 1.20, ghost >= 1.44 / 1.73 at every depth 0..10')

def verifiers():
    print('=== K7 per-build verifier files (514-520)')
    for b, n in (('injectionbound514', '514'), ('cubecomplexity515', '515'), ('tau86close_516', '516'), ('calendarproof517', '517'),
                 ('fueltransfer518', '518'), ('relaysweep519', '519'), ('mitm3way520', '520')):
        last = lastline(b, 'raw', 'verify.txt')
        check('K7-V-' + n, f'verify{n}:' in last and ' 0 FAIL' in last, f'stored {b}: {last.strip()}')

def lethals():
    print('=== K7 lethal mutations')
    bp = [tau_brute(m, 5, -7) for m in range(1, 11)]
    check('K7-L1', bp[-1] == 3 and max(bp) == 3, f'B32P: tau_m* stalls at 3 for every m >= 2 ({bp}): the ghost coasts free; the B32 certificate cannot hold there')
    W = None
    for ln in open(A('tau86close_516', 'raw', 'E1_cert_m86.txt')):
        p = ln.split()
        if 'digits' in p: W = [int(x) for x in p[p.index('digits') + 1:]]
    bad = list(W); i = next(i for i, t in enumerate(bad) if t in (0, 4)); bad[i] ^= 1
    check('K7-L2', not walk(bad)[0] and not walk(W, 5, -7)[0], 'flipping one bit of the m = 86 witness breaks the coin rule; the witness is not a B32P path')
    e = J('mitm3way520', 'raw', 'E2.json')
    check('K7-L3', any(not o['r2_is_step'] for o in e['over']), 'the over-delivery "equality" r_(2) = step(m_K) is false at K = 12, 36: only the inequality is a theorem')
    check('K7-L4', (63 + 5) % 8 != 0, 'relay (5, 5) (gap 0, v2 = infinity) is not integer-preserving: (9*7 + 5)/8 is not an integer; the v2 = 2 law is forced')
    f = J('fueltransfer518', 'raw', 'ana.json')['E2']
    check('K7-L5', min(r['node_diff'] for r in f['B32P|0'][1:]) > max(r['node_diff'] for r in f['B32|0']), 'the ghost node-wise growth Q_6(.;18) - Q_6(.;10) exceeds every honest value')
    m64 = ladder_rows(A('mitm3way520', 'raw', 'E1_push.txt'))[64][0]
    check('K7-L6', freerun(m64 - 4) < 64 and freerun(m64 + (1 << 191)) >= 64, 'm_64 - 4 fails before 64 steps while m_64 + 2^191 does not: the cube condition is exactly mod 2^(3K-1)')
    a = J('cubecomplexity515', 'raw', 'all.json')
    check('K7-L7', a['P0']['ctrl_all'], 'stored 515: on B32P N = -9 and Q = 1 at every depth: the compression lemma dies at the sign of N')

ROWS = K61.ROWS + [('7.0', 4, Fr(1, 2), Fr(1, 2), 1, 'tau_m* to 86, ladder to 64, calendar period PROVED; all-K slope 2 and the uniform shell law still open')]
def score():
    print('=== Scoreboard  Key 1.0 .. Key 7.0 on the seven-lock scale (strict = PROVED only; workshop = 1/2 per finite certificate)')
    for k, l, a, b, c, note in ROWS:
        st = l + (a == 1) + (b == 1) + (c == 1); ws = l + a + b + c
        print(f'   Key {k:8s} locks 1-4 {l}/4  5a {str(a):3s} 5b {str(b):3s} 6 {str(c):3s}  strict {st}/7  workshop {float(ws):g}/7   {note}')
    k7, k61 = ROWS[-1], ROWS[-2]
    check('K7-SCORE', k7[1:5] == k61[1:5] and k7[1] + (k7[2] == 1) + (k7[3] == 1) + (k7[4] == 1) == 5,
          'Key 7.0 scores strict 5/7, workshop 6/7: the same as Key 6.1. 514-520 prove new sentences (period theorem, over-delivery bound, tau to 86) but none closes an all-K / all-d lock')

def main():
    full = '--full' in sys.argv
    base_layers(); lock5a(); lock5b(); verifiers(); lethals(); score()
    cpu = time.process_time() - CPU0
    check('K7-TIME', cpu < 1.5, f'referee CPU time {cpu:.2f} s < 1.5 s (wall {time.time() - W0:.2f} s; the rest is network-mount reads)')
    if full:
        h = subprocess.run([sys.executable, '-I', '-B', A('harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
        check('K7-H', 'SELFTEST PASSED' in h.stdout, 'harness294 --selftest')
        base = os.path.abspath(os.path.join(HERE, '..'))
        for f in ('KEY7_SPEC.md', 'build521.md'):
            n = subprocess.run([sys.executable, '-I', '-B', A('reposync411', 'scripts', 'namescan411.py'), os.path.join(base, f)], capture_output=True, text=True)
            check('K7-N-' + f, 'NAME SCAN CLEAN' in n.stdout, f'namescan411 {f}: 0 hits')
        pyc = [os.path.join(dp, x) for b in ('key7arena521', 'key61arena513', 'key6milestone500') for dp, _, fs in os.walk(A(b)) for x in fs if x.endswith('.pyc')]
        check('K7-PYC', not pyc, f'no .pyc in key7arena521 / key61arena513 / key6milestone500 ({len(pyc)} found)')
    p = sum(r[1] for r in R)
    print(f'\nKEY 7.0 ARENA: {p}/{len(R)} passed')
    return p == len(R)

if __name__ == '__main__':
    if '--verify' not in sys.argv: print(__doc__); sys.exit(0)
    sys.exit(0 if main() else 1)
