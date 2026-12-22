"""Build 593: Key 7.2 arena referee.

    python3 -I -B key72_arena.py --verify               Key 7.1 layers (imported read-only) + layer 7 (Builds 552-592) + lethals + score
    python3 -I -B key72_arena.py --verify --full        also harness294 --selftest, namescan411 on the 593 markdown files, .pyc scan
    python3 -I -B key72_arena.py --fault-test           only the four planted faults; each must be caught by the check it targets

How it is put together (nothing is copied): milestone551/scripts/key71_arena.py is imported read-only with bytecode writing off; it imports
Key 7.0, which imports Key 6.1, 6.0 and 5.0.  Key 7.1's own score / time checks are left out; this file re-scores and re-times the run.
  layers 1-6  K71.base / calendar / ladder / verifiers / flags / lethals           (Key 7.1's content checks)
  layer 7     K72-TAU-*   the tau rung: the (89, 54) exhaustion and the weight-55 witness (591), re-derived in big integers
              K72-MOM-*   the sixth-moment class sums (590): the 2x2 step, the order-2 recurrence, the closed form in Q(sqrt 79)
              K72-UNIT-*  the unit witnesses at n = 71, 73..76 (585, 586) re-summed to 2^n
              K72-COV-*   the half-tube coverage fraction (587) and the cone-68 champion line (589), exact arithmetic
              K72-V-*     per-build verifier files 552-592 (41 builds)
              K72-F-*     flags for what 585-592 closed, priced or left OPEN
              K72-L*      Key 7.2 lethal mutations (the four --fault-test faults, run in place)
              K72-SCORE / K72-TIME
Writes nothing anywhere (stdout only)."""
import sys
sys.dont_write_bytecode = True
import os, json, time, re, subprocess
from fractions import Fraction as Fr
CPU0 = time.process_time(); W0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
ARCH = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ARCH, 'milestone551')): ARCH = '/mnt/project-files'
def A(*a): return os.path.join(ARCH, *a)
sys.path.insert(0, A('milestone551', 'scripts'))
_argv = sys.argv; sys.argv = [sys.argv[0]]
import key71_arena as K71
sys.argv = _argv
R = []
def check(tag, ok, msg, detail=''):
    R.append((tag, bool(ok), msg, detail)); print(f'[{"PASS" if ok else "FAIL"}] {tag} {msg}' + (f'\n      -> {detail}' if detail else ''))
def txt(*p): return open(A(*p)).read() if os.path.exists(A(*p)) else ''

def base():
    K71.base(); K71.calendar(); rows = K71.ladder(); K71.verifiers(); K71.flags(); K71.lethals(rows); K71.score()
    c71 = time.process_time() - K71.CPU0
    K71.check('K71-TIME', c71 < 1.5, f'referee CPU time {c71:.2f} s < 1.5 s for the Key 7.1 layers (kept from key71_arena.py)')
    for tag, ok, msg, det in K71.R: R.append(('K71:' + tag, ok, msg, det))
    print(f'    (Key 7.1 layers: {sum(r[1] for r in K71.R)}/{len(K71.R)})')

# ---------------------------------------------------------------- pure check functions (the fault test feeds them mutated inputs)
def st(y): return (9*y + 5) >> 3 if y & 7 == 3 else (9*y + 9) >> 3
def freerun(y, cap=200):
    k = 0
    while k < cap and y & 3 == 3: y = st(y); k += 1
    return k
def word_ok(m, w, dg):
    """a tau witness: m digits, each the coin c or c + 4 of the running image, total popcount w, and the octal input free-runs >= m."""
    if len(dg) != m: return False
    z = 0
    for d, t in enumerate(dg):
        c = (3 - z) & 3
        if t not in (c, c + 4): return False
        z = st(z + t * 9**d)
    return sum(bin(t).count('1') for t in dg) == w and freerun(sum(t * 8**d for d, t in enumerate(dg))) >= m
def moments_ok(tab):
    """590: (a, b) -> (20a + 30b, a + 6b) from (1, 0); a_{k+1} = 26 a_k - 90 a_{k-1}; S = 3^k a, C = 3^(k-1)(a - b), Z = 3^(k-1)(a + 2b)."""
    a, b = 1, 0; seq = []; ok = True
    for k in range(1, 12):
        r = tab[str(k)]
        ok &= (r['a'], r['b']) == (a, b) and r['S'] == 3**k * a and r['C'] == 3**(k - 1) * (a - b) and r['Z'] == 3**(k - 1) * (a + 2*b)
        seq.append(a); a, b = 20*a + 30*b, a + 6*b
    ok &= all(seq[i + 1] == 26*seq[i] - 90*seq[i - 1] for i in range(1, len(seq) - 1))
    return ok, seq
def qmul(x, y): return (x[0]*y[0] + 79*x[1]*y[1], x[0]*y[1] + x[1]*y[0])           # (p + q sqrt79)
def qpow(x, n):
    r = (1, 0)
    for _ in range(n): r = qmul(r, x)
    return r
def closed_ok(seq, c=7):
    """a_k = [(c + s)(13 + s)^(k-1) + (s - c)(13 - s)^(k-1)] / (2 s), s = sqrt 79, checked exactly in Q(sqrt 79)."""
    ok = True
    for k, a in enumerate(seq, 1):
        u = qmul((c, 1), qpow((13, 1), k - 1)); v = qmul((-c, 1), qpow((13, -1), k - 1))
        ok &= (u[0] + v[0], u[1] + v[1]) == (0, 2*a)
    return ok
def unit_ok(text):
    c = 0; ok = True
    for m in re.finditer(r'^n (\d+) k (\d+) WITNESS .*?terms (.*?) count (\d+)', text, re.M):
        t = re.findall(r'2\^(\d+)\*3\^(\d+)', m.group(3)); ok &= len(t) == int(m.group(2)) == int(m.group(4)) and 1 + sum(2**int(a) * 3**int(b) for a, b in t) == 2**int(m.group(1)); c += 1
    return ok and c > 0, c
def ledger_ok(text, n):
    last = text.strip().split('\n')[-1] if text.strip() else ''
    return bool(re.search(r'\b\d+ PASS, 0 FAIL\s*$', last)) and not re.search(r'^FAIL ', text, re.M), last

# ---------------------------------------------------------------- layer 7
def tau():
    print('=== K72 layer 7: the tau rung at m = 89 (565 + 591)')
    log = txt('tau95final591', 'raw', 'tau_push.txt'); Bj = json.loads(txt('tau95final591', 'raw', 'B.json'))['B1']
    W = [(int(m.group(1)), int(m.group(3)), list(map(int, m.group(4).split())))
         for m in re.finditer(r'^m (\d+) K (\d+) want SAT found yes .* weight (\d+) digits ([\d ]+)$', log, re.M)]
    w89 = [x for x in W if x[0] == 89]
    check('K72-TAU-1', len(w89) == 1 and word_ok(*w89[0]) and w89[0][1] == 55, 'live: the 591 weight-55 word of length 89 obeys the coin rule and its octal input free-runs 89 steps (tau_89 <= 55)')
    check('K72-TAU-2', re.search(r'^m 89 K 54 want SAT found no cones 262136/262136 \(resumed 152962\)', log, re.M) is not None and Bj['cones']['89,54']['done'] == 262136,
          'stored 591: (89, 54) resumed from 565\'s 152,962 cones and exhausted all 262,136 depth-18 cones with no witness (tau_89 >= 55)')
    check('K72-TAU-3', Bj['certified'].get('89') == 55 and Bj['certified'].get('88') == 54 and Bj['floor'] >= 55,
          f'stored 591: tau_87 = tau_88 = 54, tau_89 = 55 certified; floor tau_d* >= {Bj["floor"]} for d >= 89 (a prefix of a survivor survives)')
    for i, (m, w, dg) in enumerate(x for x in W if x[0] > 89):
        check(f'K72-TAU-{4 + i}', word_ok(m, w, dg), f'live: the 591 witness at m = {m} (weight {w}) re-derived in big integers')

def moments():
    print('=== K72 layer 7: sixth-moment class sums (590)')
    tab = json.loads(txt('rung3amoment590', 'raw', 'E1_moments.json'))['3']
    ok, seq = moments_ok(tab)
    check('K72-MOM-1', ok and seq[10] == 22559547424480, f'live: the 2x2 step from (1, 0) reproduces all 11 stored rows (S, C, Z) and a_(k+1) = 26 a_k - 90 a_(k-1); a_11 = {seq[10]}')
    check('K72-MOM-2', closed_ok(seq), 'live: a_k = [(7 + s)(13 + s)^(k-1) + (s - 7)(13 - s)^(k-1)] / (2 s), s = sqrt 79, exactly in Q(sqrt 79) for k = 1..11')
    p2 = json.loads(txt('rung3amoment590', 'raw', 'E1_moments.json'))['2']
    check('K72-MOM-3', all(p2[str(k)]['C'] == 3**(k - 1) * 6**(k - 1) for k in range(1, 12)), 'live regression: the fourth moment class sum is 3^(k-1) 6^(k-1) for k = 1..11')

def units():
    print('=== K72 layer 7: unit witnesses (585, 586)')
    o1, c1 = unit_ok(txt('unitmin71_585', 'raw', 'E1_n71_k10_witness.txt')); o2, c2 = unit_ok(txt('unitmin75_586', 'raw', 'E1_n73_76.txt'))
    check('K72-UNIT-1', o1 and o2 and c1 + c2 >= 5, f'live: {c1 + c2} unit witnesses (n = 71, 73..76) re-sum to 2^n exactly: 1 + sum 2^a 3^b')
    r1 = txt('unitmin71_585', 'raw', 'E1_n71_k9_resume.txt'); r2 = txt('unitmin71_585', 'raw', 'E3_fresh_n71_k9.txt'); r3 = txt('unitmin75_586', 'raw', 'E2_n73_k9_resume.txt')
    check('K72-UNIT-2', 'n 71 k 9 REFUTED' in r1 and 'n 71 k 9 REFUTED nodes 67772318132' in r2, 'stored 585: nine units refuted at n = 71 twice (resume and a fresh one-shot, 67,772,318,132 nodes): w_min(2^71) = 11')
    check('K72-UNIT-3', 'n 73 k 9 REFUTED' in r3, 'stored 586: nine units refuted at n = 73 after a resume: w_min(2^73) = 11; n = 74, 75, 76 stay OPEN at 10 or 11')

def cover():
    print('=== K72 layer 7: coverage and the cone-68 champion (587, 589)')
    f = Fr(201590522396, 557408600212)
    check('K72-COV-1', Fr(3616565, 10**7) <= f < Fr(3616575, 10**7), f'live: the half-tube K = 25 coverage 201,590,522,396 / 557,408,600,212 rounds to 36.1657% (exact fraction in [0.3616565, 0.3616575))')
    tl = txt('cyclesL64_589', 'raw', 'E4_tree68_tail.txt')
    check('K72-COV-2', 'B 68 Tmax 61 champion 61454877920834717463' in tl and 'status EXACT' in tl, 'stored 589: the cone B = 68 tail run is EXACT with Tmax(68) = 61 at 61454877920834717463')
    cy = txt('cyclesL64_589', 'raw', 'E2_cycles_L61_63.txt')
    prim = re.findall(r'primitive \(period L\): (\d+)', cy)
    check('K72-COV-3', len(prim) >= 11 and all(p == '0' for p in prim), f'stored 589: {len(prim)} cycle slices at L = 61..63, primitive cycles found: 0 (the 13 and 17 period-7 cycles only reappear)')

def ledger():
    print('=== K72 per-build verifier files (552-592)')
    names = {}
    for d in os.listdir(ARCH):
        m = re.search(r'(\d{3})$', d)
        if m and 552 <= int(m.group(1)) <= 592 and os.path.isdir(A(d)): names[int(m.group(1))] = d
    for n in range(552, 593):
        d = names.get(n); ok, last = ledger_ok(txt(d, 'raw', 'verify.txt'), n) if d else (False, 'missing')
        check(f'K72-V-{n}', ok, f'stored {d}: {last}')
    return names

def flags(names):
    print('=== K72 flags: what 585-592 settled or left OPEN (stored records)')
    sw = txt('seamweld592', 'raw', 'seamweld.txt')
    check('K72-F-592', re.search(r'^TOTAL \d+ PASS, 0 FAIL', sw, re.M) is not None and 'ledger: each build 552..591' in sw,
          'stored 592: the seam-weld auditor re-derives 552..591 in one exact-arithmetic file with 0 FAIL')
    b586 = txt('unitmin75_586', 'build586.md'); b588 = txt('halftubedec18_588', 'build588.md'); b590 = txt('rung3amoment590', 'build590.md')
    check('K72-F-586', 'OPEN' in b586, 'stored 586: w_min(2^74), w_min(2^75), w_min(2^76) are tagged OPEN, not claimed')
    check('K72-F-588', 'OPEN' in b588 and '135' in b588, 'stored 588: positive slice record 135; negative decade 17 tagged OPEN')
    check('K72-F-590', 'OPEN' in b590, 'stored 590: the prefactor tightening for 545 is tagged OPEN')

def lethals():
    print('=== K72 lethal mutations (the four --fault-test faults, in place)')
    return fault_test(quiet=False)

def fault_test(quiet=True):
    log = txt('tau95final591', 'raw', 'tau_push.txt')
    m = re.search(r'^m 89 K 55 want SAT found yes .* weight (\d+) digits ([\d ]+)$', log, re.M)
    dg = list(map(int, m.group(2).split())); i = next(j for j, t in enumerate(dg) if t >= 4); bad = dg[:]; bad[i] -= 4
    tab = json.loads(txt('rung3amoment590', 'raw', 'E1_moments.json'))['3']; ok, seq = moments_ok(tab)
    t2 = json.loads(json.dumps(tab)); t2['11']['a'] += 1
    w585 = txt('unitmin71_585', 'raw', 'E1_n71_k10_witness.txt')
    v = txt('tau95final591', 'raw', 'verify.txt')
    F = [('K72-L1', not word_ok(89, 55, bad) and not word_ok(89, 54, bad), f'flip digit {i} of the tau_89 witness to its other coin: the word dies (weight or free-run breaks)'),
         ('K72-L2', not moments_ok(t2)[0], 'a_11 + 1 in the 590 table: the 2x2 step / recurrence check rejects it'),
         ('K72-L3', not closed_ok(seq, c=8), 'closed form with 8 in place of 7: the Q(sqrt 79) identity fails'),
         ('K72-L4', not unit_ok(w585.replace('2^8*3^0', '2^9*3^0'))[0] and not ledger_ok(v.replace('PASS', 'FAIL', 1), 591)[0],
          'a unit witness term 2^8 -> 2^9 is rejected, and one PASS line turned FAIL in a verify record is caught by the ledger')]
    for tag, ok, msg in F: check(tag, ok, msg)
    n = sum(ok for _, ok, _ in F)
    print(f'FAULT TEST: {n}/{len(F)} planted faults caught')
    return n == len(F)

ROWS = K71.ROWS
def score():
    print('=== Scoreboard  Key 1.0 .. Key 7.2 on the seven-lock scale (strict = PROVED only; workshop = 1/2 per finite certificate)')
    rows = ROWS + [('7.2', 4, Fr(1, 2), Fr(1, 2), 1, 'tau_89 = 55 certified, moment closed forms, unit dips at 71 and 73; Lock 5a and 5b still need all-K laws')]
    for k, l, a, b, c, note in rows:
        s = l + (a == 1) + (b == 1) + (c == 1); w = l + a + b + c
        print(f'   Key {k:8s} locks 1-4 {l}/4  5a {str(a):3s} 5b {str(b):3s} 6 {str(c):3s}  strict {s}/7  workshop {float(w):g}/7   {note}')
    k72, k71 = rows[-1], rows[-2]
    check('K72-SCORE', k72[1:5] == k71[1:5] and k72[1] + (k72[2] == 1) + (k72[3] == 1) + (k72[4] == 1) == 5 and k72[1] + k72[2] + k72[3] + k72[4] == 6,
          'Key 7.2 scores strict 5/7, workshop 6/7, the same as Key 7.1: every new result is a finite certificate or a closed form, not an all-K law for Lock 5a or 5b')

def main():
    full = '--full' in sys.argv
    base(); tau(); moments(); units(); cover(); names = ledger(); flags(names); lethals(); score()
    cpu = time.process_time() - CPU0
    lim = 8.0 if full else 3.0
    if not full: check('K72-TIME', cpu < lim, f'referee CPU time {cpu:.2f} s < {lim:g} s (wall {time.time() - W0:.2f} s)')
    if full:
        h = subprocess.run([sys.executable, '-I', '-B', A('harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
        check('K71:K71-H', 'SELFTEST PASSED' in h.stdout, 'harness294 --selftest (Key 7.1 full-mode check, kept)')
        for f in sorted(x for x in os.listdir(A('milestone551')) if x.endswith('.md')):
            n = subprocess.run([sys.executable, '-I', '-B', A('reposync411', 'scripts', 'namescan411.py'), A('milestone551', f)], capture_output=True, text=True)
            check('K71:K71-N-' + f, 'NAME SCAN CLEAN' in n.stdout, f'namescan411 {f}: 0 hits (Key 7.1 full-mode check, kept)')
        check('K72-H', 'SELFTEST PASSED' in h.stdout and 'C' in h.stdout, 'harness294 --selftest (same run, Key 7.2 tag)')
        base_ = os.path.abspath(os.path.join(HERE, '..'))
        for f in sorted(x for x in os.listdir(base_) if x.endswith('.md')):
            n = subprocess.run([sys.executable, '-I', '-B', A('reposync411', 'scripts', 'namescan411.py'), os.path.join(base_, f)], capture_output=True, text=True)
            check('K72-N-' + f, 'NAME SCAN CLEAN' in n.stdout, f'namescan411 {f}: 0 hits')
        pyc = [os.path.join(dp, x) for b in ('milestone551', 'key7arena521', 'key61arena513') for dp, _, fs in os.walk(A(b)) for x in fs if x.endswith('.pyc')]
        check('K71:K71-PYC', not pyc, f'no .pyc in milestone551 / key7arena521 / key61arena513 ({len(pyc)} found) (Key 7.1 full-mode check, kept)')
        pyc = [os.path.join(dp, x) for b in ('key72arena593', 'milestone551', 'key7arena521', 'key61arena513') for dp, _, fs in os.walk(A(b)) for x in fs if x.endswith('.pyc')]
        check('K72-PYC', not pyc, f'no .pyc in key72arena593 / milestone551 / key7arena521 / key61arena513 ({len(pyc)} found)')
        ch = time.process_time() + sum(os.times()[2:4]) - CPU0
        check('K72-TIME', ch < lim, f'referee CPU time incl. children {ch:.2f} s < {lim:g} s (wall {time.time() - W0:.2f} s)')
    k71 = [r for r in R if r[0].startswith('K71:')]
    print(f'\nKEY 7.1 CHECKS KEPT: {sum(r[1] for r in k71)}/{len(k71)} passed (key71_arena.py reports 216 fast, 222 with --full)')
    p = sum(r[1] for r in R)
    print(f'KEY 7.2 ARENA: {p}/{len(R)} passed')
    return p == len(R)

if __name__ == '__main__':
    if '--fault-test' in sys.argv: sys.exit(0 if fault_test() else 1)
    if '--verify' not in sys.argv: print(__doc__); sys.exit(0)
    sys.exit(0 if main() else 1)
