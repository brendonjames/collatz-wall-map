"""Build 600: Key 7.3 arena referee.

    python3 -I -B key73_arena.py --verify               Key 7.2 (imported read-only, all its checks kept) + layer 8 (Builds 593-599) + lethals + score
    python3 -I -B key73_arena.py --verify --full        also harness294 --selftest, namescan411 on every .md of 595..600, .pyc scan
    python3 -I -B key73_arena.py --fault-test           only the four planted faults; each must be caught by the check it targets

How it is put together (nothing is copied): key72arena593/scripts/key72_arena.py is imported read-only with bytecode writing off; it
imports Key 7.1, which imports Key 7.0, 6.1, 6.0 and 5.0.  Every Key 7.2 check is re-run and kept under the prefix K72:, except
its own wall-clock check, which this file replaces with one timing of the whole run.
  layers 1-7  K72.base / tau / moments / units / cover / ledger / flags / lethals / score     (Key 7.2's content checks)
  layer 8     K73-CORNER-*  the s0-stratified corner law (595): step factors re-derived, convex bound and tail bound on every row
              K73-OFF-*     the off-ray kill at L = 120 and the threshold-45 rerun (596), re-read and re-counted
              K73-SPINE-*   the co-weight 12 spine nodes (597)
              K73-UNIT-*    the nine-unit searches at n = 74, 75, 76 (598), ledger sums re-added
              K73-TAU-*     the tau 90 rung and the K = 25 half-tube coverage (599), exact arithmetic
              K73-OCT-*     the eighth-moment class sums (600): 2x2 step, order-2 recurrence, closed form in Q(sqrt 65)
              K73-V-*       per-build verifier records 593..599 and exit-gate records 595..599
              K73-L*        Key 7.3 lethal mutations (the four --fault-test faults, run in place)
              K73-SCORE / K73-TIME
Writes nothing anywhere (stdout only)."""
import sys
sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
import os, json, time, re, gzip, subprocess
from fractions import Fraction as Fr
CPU0 = time.process_time(); W0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
ARCH = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ARCH, 'key72arena593')): ARCH = '/mnt/project-files'
def A(*a): return os.path.join(ARCH, *a)
sys.path.insert(0, A('key72arena593', 'scripts'))
_argv = sys.argv; sys.argv = [sys.argv[0]]
import key72_arena as K72
sys.argv = _argv
R = []
def check(tag, ok, msg, detail=''):
    R.append((tag, bool(ok), msg, detail)); print(f'[{"PASS" if ok else "FAIL"}] {tag} {msg}' + (f'\n      -> {detail}' if detail else ''))
def txt(*p): return open(A(*p)).read() if os.path.exists(A(*p)) else ''
def jload(*p):
    t = txt(*p); return json.loads(t) if t else {}

def base():
    """every Key 7.2 layer, in Key 7.2's own order; its K72-TIME is replaced by K73-TIME."""
    K72.base(); K72.tau(); K72.moments(); K72.units(); K72.cover(); names = K72.ledger(); K72.flags(names); K72.lethals(); K72.score()
    for tag, ok, msg, det in K72.R:
        if tag == 'K72-TIME': continue
        R.append(('K72:' + tag, ok, msg, det))
    k = [r for r in K72.R if r[0] != 'K72-TIME']
    print(f'    (Key 7.2 layers: {sum(r[1] for r in k)}/{len(k)})')

# ---------------------------------------------------------------- pure check functions (the fault test feeds them mutated inputs)
X = Fr(16, 49)
def corner_ok(tab):
    """595: on every depth row the full top-state energy sits under the convex (mixture) bound."""
    rows = sorted(tab, key=int)
    return len(rows) > 0 and all(Fr(tab[d]['Ef']) <= Fr(tab[d]['jen']) for d in rows), len(rows)
def octic_ok(rows):
    """600: (a, b) -> (70a + 112b, 8a + 29b) from (1, 0); a_(k+1) = 99 a_k - 1134 a_(k-1); C_k = 3^(k-1)(a_k - b_k)."""
    a, b = 1, 0; seq = []
    for k in range(1, len(rows) + 1):
        r = rows[str(k)]
        if (int(r['a']), int(r['b'])) != (a, b) or int(r['C']) != 3**(k - 1) * (a - b): return False, seq
        seq.append(a); a, b = 70*a + 112*b, 8*a + 29*b
    rec = all(seq[i + 1] == 99*seq[i] - 1134*seq[i - 1] for i in range(1, len(seq) - 1))
    return rec and len(seq) >= 10, seq
def qmul(x, y): return (x[0]*y[0] + 65*x[1]*y[1], x[0]*y[1] + x[1]*y[0])           # (p + q sqrt65), rational p, q
def qpow(x, n):
    r = (Fr(1), Fr(0))
    for _ in range(n): r = qmul(r, x)
    return r
def oct_closed_ok(seq, c=41):
    """a_k = (1/2 + (c/1170) s) r+^(k-1) + (1/2 - (c/1170) s) r-^(k-1), r+- = (99 +- 9 s)/2, s = sqrt 65, exactly."""
    rp = (Fr(99, 2), Fr(9, 2)); rm = (Fr(99, 2), Fr(-9, 2))
    for k, a in enumerate(seq, 1):
        u = qmul((Fr(1, 2), Fr(c, 1170)), qpow(rp, k - 1)); v = qmul((Fr(1, 2), Fr(-c, 1170)), qpow(rm, k - 1))
        if (u[0] + v[0], u[1] + v[1]) != (a, 0): return False
    return True
def ledger_ok(text):
    last = text.strip().split('\n')[-1] if text.strip() else ''
    return bool(re.search(r'\b\d+ PASS, 0 FAIL\s*$', last)) and not re.search(r'^FAIL ', text, re.M), last
def gate_ok(text): return bool(re.search(r'^GATE PASS$', text, re.M))

# ---------------------------------------------------------------- layer 8
def corner():
    print('=== K73 layer 8: the s0-stratified corner law (595)')
    a = jload('borrowweld595', 'raw', 'A.json'); at = txt('borrowweld595', 'raw', 'A.txt')
    mx, mn = 1 + X, X**2 * (1 + X)
    check('K73-CORNER-1', (mx, mn) == (Fr(65, 49), Fr(16640, 117649)) and f'max_q = {mx}' in at and f'min_q = {mn}' in at,
          f'live: the B32 step factors re-derived from x = 16/49: max 1 + x = {mx}, min x^2 (1 + x) = {mn}, as stored')
    ok0, n0 = corner_ok(a['B32']['tab']); ok1, n1 = corner_ok(a['B32P']['tab'])
    check('K73-CORNER-2', ok0 and ok1 and n0 == n1 == 36, f'live: exact energy <= exact convex bound on all {n0} + {n1} depth rows (d = 2..37, both machines)')
    check('K73-CORNER-3', a['B32']['end'].endswith('bad 0') and a['B32P']['end'].endswith('bad 0') and 'D 37' in a['B32']['end'],
          'stored 595: both corner engine runs reached depth 37 with 0 bad rows')
    b = jload('borrowweld595', 'raw', 'B.json')
    check('K73-CORNER-4', len(b) == 5 and all(v['stitch'] in (True, 'True') and v['okcnt'] in (True, 'True') for v in b.values()),
          f'stored 595: all {len(b)} subtree runs stitch back to the whole-tree distribution and count every root')

def classes_ok(lines):
    """596 / 576: every L = 120 class line scanned F values with 0 survivors and least bound >= 48."""
    v = [re.match(r'^CLASS (\d+) values (\d+) survivors (\d+) min_bound (\d+)', l) for l in lines if l.startswith('CLASS')]
    return all(v) and all(int(m.group(3)) == 0 and int(m.group(4)) >= 48 and int(m.group(2)) == 2111320219 for m in v), {int(m.group(1)) for m in v if m}
def th45_ok(text):
    """596: every one of the 175 cells ran at threshold 45 and ends NO SURVIVORS."""
    cells = re.findall(r'^cell c (\d+) t (\d+) TH 45:', text, re.M)
    return len(set(cells)) == 175 and text.count('=> NO SURVIVORS: floor >= 45') == 175 and '=> SURVIVORS' not in text
def offray():
    print('=== K73 layer 8: the off-ray kill at L = 120 and the threshold-45 sweep (596)')
    cls = {int(l.split()[0]) for l in txt('offray47_576', 'raw', 'classes120.txt').splitlines() if l.strip()}
    o1, c576 = classes_ok(txt('offray47_576', 'raw', 'kill120.txt').splitlines())
    o2, c596 = classes_ok((txt('offray7bit596', 'raw', 'kill120_resume_uncapped_part.txt') + txt('offray7bit596', 'raw', 'kill120_resume.txt')).splitlines())
    check('K73-OFF-1', o1 and o2 and len(cls) == 132 and c576 | c596 == cls and not (c576 & c596),
          f'stored 576 + 596: {len(c576)} + {len(c596)} = all 132 classes of the L = 120 kill, each 2,111,320,219 lifts with 0 survivors and least bound >= 48 (the lone 47 cell clears 48)')
    check('K73-OFF-2', th45_ok(txt('offray7bit596', 'raw', 'th45_175.txt')), 'stored 596: all 175 other off-ray cells ran at threshold 45 and end NO SURVIVORS (they were certified at 44 only before)')
    b = jload('offray7bit596', 'raw', 'B.json')
    check('K73-OFF-3', b.get('g45') is True and b.get('closed') is True, 'stored 596: so wt_3(2^n) <= D - 45 for every n > 8 off the 2^8 shadow ray (COMPUTER-ASSISTED), up from D - 44')

S12 = 12
def kids(k, E): return [(k + 1, E)] + ([(k + 1, E + (k + 1,))] if len(E) < S12 else [])
def jrows(*p): return [json.loads(l) for l in txt(*p).splitlines() if l.strip()]
def cover_open(starts, done):
    """walk the split tree: a dead node closes its sub-cone, a split / alive node hands over to both children; returns the uncovered nodes."""
    st = list(starts); left = []; closed = 0
    while st:
        n = st.pop()
        if n in done and not done[n].get('split') and not done[n]['alive']: closed += 1
        elif n in done: st.extend(kids(*n))
        else: left.append(n)
    return left, closed
def spine_done():
    d = {(r['k'], tuple(r['E'])): r for r in jrows('coweight12_575', 'raw', 'hot3_s12.jsonl')}
    for t in ('spine597', 'leaf2a', 'leaf2b', 'leaf1a', 'leaf1b'):
        for r in jrows('coweight12spine597', 'raw', f'{t}.jsonl'): d[(r['k'], tuple(r['E']))] = r
    return d
HOT = [(4, (3,)), (4, (3, 4)), (3, (2,)), (3, (2, 3)), (2, (1,)), (2, (1, 2))]
def spine():
    print('=== K73 layer 8: the co-weight 12 hot leaves (575 + 597)')
    d = spine_done(); left, closed = cover_open(HOT, d)
    check('K73-SPINE-1', not left and closed == 27, f'live walk: the three hot leaves (3, [3]), (2, [2]), (1, [1]), entered through their children, are covered by {closed} dead sub-cones with 0 nodes left open')
    b = txt('coweight12spine597', 'build597.md')
    check('K73-SPINE-2', 'wt₃(2ⁿ) ≤ D − 13' in b and '| global wt₃(2ⁿ) ≤ D − 13 | **COMPUTER-ASSISTED**' in b,
          'stored 597: with 453 (tail j >= 23) and 524 (top leaves j = 4..22), the co-weight 12 tree is closed: global wt_3(2^n) <= D - 13 tagged COMPUTER-ASSISTED')

def units_of(n):
    N = 2 ** n - 1; out = []; a = 1
    while a <= N:
        b = a
        while b <= N: out.append(b); b *= 3
        a *= 2
    return sorted(out)
def nine_ok(n, led):
    U = units_of(n); N = 2 ** n - 1; lo = next(i for i, u in enumerate(U) if 9 * u >= N)
    seen = [int(m.group(1)) for m in re.finditer(rf'^TASK {n} 9 (\d+) \d+$', led, re.M)]
    return len(seen) == len(set(seen)) and set(seen) == set(range(lo, len(U)))
def units598():
    print('=== K73 layer 8: nine units at n = 74, 75, 76 (598)')
    ok = all(nine_ok(n, txt('unitdip76_598', 'raw', f'ledger_n{n}.txt')) and re.search(rf'^n {n} k 9 REFUTED', txt('unitdip76_598', 'raw', f'run_n{n}.txt'), re.M) for n in (74, 75, 76))
    check('K73-UNIT-1', ok, 'live: the nine-unit ledgers at n = 74, 75, 76 cover every first term >= (2^n - 1)/9 exactly once (unit lists rebuilt in Python) and each run says REFUTED')
    w = txt('unitmin75_586', 'raw', 'E1_n73_76.txt'); okw = True
    for n in (74, 75, 76):
        mm = re.search(rf'^n {n} k 10 WITNESS .*?terms (.*?) count 10', w, re.M)
        okw &= bool(mm) and 1 + sum(2 ** int(a) * 3 ** int(b) for a, b in re.findall(r'2\^(\d+)\*3\^(\d+)', mm.group(1))) == 2 ** n
    check('K73-UNIT-2', okw, 'live: the ten-unit witnesses of 586 re-sum to 2^74, 2^75, 2^76 exactly, so w_min = 11 at all three: no third dip')

def tau599():
    print('=== K73 layer 8: the tau 90 rung and the K = 25 coverage (599)')
    ab = jload('tau90halftube599', 'raw', 'AB.json'); log = txt('tau90halftube599', 'raw', 'tau_push599.txt')
    ncones = len(txt('tau90halftube599', 'raw', 'cones', 'cones_m90_K55.txt').splitlines())
    check('K73-TAU-1', ab.get('okA') and ab.get('found') == 'open' and ab.get('cones') == ncones > 87588 and 'found open' in log,
          f'stored 599: (90, 55) checkpoint grew from 87,588 to {ncones:,} of 262,137 cones with no witness; tau_90 >= 55, equality OPEN')
    cov = Fr(ab.get('cov', '0'))
    check('K73-TAU-2', ab.get('okB') and cov == Fr(201590522396 + ab['s25'], 557408600212) and cov > Fr(201590522396, 557408600212) and ab['h25'] < 279,
          f'live: K = 25 coverage = (201,590,522,396 + {ab.get("s25", 0):,}) / 557,408,600,212 = {float(cov) * 100:.4f}% exactly; the incumbent 279 stands')

def octic():
    print('=== K73 layer 8: eighth-moment class sums (600)')
    m = jload('milestone600', 'raw', 'M.json')
    rows = m.get('rows', {})
    ok, seq = octic_ok(rows)
    check('K73-OCT-1', ok, f'live: the 2x2 step from (1, 0) reproduces all {len(seq)} stored rows and a_(k+1) = 99 a_k - 1134 a_(k-1)')
    check('K73-OCT-2', oct_closed_ok(seq), 'live: a_k = (1/2 + (41/1170) s) r+^(k-1) + (1/2 - (41/1170) s) r-^(k-1), r+- = (99 +- 9 s)/2, s = sqrt 65, exact for every stored k')
    check('K73-OCT-3', all(int(rows[str(k + 1)]['C']) == 297*int(rows[str(k)]['C']) - 10206*int(rows[str(k - 1)]['C']) for k in range(2, len(seq))),
          'live: the class sums obey C_(k+1) = 297 C_k - 10206 C_(k-1) (the a-recurrence scaled by 3)')

def ledger():
    print('=== K73 per-build verifier and exit-gate records (593..599)')
    names = {}
    for d in os.listdir(ARCH):
        mm = re.search(r'(\d{3})$', d)
        if mm and 593 <= int(mm.group(1)) <= 599 and os.path.isdir(A(d)): names[int(mm.group(1))] = d
    for n in range(593, 600):
        d = names.get(n); ok, last = ledger_ok(txt(d, 'raw', 'verify.txt')) if d else (False, 'missing')
        check(f'K73-V-{n}', ok, f'stored {d}: {last}')
    for n in range(595, 600):
        d = names.get(n)
        check(f'K73-G-{n}', bool(d) and gate_ok(txt(d, 'raw', 'exitgate.txt')), f'stored {d}: raw/exitgate.txt says GATE PASS (archive diff 0, harness, key72, namescan, /tmp clean)')
    return names

def lethals():
    print('=== K73 lethal mutations (the four --fault-test faults, in place)')
    return fault_test(quiet=False)

def fault_test(quiet=True):
    t45 = txt('offray7bit596', 'raw', 'th45_175.txt')
    d = spine_done(); d2 = dict(d); d2.pop((9, (3, 4)))
    led = txt('unitdip76_598', 'raw', 'ledger_n76.txt'); i = re.search(r'^TASK 76 9 \d+ \d+\n', led, re.M)
    rows = jload('milestone600', 'raw', 'M.json').get('rows', {}); r2 = json.loads(json.dumps(rows)); r2['10']['a'] = str(int(r2['10']['a']) + 1)
    F = [('K73-L1', not th45_ok(t45.replace('=> NO SURVIVORS: floor >= 45', '=> SURVIVORS: floor >= 45', 1)), 'one threshold-45 cell flipped to SURVIVORS: the 596 sweep check rejects it'),
         ('K73-L2', cover_open(HOT, d2)[0] != [], 'the closed node (9, [3, 4]) deleted from the 597 checkpoint: the hot-leaf walk finds a hole'),
         ('K73-L3', bool(i) and not nine_ok(76, led[:i.start()] + led[i.end():]), 'one first term deleted from the n = 76 nine-unit ledger: coverage breaks, REFUTED is withdrawn'),
         ('K73-L4', not octic_ok(r2)[0], 'a_10 + 1 in the 600 eighth-moment table: the 2x2 step / recurrence check rejects it')]
    for tag, ok, msg in F: check(tag, ok, msg)
    n = sum(ok for _, ok, _ in F)
    print(f'FAULT TEST: {n}/{len(F)} planted faults caught')
    return n == len(F)

def score():
    print('=== Scoreboard  Key 1.0 .. Key 7.3 on the seven-lock scale (strict = PROVED only; workshop = 1/2 per finite certificate)')
    rows = K72.ROWS + [('7.2', 4, Fr(1, 2), Fr(1, 2), 1, 'tau_89 = 55 certified, moment closed forms, unit dips at 71 and 73; Lock 5a and 5b still need all-K laws'),
                       ('7.3', 4, Fr(1, 2), Fr(1, 2), 1, 'co-weight 12 closed (D - 13), off-ray D - 45, w_min = 11 at 74..76, eighth moment closed; Lock 5a and 5b still need all-K laws')]
    for k, l, a, b, c, note in rows:
        sc = l + (a == 1) + (b == 1) + (c == 1); w = l + a + b + c
        print(f'   Key {k:8s} locks 1-4 {l}/4  5a {str(a):3s} 5b {str(b):3s} 6 {str(c):3s}  strict {sc}/7  workshop {float(w):g}/7   {note}')
    k73, k72 = rows[-1], rows[-2]
    check('K73-SCORE', k73[1:5] == k72[1:5] and k73[1] + (k73[2] == 1) + (k73[3] == 1) + (k73[4] == 1) == 5 and k73[1] + k73[2] + k73[3] + k73[4] == 6,
          'Key 7.3 scores strict 5/7, workshop 6/7, the same as Key 7.2: every new result is a finite certificate or a closed form, not an all-K law for Lock 5a or 5b')

def main():
    full = '--full' in sys.argv
    base(); corner(); offray(); spine(); units598(); tau599(); octic(); ledger(); lethals(); score()
    cpu = time.process_time() - CPU0
    lim = 12.0 if full else 6.0
    if not full: check('K73-TIME', cpu < lim, f'referee CPU time {cpu:.2f} s < {lim:g} s (wall {time.time() - W0:.2f} s)')
    if full:
        h = subprocess.run([sys.executable, '-I', '-B', A('harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
        check('K73-H', 'SELFTEST PASSED' in h.stdout, 'harness294 --selftest')
        for d in sorted(x for x in os.listdir(ARCH) if re.search(r'(59[5-9]|600)$', x) and os.path.isdir(A(x))):
            for f in sorted(x for x in os.listdir(A(d)) if x.endswith('.md')):
                n = subprocess.run([sys.executable, '-I', '-B', A('reposync411', 'scripts', 'namescan411.py'), A(d, f)], capture_output=True, text=True)
                check(f'K73-N-{d}/{f}', 'NAME SCAN CLEAN' in n.stdout, f'namescan411 {d}/{f}: 0 hits')
        pyc = [os.path.join(dp, x) for b in ('milestone600', 'key72arena593', 'milestone551', 'key7arena521', 'key61arena513') for dp, _, fs in os.walk(A(b)) for x in fs if x.endswith('.pyc')]
        check('K73-PYC', not pyc, f'no .pyc in milestone600 / key72arena593 / milestone551 / key7arena521 / key61arena513 ({len(pyc)} found)')
        ch = time.process_time() + sum(os.times()[2:4]) - CPU0
        check('K73-TIME', ch < lim, f'referee CPU time incl. children {ch:.2f} s < {lim:g} s (wall {time.time() - W0:.2f} s)')
    k72 = [r for r in R if r[0].startswith('K72:')]
    print(f'\nKEY 7.2 CHECKS KEPT: {sum(r[1] for r in k72)}/{len(k72)} passed (key72_arena.py reports 279 fast, its own time check left out here)')
    p = sum(r[1] for r in R)
    print(f'KEY 7.3 ARENA: {p}/{len(R)} passed')
    return p == len(R)

if __name__ == '__main__':
    if '--fault-test' in sys.argv: sys.exit(0 if fault_test() else 1)
    if '--verify' not in sys.argv: print(__doc__); sys.exit(0)
    sys.exit(0 if main() else 1)
