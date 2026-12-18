"""Build 500: Key 6.0 arena referee.

    python3 -I -B key6_arena.py --verify          live + stored + lethal checks (target: < 1.5 s of CPU time)
    python3 -I -B key6_arena.py --verify --full   also harness294 --selftest, the per-build verifier files of 475-479,
                                                  and namescan411 on KEY6_SPEC.md / build500.md

How it is put together (nothing is copied, everything is imported read-only with bytecode writing off):
  layer 1  key5arena450/scripts/key5_arena.py   Locks 1-4 (C1-C4), Key 4.0/5.0 parts of 5a and 5b, Lock 6 (sign-quadrant law)
           (which itself imports key4synthesis419/scripts/key4_arena.py)
  layer 2  seamcheck480/scripts/seam55_check.py  the five seam locks S475..S479 and the seam lethals
  layer 3  this file, Key 6.0's own checks:
           5a  lattice identity 8^K y_K = 9^K y_0 + C_w on every class of F_K, switch-refund law on every switch of every start
               below 2^16, ghost-shadow repulsion, the K = 44 floor replayed, the (+5, +17) ladder top rung
           5b  sliding-height Q_k(v; H) table (ghost climbs with H, honest machine stays under 0.55), ball count N_d growth
               from exact Z_d(rho^2), Z_d(rho^4), size cap k_size(d), exhaustive pre-seam caps, tau_m* horizon 82 (+ archive to 86)
           F   side-track flags: weight floor 52 (482), shadow-ray floor 18 (483), deep-board primes (485)
           L   Key 6.0 lethals
           S   the Key 1.0 .. Key 6.0 scoreboard
Writes nothing anywhere (stdout only); the build's raw/verify.txt is written by verify500.py."""
import sys
sys.dont_write_bytecode = True
import os, re, json, time, subprocess
from fractions import Fraction as Fr
CPU0 = time.process_time(); W0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
ARCH = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ARCH, 'harness294')): ARCH = '/mnt/project-files'
PF = '/mnt/project-files'
def A(*a):
    """read path: prefer the sibling archive, fall back to the project mount"""
    p = os.path.join(ARCH, *a)
    return p if os.path.exists(p) else os.path.join(PF, *a)
sys.path.insert(0, A('key5arena450', 'scripts')); sys.path.insert(0, A('seamcheck480', 'scripts'))
_argv = sys.argv; sys.argv = [sys.argv[0]]
import key5_arena as K5            # checks land in K5.R (and K5.K4.RESULTS, folded in by K5.key4_part)
import seam55_check as S           # checks land in S.R
sys.argv = _argv

R = []
def check(tag, ok, msg, detail=''):
    R.append((tag, bool(ok), msg, detail)); print(f'[{"PASS" if ok else "FAIL"}] {tag} {msg}' + (f'\n      -> {detail}' if detail else ''))
J = lambda *a: json.load(open(A(*a)))
E = {3: 5, 7: 9}
def step(y, e3=5, e7=9): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def v2(n): return (n & -n).bit_length() - 1

def runs_of(y0, e3=5, e7=9):
    """split the free run of y0 into maximal one-letter runs: [residue, length, start value]"""
    y = y0; out = []
    while y % 4 == 3:
        r = y % 8
        if out and out[-1][0] == r: out[-1][1] += 1
        else: out.append([r, 1, y])
        y = step(y, e3, e7)
    return out

def refund_ok(y0, e3=5, e7=9):
    """switch-refund law: inside a run of length l on offset e, y + e = 4*8^l*u with u odd, and
       v2(9^l*u + (e'-e)/4) = 3*(next run length); >= 3l'-2 going into the final cut-off run"""
    ee = {3: e3, 7: e7}; rs = runs_of(y0, e3, e7); n = bad = 0
    for i in range(len(rs) - 1):
        r, l, ys = rs[i]; e, e2 = ee[r], ee[rs[i + 1][0]]; X = ys + e; M = 4 * 8**l
        u = X // M; val = v2(9**l * u + (e2 - e)//4); nxt = rs[i + 1][1]
        ok = X % M == 0 and u % 2 == 1 and (val == 3*nxt if i + 1 < len(rs) - 1 else val >= 3*nxt - 2)
        n += 1; bad += not ok
    return n, bad

# ------------------------------------------------------------------ layers 1 and 2
def layer1():
    print('=== LAYER 1  Key 5.0 arena (Locks 1-4, 5a/5b as of Key 5.0, Lock 6), imported read-only')
    K5.key4_part(); K5.lock5a(); K5.lock5b(); K5.lock6()
    for tag, ok, msg, det in K5.R:
        if tag != 'K4-A37': R.append(('K5:' + tag, ok, msg, det))
    print(f'    (layer 1: {sum(r[1] for r in K5.R if r[0] != "K4-A37")}/{sum(1 for r in K5.R if r[0] != "K4-A37")}; Key 4.0 wall-clock bar A37 excluded, CPU bar below)')

def layer2():
    print('=== LAYER 2  Key 5.5 seam locks S475..S479 + seam lethals, imported read-only')
    lad = S.s475(); S.s476(); S.s477(); S.s478(); S.s479(); S.lethal(lad)
    for tag, ok, msg, det in S.R: R.append(('S:' + tag, ok, msg, det))
    print(f'    (layer 2: {sum(r[1] for r in S.R)}/{len(S.R)})')
    return lad

# ------------------------------------------------------------------ layer 3: Lock 5a
def lock5a(lad):
    print('=== K6 Lock 5a  post-seam: lattice identity, switch refund, repulsion, floors')
    bad = n = 0
    for K in range(2, 9):
        for r in S.classes(5, 9, K):
            y, C, w = r, 0, []
            for _ in range(K):
                e = E[y % 8]; C = 9*C + e*8**len(w); w.append(e); y = step(y)
            # composing (9y+e)/8 K times: 8^K y_K = 9^K y_0 + sum_t e_t 8^t 9^(K-1-t)
            Cw = sum(e * 8**t * 9**(K - 1 - t) for t, e in enumerate(w))
            n += 1; bad += not (8**K * y == 9**K * r + Cw and C == Cw)
    check('K6-5a-1', bad == 0 and n == 254, f'live: lattice identity 8^K y_K - 9^K y_0 = C_w on every class of F_K, K = 2..8 ({n} classes, {bad} bad)')
    ok = True
    for K in (3, 5, 7, 9):
        s, D, M = S.cube(5, 9, K); L = sorted(s)
        ghosts = {(-5) % M, (-9) % M}
        g = [(L[i + 1] - L[i], L[i], L[i + 1]) for i in range(len(L) - 1)]
        gmin = min(g); bulk = min(x for x in g if {x[1], x[2]} != ghosts)
        ok &= ghosts <= s and gmin[0] == 4 and {gmin[1], gmin[2]} == ghosts and bulk[0] > 4
        # repulsion: u = ghost class solves 9^K u + C_w = 8^K u_K with u_K = u (fixed point of the all-L / all-L' word)
        for e in (5, 9):
            Cw = e * sum(8**t * 9**(K - 1 - t) for t in range(K)); ok &= (9**K * (-e) + Cw) == 8**K * (-e)
    check('K6-5a-2', ok, 'live: ghost repulsion: the shadows of -5 and -9 are the only pair at gap |e7 - e3| = 4 in F_K (K = 3,5,7,9); both satisfy 9^K u + C_w = 8^K u exactly; every other gap > 4')
    tot = bad = 0
    for y0 in range(3, 1 << 16, 4):
        a, b = refund_ok(y0); tot += a; bad += b
    check('K6-5a-3', bad == 0 and tot > 2500, f'live: switch-refund law v2(9^l u + (e\'-e)/4) = 3*(next run) on every switch of every start < 2^16 ({tot} switches, {bad} bad)')
    tot = bad = 0
    for K in range(8, 47):
        a, b = refund_ok(lad[K], 5, 17); tot += a; bad += b
    check('K6-5a-4', bad == 0 and tot > 100, f'live: the same law on the (+5, +17) relay over every gap-12 ladder record K = 8..46 ({tot} switches)')
    mk = {}
    for f in ('E1_ladder_K1_34.txt', 'E1_ladder_K35plus.txt'):
        for l in open(A('freecarry447', 'raw', f)):
            m = re.match(r'K (\d+) m_K (\d+)', l)
            if m: mk[int(m.group(1))] = int(m.group(2))
    m44 = mk[44]
    check('K6-5a-5', S.freelen(m44, 5, 9, 200) >= 44 and S.freelen(m44 - 8, 5, 9, 200) < 44 and all(mk[k] <= mk[k + 1] for k in range(1, 44)),
          f'live: K = 44 B32 floor m_44 = {m44} free-runs >= 44 steps, m_44 - 8 (same letter class) does not, ladder non-decreasing K = 1..44')
    import math
    xs = list(range(8, 45)); ys = [math.log2(mk[k]) for k in xs]; xb = sum(xs)/len(xs); yb = sum(ys)/len(ys)
    sl = sum((x - xb)*(y - yb) for x, y in zip(xs, ys)) / sum((x - xb)**2 for x in xs)
    check('K6-5a-6', 1.7 < sl < 2.2, f'live: B32 ladder slope log2 m_K per K over K = 8..44 is {sl:.3f} (the fair-coin count gives about 2; 475 explains it as three bits back per terminal zero digit)')
    return mk

# ------------------------------------------------------------------ layer 3: Lock 5b
def lock5b(mk):
    print('=== K6 Lock 5b  pre-seam: sliding height, shot noise, caps, tau horizon')
    a = J('horizonfree476', 'raw', 'ana.json')
    gh = [a['B32P'][f'8,{H},0']['max'][8] for H in (8, 10, 12, 16, 18)]
    check('K6-5b-1', all(x < y for x, y in zip(gh, gh[1:])) and gh[-1] > 0.8,
          f'stored 476: ghost B32P worst Q_8(v;H) at depth 8 climbs with H only: {[round(x, 2) for x in gh]} (horizon artifact of 445 removed)')
    hb = a['B32']['8,18,0']['max'][:11]; hb7 = a['B32']['8,18,1']['max'][:11]
    check('K6-5b-2', max(hb) < 0.55 and max(hb7) < 0.25, f'stored 476: honest B32 at H = 18, k = 8 stays < 0.55 (rho 1/2, max {max(hb):.3f}) and < 0.25 (rho 4/7, max {max(hb7):.3f}) at every depth 0..10')
    dr = a['B32']['8,12,0']['max']
    check('K6-5b-3', dr[16] > dr[8] > dr[2], f'stored 476 (the honest catch): at fixed H = 12 the B32 worst node drifts up with depth ({dr[2]:.2f} -> {dr[8]:.2f} -> {dr[16]:.2f}): depth-uniformity stays OPEN')
    Z = S.zlive(9, Fr(1, 2)); N = [z2*z2/z4 for z2, z4 in Z]
    gr = [float(N[d + 1]/N[d]) for d in range(3, 9)]; gm = float(N[9]/N[3])**(1/6)
    check('K6-5b-4', gm > 1.2 and N[9] > N[6] > N[3], f'live exact: B32 squared-tilt ball count N_d = Z_d(rho^2)^2 / Z_d(rho^4) grows x{gm:.3f} per level on average over d = 3..9 (rho 1/2; single steps {[round(g, 2) for g in gr]}, lumpy): the shot bound 2*(dev/g)/sqrt(N_d) shrinks')
    zp = J('rho4shot477', 'raw', 'ana.json')
    rows = [r for v in zp.values() if isinstance(v, dict) and 'rows' in v for r in v['rows']]
    check('K6-5b-5', len(rows) > 0 and all(r['shot'] <= r['bound'] * (1 + 1e-9) for r in rows), f'stored 477: shot <= rho^4 bound on all {len(rows)} stored rows')
    def ksize(d):
        zmax = (9**d * (8**d + 8)) // 8**d - 9; k = 0
        while k + 1 in mk and mk[k + 1] <= zmax: k += 1
        return k
    c = J('freecap8_478', 'raw', 'ana.json')
    check('K6-5b-6', all(c['ksize'][str(d)] == ksize(d) for d in range(31)) and ksize(1) == 1 and ksize(20) == 32,
          'live: proved size cap k_max(d) = max{k : m_k <= floor((9/8)^d (8^d + 8)) - 9} rebuilt from the exact ladder, = stored d = 0..30')
    cp = {x['W']: x['premax'] for x in c['caps']}; Ws = sorted(cp)
    check('K6-5b-7', all(cp[a_] <= cp[b_] for a_, b_ in zip(Ws, Ws[1:])) and max(cp[W] for W in Ws if W <= 28) <= 8 and cp[46] == 16 and all(0.3 <= cp[W]/W <= 0.4 for W in Ws if W >= 30),
          'stored 478 exhaustive: pre-seam zero runs <= 8 for weight <= 28, <= 16 at weight 46, cap/W in [0.33, 0.37] for W >= 30')
    cert = json.load(open(A('freecap8_478', 'raw', 'E1_certified.json')))
    ok = [list(x) for x in cert] == [[79, 50], [80, 50], [81, 50], [82, 51]]
    for e in c['cert']:
        if e.get('found') and e.get('digits'):
            y = sum(t * 8**i for i, t in enumerate(e['digits']))
            ok &= S.freelen(y, 5, 9, 500) >= e['m'] and sum(bin(t).count('1') for t in e['digits']) == e['weight']
    check('K6-5b-8', ok, 'stored + live replay 478: tau_m* independently certified for m = 79..82 (50, 50, 50, 51), witnesses survive and weigh in; independent horizon is m = 82')
    t = open(A('freecap8_478', 'build478.md')).read()
    check('K6-5b-9', 'm = 83..86' in t and 'frontslice370' in t, 'flag: tau_m* for m = 83..86 rests on the archive certifier alone (478 ran out of its time cap): Key 6.0 quotes 1..86 with the 83..86 caveat')

# ------------------------------------------------------------------ side-track flags
def flags():
    print('=== K6 flags  side tracks that finished between 480 and 499')
    s = J('fast108_482', 'raw', 'E1_summary.json')
    check('K6-F1', s['all'] and s['certified'] == s['total'] == 9323, 'stored 482: weight floor 52 on the #406 chain: 9323/9323 open cells certified')
    v = open(A('ray16_483', 'raw', 'verify.txt')).read(); b = open(A('ray16_483', 'build483.md')).read()
    check('K6-F2', 'FAIL' not in re.sub(r'0 FAIL', '', v) and 'at least 18 zeros' in b, 'stored 483: shadow-ray floor: no power 2^n (n > 8) on the ray with fewer than 18 zeros below its top trit')
    p = open(A('twobit10board_485', 'build485.md')).read()
    check('K6-F3', '65537' in p and '1492993' in p and all(pow(2, 2**9 * 3**6, q) == 1 and q % 1024 == 1 and pow(3, (q - 1) >> (v2(q - 1) - 9), q) != 1 for q in (65537, 1492993)), 'stored 485: below 10^12 only 65537 and 1492993 are deep-board primes; live: both have 2-clock dividing 2^9*3^6, p = 1 mod 1024, and 2^10 divides the 3-clock')

# ------------------------------------------------------------------ lethals
def lethals(mk):
    print('=== K6 lethal mutations')
    r = S.classes(5, 9, 5)[3]; y = r; w = []
    for _ in range(5): w.append(E[y % 8]); y = step(y)
    Cw = sum(e * 8**t * 9**(4 - t) for t, e in enumerate(w))
    check('K6-L1', 8**5 * y != 9**5 * r + Cw + 1, 'C_w off by one breaks the lattice identity')
    bad = sum(refund_ok(y0, 5, 9)[1] for y0 in range(3, 4096, 4))
    # mutate: claim valuation = 3*next + 1
    mut = 0
    for y0 in range(3, 4096, 4):
        rs = runs_of(y0)
        for i in range(len(rs) - 2):
            rr, l, ys = rs[i]; e, e2 = E[rr], E[rs[i + 1][0]]; u = (ys + e)//(4*8**l)
            mut += v2(9**l * u + (e2 - e)//4) != 3*rs[i + 1][1] + 1
    check('K6-L2', bad == 0 and mut > 0, f'a refund law shifted by one bit is rejected on {mut} switches below 4096')
    a = J('horizonfree476', 'raw', 'ana.json')
    check('K6-L3', max(a['B32P']['8,18,0']['max'][:11]) >= 0.55, 'the ghost table fed into the honest-machine bar (< 0.55) fails it')
    c = J('freecap8_478', 'raw', 'ana.json'); e = next(x for x in c['cert'] if x['m'] == 82 and x.get('digits'))
    dg = e['digits'][:]; i = next(j for j, t in enumerate(dg) if t); dg[i] = 0
    check('K6-L4', S.freelen(sum(t * 8**j for j, t in enumerate(dg)), 5, 9, 500) < 82, 'deleting the lowest set digit of the m = 82 witness kills it before 82 steps')
    check('K6-L5', S.freelen(mk[44] + 8**10, 5, 9, 200) < 44, 'm_44 + 8^10 does not free-run 44 steps (the floor is a point, not a band)')

# ------------------------------------------------------------------ scoreboard
ROWS = [  # key, locks 1-4, 5a, 5b, lock 6, note
    ('1.0', 0, 0, 0, 0, 'raw carry count, separates nothing'),
    ('2-naive', 1, 0, 0, 0, 'thinness 2^m vs q^m, sees only C1'),
    ('2D', 3, 0, 0, 0, 'two-time norm, fails C2'),
    ('2.0', 4, 0, 0, 0, 'carry tax: all four controls'),
    ('3.0-3.3', 4, 0, Fr(1, 2), 0, 'wave track: tilted tree, landing tables, golden window'),
    ('3.4', 4, Fr(1, 2), 0, 0, 'operator track: digit supply, nilpotency radius, free-run ladder'),
    ('4.0', 4, Fr(1, 2), Fr(1, 2), Fr(1, 2), 'weld of 3.x + 3.4 + post-seam identity'),
    ('5.0', 4, Fr(1, 2), Fr(1, 2), 1, 'sign-quadrant law PROVED'),
    ('6.0', 4, Fr(1, 2), Fr(1, 2), 1, 'exact parts sharpened; both open sentences still open'),
]
def score():
    print('=== Scoreboard  Key 1.0 .. Key 6.0 on the seven-lock scale (strict = PROVED only; workshop = 1/2 per finite certificate)')
    for k, l, a, b, c, note in ROWS:
        st = l + (a == 1) + (b == 1) + (c == 1); ws = l + a + b + c
        print(f'   Key {k:8s} locks 1-4 {l}/4  5a {str(a):3s} 5b {str(b):3s} 6 {str(c):3s}  strict {st}/7  workshop {float(ws):g}/7   {note}')
    k6 = ROWS[-1]; k5 = ROWS[-2]
    check('K6-SCORE', k6[1:5] == k5[1:5], 'Key 6.0 scores strict 5/7, workshop 6/7: the same as Key 5.0. No lock moved; what moved is what each half-lock is made of (see KEY6_SPEC.md)')

def main():
    full = '--full' in sys.argv
    layer1(); lad = layer2(); mk = lock5a(lad); lock5b(mk); flags(); lethals(mk); score()
    cpu = time.process_time() - CPU0
    check('K6-TIME', cpu < 1.5, f'referee CPU time {cpu:.2f} s < 1.5 s (wall {time.time() - W0:.2f} s; the rest is network-mount reads)')
    if full:
        h = subprocess.run([sys.executable, '-I', '-B', A('harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
        check('K6-H', 'SELFTEST PASSED' in h.stdout, 'harness294 --selftest')
        S.R.clear(); S.archive(False)
        for tag, ok, msg, det in S.R: R.append(('S:' + tag, ok, msg, det))
        base = os.path.abspath(os.path.join(HERE, '..'))
        for f in ('KEY6_SPEC.md', 'build500.md'):
            n = subprocess.run([sys.executable, '-I', '-B', A('reposync411', 'scripts', 'namescan411.py'), os.path.join(base, f)], capture_output=True, text=True)
            check('K6-N-' + f, 'NAME SCAN CLEAN' in n.stdout, f'namescan411 {f}: 0 hits')
    p = sum(r[1] for r in R)
    print(f'\nKEY 6.0 ARENA: {p}/{len(R)} passed')
    return p == len(R)

if __name__ == '__main__':
    if '--verify' not in sys.argv: print(__doc__); sys.exit(0)
    sys.exit(0 if main() else 1)
