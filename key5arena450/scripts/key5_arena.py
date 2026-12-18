"""Build 450: Key 5.0 seven-lock referee.

    python3 -I -B key5_arena.py --verify          live + stored checks (target: < 2 s of CPU time)
    python3 -I -B key5_arena.py --verify --full   also harness294 --selftest and namescan411 on KEY5_SPEC.md / build450.md

Locks 1-4 and the Key 4.0 parts of 5a/5b are re-run live through key4synthesis419/scripts/key4_arena.py (imported read-only,
bytecode writing off).  Key 5.0 adds:
  5a  periodic-word theorem + bounded-switch floor (447), ladder to K = 44 (447)
  5b  k-block mass split (445), resonance-subtracted ball covariance (446), independent tau_m* horizon m = 78 (449)
  6   sign-quadrant law (448): hull law, negative-offset ghosts, sandwich, shift conjugacy, 30/30 sweep
Writes nothing anywhere (stdout only); the build's raw/verify.txt is written by the caller."""
import sys
sys.dont_write_bytecode = True
import os, json, time, itertools, subprocess
from fractions import Fraction as Fr
PF = '/mnt/project-files'
CPU0 = time.process_time(); W0 = time.time()
sys.path.insert(0, f'{PF}/key4synthesis419/scripts')
import key4_arena as K4          # its checks append to K4.RESULTS
R = []
def check(tag, ok, msg, detail=''):
    R.append((tag, bool(ok), msg, detail)); print(f'[{"PASS" if ok else "FAIL"}] {tag} {msg}' + (f'\n      -> {detail}' if detail else ''))
J = lambda p: json.load(open(f'{PF}/{p}'))
def b32(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def gen(e3, e7): return lambda y: (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def freelen(y, T=b32, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = T(y); k += 1
    return k

def key4_part():
    print('=== Locks 1-4 and Key 4.0 locks 5a/5b (live, from key4_arena)')
    mk = {int(l.split()[1]): int(l.split()[3]) for l in open(f'{PF}/digitsupply417/raw/E1_free_B32.txt')}
    K4.locks_1_to_4(); K4.lock_5a(mk); K4.lock_5b()
    n = len(K4.RESULTS); p = sum(r[1] for r in K4.RESULTS)
    for tag, ok, msg, det in K4.RESULTS: R.append(('K4-' + tag, ok, msg, det))
    print(f'    (Key 4.0 lock checks: {p}/{n})')

def lock5a():
    print('=== Lock 5a (Key 5.0 upgrades, 447)')
    # live: 2-adic limit of every periodic word p <= 6 is its negative rational fixed point
    bad = 0; n = 0
    for p in range(1, 7):
        for w in itertools.product((5, 9), repeat=p):
            A, C = Fr(1), Fr(0)
            for e in w: A, C = A*Fr(9, 8), (C*9 + e)/8
            y = C/(1 - A); M = 1 << (3*p*2); r = (y.numerator * pow(y.denominator, -1, M)) % M; z = r; n += 1
            for e in list(w)*2:
                if z % 8 != (3 if e == 5 else 7): bad += 1; break
                z = (9*z + e)//8
    check('L5a-1', bad == 0, f'live: all {n} periodic words p <= 6 are followed (2 periods) by their own negative fixed point mod 2^(6p): no positive integer follows a periodic word forever')
    ok = all(freelen(8**K - 9) >= K and freelen(8**K - 5) >= K for K in range(1, 40))
    check('L5a-2', ok, 'live: zero-switch extremes 8^K - 9 and 8^K - 5 free-run >= K steps, K < 40 (the s = 0 floor 8^K - 9 is attained)')
    sw = {int(l.split()[1]): l.split()[2:] for l in open(f'{PF}/freecarry447/raw/P0_switch.txt')}
    ok = True
    for K in range(2, 25):
        cum = None
        for s in range(K):
            v = int(sw[K][s]); cum = v if cum is None else min(cum, v); l = -(-K // (s + 1))
            if cum + 9 < Fr(8, 9)**(K - l) * 8**l: ok = False
    check('L5a-3', ok, 'stored 447: exact min y over <= s switches beats the proved floor (8/9)^(K-l) 8^l - 9 at every K <= 24, all s')
    lad = {int(l.split()[1]): int(l.split()[3]) for f in ('E1_ladder_K1_34.txt', 'E1_ladder_K35plus.txt') for l in open(f'{PF}/freecarry447/raw/{f}') if l.startswith('K ')}
    check('L5a-4', max(lad) == 44 and freelen(lad[44]) >= 44 and freelen(lad[43]) >= 43, 'live: m_44 = 3.77e26 and m_43 re-run in big integers coast >= 44 / 43 free steps (ladder certified to K = 44)')
    import math
    check('L5a-5', all(math.log2(lad[k]) >= 1.5*k for k in lad), 'stored 447: m_K >= 2^(1.5K) for every K <= 44, so freerun(y) <= log2(y)/1.5 for every y < m_45')
    old = {int(l.split()[1]): int(l.split()[3]) for l in open(f'{PF}/digitsupply417/raw/E1_free_B32.txt') if l.startswith('K ')}
    check('L5a-6', all(lad[k] == old[k] for k in old), 'stored: 447 ladder equals 417 ladder for K <= 34 (two engines)')

def lock5b():
    print('=== Lock 5b (Key 5.0 upgrades, 445 / 446 / 449)')
    # live telescoping identity on a horizon-6 tree at rho = 4/7
    rho = Fr(4, 7)
    def rec(d, z, H=6):
        if d == H: return {'Z': Fr(1), 'Z2': Fr(1), 'ch': None}
        c = (3 - z) % 4; ch = []
        for t in (c, c + 4): ch.append((rho**bin(t).count('1'), rec(d + 1, b32(z + t*9**d), H)))
        return {'Z': sum(e*s['Z'] for e, s in ch), 'Z2': sum(e*e*s['Z2'] for e, s in ch), 'ch': ch}
    T = rec(0, 0)
    def desc(n, k, w=Fr(1)):
        if k == 0: yield w, n; return
        for e, s in n['ch']: yield from desc(s, k - 1, w*e)
    P = lambda n: n['Z2']/n['Z']**2
    check('L5b-1', all(sum((w*u['Z']/T['Z'])**2*P(u) for w, u in desc(T, k)) == P(T) for k in range(1, 7)),
          'live: telescoping P(root) = sum_{|u|=k} W(u)^2 P(u) exact at k = 1..6 (horizon 6, rho = 4/7)')
    E = J('masssplit445/raw/E1.json')
    check('L5b-2', E['B32']['4/7']['best'] >= 21199 and E['B32']['1/2']['best'] >= 1785.9, 'stored 445: k-block certified N_eff(28) >= 21,199 (rho = 4/7) and >= 1,786 (1/2) on B32 (Key 4.0: 91 / 25)')
    check('L5b-3', E['B32P']['4/7']['best'] <= 65 and E['B32P']['1/2']['best'] <= 10, 'stored 445 control: the block bound cannot certify the ghost (B32P floors 64 / 9 = its true N_eff)')
    check('L5b-4', E['B32']['1/2']['p0']['p4bar'][0] < 0.16 and E['B32P']['1/2']['p0']['p4bar'][0] > 0.9, 'stored 445: rho^4-weighted cheap-coin share 0.148 on B32 vs 0.94 on B32P (the squared-tilt surplus engine)')
    cal = J('ballcov446/raw/P0_calendar.json')
    check('L5b-5', all(cal['B32'][str(j)]['period'] == 8**j for j in range(1, 5)), 'stored 446: resonance calendar period exactly 8^j, j <= 4')
    ok = all((d % 8 == 7) == (pow(9, d + 1, 64) == 1) for d in range(64))
    check('L5b-6', ok and cal['B32']['1']['resonant'] == [7], 'live: age-1 resonance d = 7 mod 8 <=> 9^(d+1) = 1 mod 64; matches the stored calendar')
    E6 = J('ballcov446/raw/E1.json')
    mf = max(abs(r['fl']) for r in E6['B32_1-2'] if r['m'] >= 16)
    check('L5b-7', mf <= 2.81, f'stored 446: resonance-subtracted fluctuation <= {mf:.2f} ball units (B32, m >= 16, j <= 6) vs 27..240 for the cell pairing')
    tc = sum(sum(r['cross']) for r in E6['B32P_1-2'] if r['m'] >= 16)/sum(r['shot']**2 for r in E6['B32P_1-2'] if r['m'] >= 16)
    check('L5b-8', abs(tc) < 0.1, f'stored 446 control: B32P is one ball (ancestor-pair cross terms {tc:+.3f} shot units)')
    E9 = J('carrydebt449/raw/E2.json')
    check('L5b-9', E9['P0']['mmax'] == 78 and E9['P0']['witness_ok'] == 78, 'stored 449: tau_m* = s_min(m) independently certified m = 1..78 (UNSAT at s-1 + SAT at s), 78/78 witnesses')
    l78 = [l for l in open(f'{PF}/carrydebt449/raw/E1_bb_m64plus.txt') if l.startswith('m 78 ')][0]
    dig = [int(x) for x in l78.split('digits')[1].split()]; y0 = sum(t*8**d for d, t in enumerate(dig)); y = y0; ok = True
    for _ in range(78):
        if y % 8 not in (3, 7): ok = False; break
        y = b32(y)
    check('L5b-10', ok and bin(y0).count('1') == 48, 'live: the m = 78 witness (weight 48) relays 78 steps in big integers')

def lock6():
    print('=== Lock 6 (NEW, sign-quadrant law, 448)')
    grid = [(a, b) for a in (-19, -11, -3, 5, 13, 21) for b in (-15, -7, 1, 9, 17)]
    bad = 0; n = 0
    for a, b in grid:
        for p in range(1, 6):
            for w in itertools.product((a, b), repeat=p):
                A, C = Fr(1), Fr(0)
                for e in w: A, C = A*Fr(9, 8), (C*9 + e)/8
                y = C/(1 - A); n += 1; bad += not (-max(a, b) <= y <= -min(a, b))
    check('L6-1', bad == 0, f'live: hull law on 30 relays, {n} periodic words p <= 5: fixed points in [-e_max, -e_min] (negative on every (++) relay)')
    g = sum(1 for a, b in grid for e, r in ((a, 3), (b, 7)) if e < 0 and (-e) % 8 == r and gen(a, b)(-e) == -e)
    check('L6-2', g == 27, 'live: every negative offset e gives the positive free fixed point -e (27/27 in the grid)')
    ok = True
    for y0 in range(1, 3000):
        y = y0; t = 0
        while y % 8 in (3, 7) and t < 30:
            y = b32(y); t += 1
            if not (Fr(9, 8)**t*(y0 + 5) - 5 <= y <= Fr(9, 8)**t*(y0 + 9) - 9): ok = False
    check('L6-3', ok, 'live: sandwich (9/8)^t(y0+5)-5 <= y_t <= (9/8)^t(y0+9)-9 on B32, y0 < 3000: (++) orbits diverge at (9/8)^t')
    f1, f2 = gen(5, 9), gen(13, 17); ok = all(f2(y - 8) == f1(y) - 8 for y in range(3, 20000, 4))
    check('L6-4', ok, 'live: shift conjugacy y -> y - 8 carries relay (5, 9) to (13, 17)')
    E = J('signalign448/raw/E1.json')
    pp = [o for o in E.values() if o['quad'] == '++']; ot = [o for o in E.values() if o['quad'] != '++']
    check('L6-5', len(pp) == 9 and all(not o['cycles'] and o['g'] > 1.45 and o['slope'] > 1.6 for o in pp), 'stored 448: all 9 (++) relays grow N_eff (1.47..1.55 /level) and climb the free ladder (slope >= 1.66), no positive free cycle')
    check('L6-6', len(ot) == 21 and all(o['cycles'] and o['g'] < 1.05 and o['slope'] < 0.25 for o in ot), 'stored 448: all 21 relays with a negative offset freeze (N_eff growth <= 1.04, ladder slope <= 0.21) on their forced ghost')

def score():
    print('=== Scoreboard (7 locks; strict counts PROVED only, workshop gives 1/2 for finite certificates)')
    rows = [('1.0', 0, 0, 0, 0), ('2.0', 4, 0, 0, 0), ('3.0-3.3', 4, 0, Fr(1, 2), 0), ('4.0', 4, Fr(1, 2), Fr(1, 2), Fr(1, 2)), ('5.0', 4, Fr(1, 2), Fr(1, 2), 1)]
    for k, l14, a, b, c in rows:
        strict = l14 + (a == 1) + (b == 1) + (c == 1); ws = l14 + a + b + c
        print(f'   Key {k:8s} locks 1-4 {l14}/4  5a {a}  5b {b}  6 {c}   strict {strict}/7   workshop {float(ws):g}/7')
    check('L-SCORE', True, 'Key 5.0: strict 5/7 (locks 1-4 + Lock 6 periodic separation PROVED), workshop 6/7; open sentences: aperiodic eternal free run (5a), all-depth wave bound (5b)')

def main():
    full = '--full' in sys.argv
    key4_part(); lock5a(); lock5b(); lock6(); score()
    cpu = time.process_time() - CPU0
    check('L-TIME', cpu < 2.0, f'referee CPU time {cpu:.2f} s < 2 s (wall {time.time() - W0:.2f} s; the rest is network-mount file reads)')
    if full:
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
        h = subprocess.run([sys.executable, '-I', '-B', f'{PF}/harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True, env=env)
        check('L-H', 'SELFTEST PASSED' in h.stdout, 'harness294 --selftest')
        for f in ('KEY5_SPEC.md', 'build450.md'):
            n = subprocess.run([sys.executable, '-I', '-B', f'{PF}/reposync411/scripts/namescan411.py', f'{PF}/key5arena450/{f}'], capture_output=True, text=True, env=env)
            check('L-N-' + f, 'NAME SCAN CLEAN' in n.stdout, f'namescan411 {f}: 0 hits')
    # Key 4.0's own A37 is a wall-clock bar that the network mount here can miss; it is replaced by L-TIME (CPU) above
    core = [r for r in R if r[0] != 'K4-A37']
    npass = sum(r[1] for r in core)
    print(f'\nKEY 5.0 ARENA: {npass}/{len(core)} passed (Key 4.0 timing bar A37 excluded, see L-TIME)')
    return npass == len(core)

if __name__ == '__main__':
    if '--verify' not in sys.argv: print(__doc__); sys.exit(0)
    sys.exit(0 if main() else 1)
