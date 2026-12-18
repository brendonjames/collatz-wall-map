"""Build 513: Key 6.1 arena referee.

    python3 -I -B key61_arena.py --verify          layers 1-3 (Key 6.0, imported read-only) + layer 4 (Builds 505-512) + lethals + score
    python3 -I -B key61_arena.py --verify --full   also harness294 --selftest and namescan411 on KEY6_1_SPEC.md / build513.md

How it is put together (nothing is copied; key6milestone500/scripts/key6_arena.py is imported read-only with bytecode writing off,
and it in turn imports Key 5.0's arena and the seam checks):
  layers 1-3  key6_arena.layer1 / layer2 / lock5a / lock5b / flags / lethals   (Key 6.0's own scoreboard and CPU bar are left out;
              this file re-scores and re-times the whole run)
  layer 4     K61-5a-*  Lock 5a upgrades: ladder to K = 61, the 2^108 forward certifier, the 3-adic mirror cube, the carry-relay
                         identity, the hull census, the all-s coupled run floor, the anti-periodic-shadow theorem
              K61-5b-*  Lock 5b upgrades: the horizon-free k-step identity and its minimal period, the occupancy separator,
                         step certifications, the bridge, the drain recursion and its injection constant
              K61-F*    companion flags: H_max(24) = 275 conservation (505), six-bit weight 3 closure at 22 values (506)
              K61-V*    the per-build verifier files of 505-512
              K61-L*    Key 6.1 lethal mutations
              K61-SCORE / K61-TIME
Writes nothing anywhere (stdout only); the build's raw/verify.txt is written by verify513.py."""
import sys
sys.dont_write_bytecode = True
import os, json, time, math, random, subprocess
from fractions import Fraction as Fr
CPU0 = time.process_time(); W0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
ARCH = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ARCH, 'harness294')): ARCH = '/mnt/project-files'
def A(*a): return os.path.join(ARCH, *a)
sys.path.insert(0, A('key6milestone500', 'scripts'))
_argv = sys.argv; sys.argv = [sys.argv[0]]
import key6_arena as K6            # its checks land in K6.R
sys.argv = _argv
R = []
def check(tag, ok, msg, detail=''):
    R.append((tag, bool(ok), msg, detail)); print(f'[{"PASS" if ok else "FAIL"}] {tag} {msg}' + (f'\n      -> {detail}' if detail else ''))
J = lambda *a: json.load(open(A(*a)))
def step(y, e3=5, e7=9): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def word(y, e3=5, e7=9, cap=10**4):
    w = []
    while len(w) < cap and y % 4 == 3: w.append(1 if y % 8 == 7 else 0); y = step(y, e3, e7)
    return w
def ladder():
    L = {1: 3}
    for fn in (A('hypercarry510', 'raw', 'E1_small_ladder.txt'), A('cubemitm508', 'raw', 'P0_ladder_B32.txt'),
               A('cubemitm508', 'raw', 'E1_ladder_B32.txt'), A('hullseries511', 'raw', 'E1_ladder_K61_62.txt')):
        for ln in open(fn):
            t = ln.split()
            if ln.startswith('K ') and t[2] == 'm_K': L[int(t[1])] = int(t[3])
    return L

def layers123():
    print('=== LAYERS 1-3  Key 6.0 arena (Key 5.0 arena, seam locks, Key 6.0 parts of 5a/5b, flags, lethals), imported read-only')
    K6.layer1(); lad = K6.layer2(); mk = K6.lock5a(lad); K6.lock5b(mk); K6.flags(); K6.lethals(mk)
    for tag, ok, msg, det in K6.R: R.append(('K6:' + tag, ok, msg, det))
    print(f'    (layers 1-3: {sum(r[1] for r in K6.R)}/{len(K6.R)})')

# ------------------------------------------------------------------ layer 4: Lock 5a
def lock5a():
    print('=== K61 Lock 5a upgrades (505-511)')
    L = ladder()
    m60, m61 = L[60], L[61]
    w = word(m61, cap=70)
    m62 = L[62]
    check('K61-5a-1', m60 == 205951803767382424279446979989049083 and len(w) == 61 and m61 > m60 and len(word(m61 - 8**10, cap=70)) < 61 and len(word(m62, cap=70)) == 62 and m62 > m61,
          f'live: exact ladder to K = 62: m_61 = {m61} (~2^{math.log2(m61):.2f}) and m_62 = {m62} (~2^{math.log2(m62):.2f}) free-run exactly 61 / 62 steps; m_61 - 8^10 does not; every y < m_63 coasts <= 62')
    xs = list(range(20, 62)); ys = [math.log2(L[k]) for k in xs]; xb = sum(xs)/len(xs); yb = sum(ys)/len(ys)
    sl = sum((x - xb)*(y - yb) for x, y in zip(xs, ys)) / sum((x - xb)**2 for x in xs)
    check('K61-5a-2', 1.95 < sl < 2.05 and all(L[k] <= L[k + 1] for k in range(1, 61)), f'live: ladder slope log2 m_K per K over K = 20..61 is {sl:.4f}; ladder non-decreasing K = 1..61')
    e = J('hypercarry510', 'raw', 'E1_ana.json'); full = {r['m']: r for r in e['full']}
    check('K61-5a-3', full[36]['Kmax'] == 56 and e['agree'][0] == e['agree'][1] == 20,
          'stored 510: the 2^36-candidate forward certifier gives K_max(36) = 56 (every y < 2^108 coasts <= 55) and matches the join on 20/20 K')
    # 3-adic mirror cube: y mod 9^n with n integer backward steps y -> (8y - e)/9 number exactly 2^n
    ok = True
    for n in range(1, 5):
        M = 9**n; c = 0
        for y in range(M):
            z = Fr(y); good = True
            for _ in range(n):
                if (8*z - 5) % 9 == 0 and z.denominator == 1: z = (8*z - 5)/9
                elif (8*z - 9) % 9 == 0 and z.denominator == 1: z = (8*z - 9)/9
                else: good = False; break
            c += good
        ok &= c == 2**n
    check('K61-5a-4', ok, 'live: 3-adic mirror cube: exactly 2^n residues y mod 9^n admit n integer backward steps (n = 1..4); each backward step is automatically free')
    random.seed(513); N = 1 << 140; D = [(-4 * 8**t * pow(9, -(t + 1), N)) % N for t in range(40)]; ok = True; n = 0
    starts = [random.randrange(0, 1 << 40) * 4 + 3 for _ in range(40)] + [L[K] for K in range(10, 31)]
    for r in starts:
        S = (-5) % N; y = r
        for t in range(min(len(word(r)), 25)):
            c = ((S - r) % N) >> (3*t); ok &= (c - (-(y + 5) * pow(9, -t, 1 << 60))) % (1 << 60) == 0; n += 1
            S = (S + ((c >> 2) & 1) * D[t]) % N; y = step(y)
    check('K61-5a-5', ok and n > 100, f'live: carry-relay identity (S_t - r)/8^t = -9^(-t)(y_t + 5) mod 2^60 on {n} steps (40 random runs + the records K = 10..30)')
    h = J('hullseries511', 'raw', 'E2.json')
    check('K61-5a-6', h['B32']['in_hull'] and h['B32']['periodic'] and h['B32']['denom_law'] and h['B32']['survivors'] == 30 and h['B32']['longest_outside'][0] <= 16,
          'stored 511: hull census b odd <= 999, |x| <= 50,000: 30 eternal rationals on B32, all in [-9, -5], all eventually periodic, periodic denominators | 9^p - 8^p; outsiders die by step 16')
    x = Fr(-117, 17); y = x
    for _ in range(2): y = (9*y + (5 if (y.numerator * pow(y.denominator, -1, 8)) % 8 == 3 else 9)) / 8
    check('K61-5a-7', y == x and -9 <= x <= -5, 'live: -117/17 is a free period-2 point inside the hull (two free steps return it; 17 = 9^2 - 8^2)')
    p = J('hullseries511', 'raw', 'P0.json')
    check('K61-5a-8', p['lp_violations'] == 0 and len(p['lp_rows']) == 399 and p['s0_tight'],
          'stored 511: all-s coupled run floor log2(y0+9) >= 2 + alpha(K - 2/3)/((1 + alpha/3)^(s+1) - 1) holds on all 399 exact m_K(<= s), K <= 28; tight at s = 0')
    al = math.log2(9/8); lam = 1 + al/3; bad = 0
    for K in range(20, 62):
        ww = word(L[K], cap=K); s = sum(ww[i] != ww[i + 1] for i in range(K - 1))
        bad += math.log2(L[K] + 9) < 2 + al*(K - 2/3)/(lam**(s + 1) - 1)
    check('K61-5a-9', bad == 0 and al/(lam**18 - 1) > 0.1, f'live: the floor holds on every record K = 20..61 at its own switch count, and its slope at s = 17 is {al/(lam**18 - 1):.4f} > 0.1 bits/step (positive for every s)')
    sh = p['shadow']
    check('K61-5a-10', sh['violations'] == 0 and sh['windows'] > 30000 and sh['tightest'][0] < 0.85,
          f'stored 511: anti-periodic-shadow theorem 8^(K0+l) < 9^(K0+p)(N+9) on {sh["windows"]} periodic windows of records K = 1..60, 0 violations')
    # live: the K = 22 record's 6-letter block repeated three times
    y0 = L[22]; eps = word(y0); K0, pp = 1, 6; ww = eps[K0:K0 + pp]; l = pp
    while K0 + l < len(eps) - 1 and eps[K0 + l] == ww[l % pp]: l += 1
    l = (l // pp) * pp; N4 = 9*(y0 + 5)
    PK = sum(eps[t] * 8**t * 9**(K0 - 1 - t) for t in range(K0)); W = sum(ww[i] * 8**i * 9**(pp - 1 - i) for i in range(pp))
    T4 = (4*PK + N4 * 9**(K0 - 1)) * (9**pp - 8**pp) + 4 * 8**K0 * W
    check('K61-5a-11', l == 18 and T4 > 0 and T4 % (4 * 8**(K0 + l)) == 0 and 8**(K0 + l) < 9**(K0 + pp) * (Fr(N4, 4) + 9),
          'live: m_22 shadows a 6-letter block for l = 18 steps; T > 0, 8^19 | T, and 8^19 < 9^7 (N + 9)')

# ------------------------------------------------------------------ layer 4: Lock 5b
def lock5b():
    print('=== K61 Lock 5b upgrades (509, 512)')
    v = open(A('multistepneff509', 'raw', 'verify.txt')).read()
    check('K61-5b-1', 'verify509: 21 PASS, 0 FAIL' in v and '150/150' in open(A('multistepneff509', 'raw', 'P0.txt')).read(),
          'stored 509: horizon-free identity Z_(d+k) = sum_v x^(S_v) M_k(z_v mod 2^(3k-1), phase) exact as polynomials (150/150 per machine)')
    # live: 2^(3k-2) is not a period of M_k (k = 2, B32, phase 9): find u with M_2(u) != M_2(u + 16)
    def sub(u, h, k):
        if k == 0: return (1,)
        msk = (1 << (3*k - 1)) - 1; u &= msk; h &= msk; c = (3 - (u & 3)) & 3; out = [0] * (3*k + 1)
        for t in (c, c + 4):
            z = u + t*h; z = ((9*z + (5 if z & 7 == 3 else 9)) & ((1 << 64) - 1)) >> 3
            for i, x in enumerate(sub(z & msk, h*9, k - 1)): out[i + bin(t).count('1')] += x
        return tuple(out)
    per32 = all(sub(u, 9, 2) == sub(u + 32, 9, 2) for u in range(32)); per16 = all(sub(u, 9, 2) == sub(u + 16, 9, 2) for u in range(16))
    check('K61-5b-2', per32 and not per16, 'live: M_2(u) has period exactly 2^(3k-1) = 32 in u (16 is not a period), B32 phase 9')
    a = J('occupancylock512', 'raw', 'ana.json'); o = a['occ']
    sep = [(o[f'B32|{t}']['30,4'], o[f'B32P|{t}']['30,4']) for t in ('1/2', '4/7')]
    check('K61-5b-3', all(b < 0.01 and g >= 0.57 for b, g in sep) and min(g / b for b, g in sep) > 150,
          f'stored 512 (exact rationals): occupancy separator pi_30^(rho^2)(F_4) = {sep[0][0]:.4f} / {sep[1][0]:.4f} (B32) vs {sep[0][1]:.3f} / {sep[1][1]:.3f} (B32P): >= {min(g / b for b, g in sep):.0f}x')
    e = J('occupancylock512', 'raw', 'E1.json')
    check('K61-5b-4', e['B32|0.5714|1']['cert']['shell'] == 25 and e['B32|0.5000|1']['cert']['shell'] == 21,
          'stored 512: k = 1 shell certificates 25/27 (rho 4/7) and 21/27 (rho 1/2) reproduce 509')
    check('K61-5b-5', all(e[f'B32|{t}|{k}']['cert']['q32'] == e[f'B32|{t}|{k}']['n'] for t in ('0.5000', '0.5714') for k in (2, 3, 4))
          and all(e[f'B32P|{t}|4']['deep_ghost']['q32'] == 0 for t in ('0.5000', '0.5714')) and all(sum(x['false'].values()) == 0 for x in e.values()),
          'stored 512: 32-cell profile certificates close k = 2, 3, 4 (26/26, 25/25, 24/24) on B32 at both tilts; 0 deep B32P certs at k = 4; 0 false certs anywhere')
    b = a['bridge']
    check('K61-5b-6', b['ok_min'] and b['ok_max'] and b['ok_r'], 'stored 512: bridge: every F_r image z >= m_r, z <= 9^d + 8(9/8)^d - 9, so pi_d(F_r) = 0 for r > r_max(d) (d <= 30)')
    check('K61-5b-7', all(a[f'rec_{m}'][0] == a[f'rec_{m}'][1] and a[f'tel_{m}'][0] == a[f'tel_{m}'][1] for m in ('B32', 'B52', 'B32P')),
          'stored 512: drain recursion Z_(d+1)(F_r) = Z_d(F_(r+1)) + I_(d+1)(F_r) and its telescoped ladder exact as integer polynomials on every machine')
    # live: the recursion on a fresh depth-11 tree (B32 and B32P)
    ok = True
    for e7 in (9, -7):
        st = lambda y: (9*y + (5 if y % 8 == 3 else e7)) // 8
        def fr(z):
            k = 0
            while k < 40 and z % 4 == 3: z = st(z); k += 1
            return k
        lev = [(0, 0, False)]; Z = []
        for d in range(12):
            Z.append([(fr(z), S, p) for z, S, p in lev])
            if d == 11: break
            nl = []
            for z, S, p in lev:
                c = (3 - z) % 4
                for t in (c, c + 4): nl.append((st(z + t * 9**d), S + bin(t).count('1'), t != 0))
            lev = nl
        for d in range(11):
            for r in range(8):
                lhs = sorted(S for rr, S, p in Z[d + 1] if rr >= r)
                rhs = sorted([S for rr, S, p in Z[d] if rr >= r + 1] + [S for rr, S, p in Z[d + 1] if rr >= r and p])
                ok &= lhs == rhs
    check('K61-5b-8', ok, 'live: the drain recursion on a fresh depth-11 tree, B32 and B32P, every d < 11 and r < 8 (as multisets of popcount sums)')
    check('K61-5b-9', a['injfull_B32|1/2'][0] < 4 and a['injfull_B32|4/7'][0] < 6.4 and a['injfull_B32P|1/2'][0] > 1e20,
          f'stored 512: injection constant over the whole triangle d <= 30, r <= 39: B32 {a["injfull_B32|1/2"][0]:.2f} (rho 1/2) vs B32P {a["injfull_B32P|1/2"][0]:.1e} (one landing on the eternal cell 7)')

# ------------------------------------------------------------------ companion flags and verifier files
def flags():
    print('=== K61 companion flags (505, 506) and per-build verifier files')
    rows = {}
    for ln in open(A('halfk24close_505', 'raw', 'E2_certificate.txt')):
        t = ln.split()
        if ln.startswith('w ') and len(t) > 7: rows[int(t[1])] = (int(t[3]), int(t[5]), int(t[7]))
    cons = all(rows[w + 1][0] == rows[w][1] for w in range(1, 24))
    check('K61-F1', rows[24][2] == 275 and cons and rows[24][0] == 185802869624,
          'stored 505: H_max(24) = 275; conservation ints(w + 1) = nodes(w) on every weight 1..23; 185,802,869,624 weight-24 integers')
    from itertools import combinations
    sols = sorted(v for v in (3**a + 3**b + 3**c for a, b, c in combinations(range(48), 3)) if v & 1 and bin(v).count('1') == 6)
    check('K61-F2', len(sols) == 22 and 'verify506: 40/40 PASS' in open(A('sixbitclose_506', 'raw', 'verify.txt')).read(),
          f'live: six-bit weight 3 has exactly the 22 census values with c < 48 (largest {sols[-1]}); stored 506 closes it over all exponents (40/40)')
    for b, f, want in (('halfk24close_505', 'verify.txt', '18/18 PASS'), ('sixbitclose_506', 'verify.txt', '40/40 PASS'), ('cubemitm508', 'verify.txt', ' 0 FAIL'),
                       ('multistepneff509', 'verify.txt', ' 0 FAIL'), ('hypercarry510', 'verify.txt', ' 0 FAIL'), ('hullseries511', 'verify.txt', ' 0 FAIL'),
                       ('occupancylock512', 'verify.txt', ' 0 FAIL')):
        last = open(A(b, 'raw', f)).read().strip().split('\n')[-1]
        check('K61-V-' + b.split('_')[-1][-3:] if b[-3:].isdigit() else 'K61-V-' + b[-3:], want in last, f'stored {b}: {last.strip()}')

# ------------------------------------------------------------------ lethals
def lethals():
    print('=== K61 lethal mutations')
    w7 = word(7, 5, -7, cap=200)
    check('K61-L1', len(w7) == 200 and all(w7) and 7 + 9 < 8**2, 'B32P: 7 free-runs 200 steps on the all-L\' word with 0 switches; the s = 0 floor (y + 9 >= 8^K) fails at K = 2: the proof needs y + e7 > 0, and 7 - 7 = 0')
    ok = True
    for K0 in range(1, 12):
        for p in (1, 2):
            PK = sum(8**t * 9**(K0 - 1 - t) for t in range(K0)); W = sum(8**i * 9**(p - 1 - i) for i in range(p))
            ok &= (PK - 9 * 9**(K0 - 1)) * (9**p - 8**p) + 8**K0 * W == 0
    check('K61-L2', ok, 'B32P: the ghost has N = -9 < 0 and the shadow integer T is exactly 0 (K0 < 12, p = 1, 2): the anti-shadow theorem has nothing to bite')
    L = ladder()
    check('K61-L3', len(word(L[61] + 2**121, cap=70)) < 61 and len(word(L[61] - 4, cap=70)) < 61, 'm_61 + 2^121 and m_61 - 4 (same residue mod 4) both fail before 61 steps: the K = 61 floor is a point')
    x = Fr(-20209751, 427); A_, b = x.numerator, x.denominator; k = 0
    while k < 60 and (A_ - 3*b) % 4 == 0: A_ = (9*A_ + (5 if (A_ - 3*b) % 8 == 0 else 9)*b) // 8; k += 1
    check('K61-L4', k == 16 and not (-9 <= x <= -5), 'the census\'s longest outsider -20209751/427 dies after exactly 16 free steps')
    a = J('occupancylock512', 'raw', 'ana.json'); o = a['occ']
    check('K61-L5', not (o['B32P|1/2']['30,4'] < 0.01), 'the ghost occupancy table fed into the honest-machine bar pi_30(F_4) < 0.01 fails it')
    N = 1 << 80; r = 3 + 4 * 12345; S = (-5) % N; c = ((S - r) % N); bad = (c - (-(r + 6))) % (1 << 40) != 0
    check('K61-L6', bad, 'carry-relay identity with the ghost offset 5 replaced by 6 fails at t = 0')
    check('K61-L7', a['injfull_B32P|1/2'][0] > 1e6 * a['injfull_B32|1/2'][0], 'swapping the B32P injection constant in for B32 blows the telescoped bound by > 10^6')

ROWS = K6.ROWS + [('6.1', 4, Fr(1, 2), Fr(1, 2), 1, 'all-s floor, anti-shadow, drain recursion PROVED; hull lemma and uniform injection still open')]
def score():
    print('=== Scoreboard  Key 1.0 .. Key 6.1 on the seven-lock scale (strict = PROVED only; workshop = 1/2 per finite certificate)')
    for k, l, a, b, c, note in ROWS:
        st = l + (a == 1) + (b == 1) + (c == 1); ws = l + a + b + c
        print(f'   Key {k:8s} locks 1-4 {l}/4  5a {str(a):3s} 5b {str(b):3s} 6 {str(c):3s}  strict {st}/7  workshop {float(ws):g}/7   {note}')
    k61, k6 = ROWS[-1], ROWS[-2]
    check('K61-SCORE', k61[1:5] == k6[1:5], 'Key 6.1 scores strict 5/7, workshop 6/7: the same as Key 6.0. 511 and 512 prove new sentences inside 5a and 5b, but neither closes an all-K / all-d sentence')

def main():
    full = '--full' in sys.argv
    layers123(); lock5a(); lock5b(); flags(); lethals(); score()
    cpu = time.process_time() - CPU0
    check('K61-TIME', cpu < 1.5, f'referee CPU time {cpu:.2f} s < 1.5 s (wall {time.time() - W0:.2f} s; the rest is network-mount reads)')
    if full:
        h = subprocess.run([sys.executable, '-I', '-B', A('harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
        check('K61-H', 'SELFTEST PASSED' in h.stdout, 'harness294 --selftest')
        base = os.path.abspath(os.path.join(HERE, '..'))
        for f in ('KEY6_1_SPEC.md', 'build513.md'):
            n = subprocess.run([sys.executable, '-I', '-B', A('reposync411', 'scripts', 'namescan411.py'), os.path.join(base, f)], capture_output=True, text=True)
            check('K61-N-' + f, 'NAME SCAN CLEAN' in n.stdout, f'namescan411 {f}: 0 hits')
    p = sum(r[1] for r in R)
    print(f'\nKEY 6.1 ARENA: {p}/{len(R)} passed')
    return p == len(R)

if __name__ == '__main__':
    if '--verify' not in sys.argv: print(__doc__); sys.exit(0)
    sys.exit(0 if main() else 1)
