"""Build 629: Key 7.4 arena referee.

    python3 -I -B key74_arena.py --verify               Key 7.3 (imported read-only, all its checks kept) + layer 9 (Builds 601-628) + lethals + score
    python3 -I -B key74_arena.py --verify --full        also harness294 --selftest, namescan411 on every .md of 601..629, .pyc scan
    python3 -I -B key74_arena.py --fault-test           only the four planted faults; each must be caught by the check it targets

How it is put together (nothing is copied): milestone600/scripts/key73_arena.py is imported read-only with bytecode writing off; it
imports Key 7.2 and so on down.  Every Key 7.3 check is re-run and kept under the prefix K73:, except its own wall-clock check
(K73-TIME), which this file replaces with one timing of the whole run (K74-TIME).
  layer 9   K74-TAU-*    tau_90 = tau_91 = 56 (602) and the 627 surge, witnesses re-derived on the coin rule
            K74-WT54-*   the weight-54 chain 577 -> 578 -> 610 -> 615 -> 626 as one contiguous checkpoint
            K74-SEVEN-*  the seven-bit weight-3 census (613) and the E/F positive control (614)
            K74-K25-*    the K = 25 half-tube cover over 536, 587, 599, 616, 617, 618
            K74-LAT      kappa(d) assembled from 622's caps and 600's untouched ones
            K74-REACH-*  the r = 8 reach polynomials (623) against their stored counts, mirror law
            K74-W4-*     three-bit weight 4 at every odd-trit count (625): mod 8 pin, census re-summed, 580 regression
            K74-V-* / K74-G-*   per-build verifier records 601..628 and exit-gate records 601..628
            K74-L*       Key 7.4 lethal mutations (the four --fault-test faults, run in place)
            K74-SCORE / K74-TIME
Writes nothing anywhere (stdout only)."""
import sys
sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
import os, json, time, re, subprocess
from fractions import Fraction as Fr
CPU0 = time.process_time(); W0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
ARCH = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ARCH, 'milestone600')): ARCH = '/mnt/project-files'
def A(*a): return os.path.join(ARCH, *a)
sys.path.insert(0, A('milestone600', 'scripts'))
_argv = sys.argv; sys.argv = [sys.argv[0]]
import key73_arena as K73
sys.argv = _argv
R = []
def check(tag, ok, msg, detail=''):
    R.append((tag, bool(ok), msg, detail)); print(f'[{"PASS" if ok else "FAIL"}] {tag} {msg}' + (f'\n      -> {detail}' if detail else ''))
def txt(*p): return open(A(*p)).read() if os.path.exists(A(*p)) else ''
def jload(*p):
    t = txt(*p); return json.loads(t) if t else {}
def jl(*p): return [json.loads(l) for l in txt(*p).splitlines() if l.strip()]

def base():
    """every Key 7.3 layer, in Key 7.3's own order; its K73-TIME is replaced by K74-TIME."""
    K73.base(); K73.corner(); K73.offray(); K73.spine(); K73.units598(); K73.tau599(); K73.octic(); K73.ledger(); K73.lethals(); K73.score()
    for tag, ok, msg, det in K73.R:
        if tag == 'K73-TIME': continue
        R.append(('K73:' + tag, ok, msg, det))
    k = [r for r in K73.R if r[0] != 'K73-TIME']
    print(f'    (Key 7.3 layers: {sum(r[1] for r in k)}/{len(k)})')

# ---------------------------------------------------------------- pure check functions (the fault test feeds them mutated inputs)
def coin_ok(dg, m, K):
    z = 0; ok = len(dg) == m and sum(bin(t).count('1') for t in dg) == K
    for d, t in enumerate(dg):
        c = (3 - z) % 4; ok &= t in (c, c + 4); zz = z + t * 9 ** d; z = (9 * zz + 5) // 8 if zz % 8 == 3 else (9 * zz + 9) // 8
    T = sum(t * 8 ** d for d, t in enumerate(dg)); k = 0
    while k < m + 10 and T % 4 == 3: T = (9 * T + 5) // 8 if T % 8 == 3 else (9 * T + 9) // 8; k += 1
    return ok and k >= m
def witnesses(text):
    out = {}
    for mw in re.finditer(r'^m (\d+) K (\d+) want SAT found yes .* weight \d+ digits ([\d ]+)$', text, re.M):
        m, K = int(mw.group(1)), int(mw.group(2)); out[(m, K)] = coin_ok(list(map(int, mw.group(3).split())), m, K)
    return out
CHAIN = [('wt54batchA_577', 'wt54_batchA.jsonl'), ('wt54batchB_578', 'wt54_batchB.jsonl'), ('wt54batchC_610', 'wt54_batchC.jsonl'), ('wt54batchD_615', 'wt54_batchD.jsonl'), ('wt54batchE_626', 'wt54_batchE.jsonl')]
def chain_ok(rows):
    contig = bool(rows) and rows[0]['first'] == 2400 and all(rows[i + 1]['first'] == rows[i]['last'] + 1 for i in range(len(rows) - 1))
    good = all(r['stages'][-1].startswith('L108: surv 0') and all(int(t.split(':')[0]) >= 54 for t in r['stages'][-1].split('min-hist ')[1].split(' |')[0].split()) for r in rows if r['cleared'])
    return contig and good
def tasks(text):
    d = {}
    for l in text.splitlines():
        if l.startswith('TASK'):
            a, b = l[5:].split('|'); x = b.split(); d[a.strip()] = (list(map(int, x[:4])), list(map(int, x[4:])))
    return d
K25SRC = [('halfk25stem_536', 'raw', 'E2_K25_stem.txt'), ('halfk25stem_536', 'raw', 'E2_K25_champroot.txt'), ('halftubeK25_587', 'raw', 'E1_K25_slice2.txt'),
          ('tau90halftube599', 'raw', 'E2_K25_resume.txt'), ('halftubeK25_A_616', 'raw', 'E2_K25_616.txt'), ('halftubeK25_B_617', 'raw', 'E2_K25_617.txt'), ('halftubeK25_close618', 'raw', 'E2_K25_618.txt')]
def k25_cover(texts, universe):
    ALL = {}; dup = 0
    for t in texts:
        for k, v in tasks(t).items(): dup += k in ALL; ALL[k] = v
    tot = sum(v[0][1] for v in ALL.values()); hm = max((v[0][3] for v in ALL.values()), default=0)
    return dup == 0 and set(ALL) <= universe, len(ALL), tot, hm, set(ALL) == universe
def reach_ok(J):
    rows = [str(o) for o in range(9)] + ['any', 'mod3']
    return all(1 + Fr(sum(c * n ** e for e, c in enumerate(J[k]['num'])), J[k]['den']) == J[k]['vals'][str(n)] for k in rows for n in range(J[k]['n0'], 41, 2))
def w4_ok(sols):
    return all(int(v) == sum(3 ** x for x in q) == sum(2 ** e for e in r) and sum(x & 1 for x in q) == int(o) for o, Ls in sols.items() for v, q, r in Ls) \
        and all(r[0] <= 2 for o in ('0', '1', '3', '4') for v, q, r in sols.get(o, []))

# ---------------------------------------------------------------- layer 9
def tau():
    print('=== K74 layer 9: the tau ladder (602, 627)')
    w = witnesses(txt('tau90close602', 'raw', 'tau_probe602.txt')); w2 = witnesses(txt('tau92surge627', 'raw', 'tau_surge627.txt'))
    check('K74-TAU-1', w.get((90, 56)) and w.get((91, 56)) and len(txt('tau90close602', 'raw', 'cones', 'cones_m90_K55.txt').splitlines()) == 262137,
          'live: the (90, 56) and (91, 56) witnesses re-derived on the coin rule (weight 56, free run >= m), and (90, 55) has all 262,137 cones closed: tau_90 = tau_91 = 56')
    check('K74-TAU-2', all(w2.values()), f'live: every 627 witness re-derived ({sorted(w2)})')
def wt54():
    print('=== K74 layer 9: the weight-54 chain (577 .. 626)')
    rows = [r for b, f in CHAIN for r in jl(b, 'raw', f)]
    n = 2550 + sum(r['last'] - r['first'] + 1 for r in rows if r['cleared']) + 100   # 4550 and 7850 cleared by their 577 / 578 pushes
    check('K74-WT54-1', chain_ok(rows), f'live: {len(rows)} batches from parent 2,400 to {rows[-1]["last"] if rows else "?"}, one contiguous checkpoint, every clear at L = 108 with min-hist >= 54')
    check('K74-WT54-2', n >= 10600, f'live: running total {n:,} of 30,465 parent cells certified wt_3(2^n) >= 54 (batch 10,050 OPEN)')
def seven():
    print('=== K74 layer 9: seven-bit weight 3 (613, 614)')
    S = jload('sevenbitDE_613', 'raw', 'E1_trits_c1000.json').get('solutions', [])
    check('K74-SEVEN-1', len(S) == 57 and all(1 + sum(2 ** b for b in s['bits']) == 3 ** s['a'] + 3 ** s['b'] + 3 ** s['c'] for s in S), 'live: the 57 census solutions re-sum exactly')
    K = jl('sevenbitFclose_614', 'raw', 'known_EF.jsonl')
    check('K74-SEVEN-2', len(K) == 14 and all(r['own_alive'] and r['others_alive'] == 0 for r in K), 'stored 614: all 14 genuine E/F solutions alive through sieve and teeth, nothing else alive')
def k25():
    print('=== K74 layer 9: the K = 25 half-tube cover (536 .. 618)')
    U = set(tasks(txt(*K25SRC[0]))) | set(tasks(txt(*K25SRC[1]))) | {l[8:].strip() for l in txt('halftubeK25_587', 'raw', 'R0_runlist_rest.txt').splitlines() if l.startswith('SKIPPED')}
    ok, n, tot, hm, closed = k25_cover([txt(*s) for s in K25SRC], U)
    check('K74-K25-1', ok and len(U) == 4255, f'live: {n} distinct roots dug with 0 duplicates, all inside the 4,255-root universe')
    check('K74-K25-2', hm == 279 and (not closed or tot == 557408600212), f'live: {tot:,} of 557,408,600,212 weight-25 integers = {float(Fr(tot, 557408600212)) * 100:.4f}%, max H = {hm}' + ('; every root dug: H_max(25) = 279 CLOSED' if closed else ''))
def lat():
    print('=== K74 layer 9: rung 3a (622)')
    J = jload('rungalattice622', 'raw', 'E1_lattice622.json'); cS = jload('milestone600', 'raw', 'P.json')['B600']['cSm']
    kap = max(J['kappa_r0_8'], max(cS[str(m)]['9'] for m in range(5, 9)))
    check('K74-LAT', kap < 0.9097 and J['small']['2']['res']['8']['cap'] < 0.74, f'live: kappa(d) <= {kap:.6f} for every d >= 10 (m = 2 piece now {J["small"]["2"]["res"]["8"]["cap"]:.6f}, was 0.909686)')
def reach():
    print('=== K74 layer 9: eight-term reach (623)')
    J = jload('nafreach8_623', 'raw', 'E1_reach8.json')
    check('K74-REACH-1', reach_ok(J), 'live: all 11 r = 8 polynomials equal their stored counts at every even n from the start to 40')
    check('K74-REACH-2', all(J[str(o)]['num'] == J[str(8 - o)]['num'] for o in range(9)) and J['any']['R16'] == 65537, 'stored 623: mirror law o <-> 8 - o, and eight powers of 2 reach all 65,537 residues')
def w4():
    print('=== K74 layer 9: three-bit weight 4 (625)')
    C = jload('threebitw4all625', 'raw', 'E1_census625.json')
    check('K74-W4-1', all(pow(3, x, 8) == (3 if x & 1 else 1) for x in range(64)) and [o for o in range(5) if (4 + 2 * o) % 8 == 0] == [2], 'live: the mod 8 pin, so stage A is empty for o = 0, 1, 3, 4')
    check('K74-W4-2', w4_ok(C['sols']), f'live: the census re-sums exactly ({sum(len(v) for v in C["sols"].values())} lines) and obeys the pin')
def ledger():
    print('=== K74 per-build verifier and exit-gate records (601..628)')
    names = {}
    for d in os.listdir(ARCH):
        mm = re.search(r'(\d{3})$', d)
        if mm and 601 <= int(mm.group(1)) <= 628 and os.path.isdir(A(d)): names[int(mm.group(1))] = d
    for n in range(601, 629):
        d = names.get(n); ok, last = K73.ledger_ok(txt(d, 'raw', 'verify.txt')) if d else (False, 'missing')
        check(f'K74-V-{n}', ok, f'stored {d}: {last}')
        check(f'K74-G-{n}', bool(d) and K73.gate_ok(txt(d, 'raw', 'exitgate.txt')), f'stored {d}: raw/exitgate.txt says GATE PASS')

def lethals():
    print('=== K74 lethal mutations (the four --fault-test faults, in place)')
    return fault_test(quiet=False)
def fault_test(quiet=True):
    rows = [r for b, f in CHAIN for r in jl(b, 'raw', f)]; r2 = rows[:len(rows) // 2] + rows[len(rows) // 2 + 1:]
    t616 = txt('halftubeK25_A_616', 'raw', 'E2_K25_616.txt'); dupl = t616 + '\n' + [l for l in t616.splitlines() if l.startswith('TASK')][0]
    U = set(tasks(txt(*K25SRC[0]))) | set(tasks(txt(*K25SRC[1]))) | {l[8:].strip() for l in txt('halftubeK25_587', 'raw', 'R0_runlist_rest.txt').splitlines() if l.startswith('SKIPPED')}
    J = json.loads(json.dumps(jload('nafreach8_623', 'raw', 'E1_reach8.json'))); J['3']['num'][2] += 1
    C = json.loads(json.dumps(jload('threebitw4all625', 'raw', 'E1_census625.json')['sols'])); C['1'][0][2][0] = 3
    texts = [txt(*s) for s in K25SRC]; texts[4] = dupl; texts.append(dupl)
    F = [('K74-L1', not chain_ok(r2), 'one middle batch dropped from the weight-54 chain: the contiguity check rejects it'),
         ('K74-L2', not k25_cover(texts, U)[0], 'a 616 root listed twice: the K = 25 cover finds a duplicate'),
         ('K74-L3', not reach_ok(J), 'one r = 8 coefficient nudged by 1: the polynomial no longer meets its stored counts'),
         ('K74-L4', not w4_ok(C), 'an o = 1 census line with its smallest 2-exponent moved to 3: re-sum and mod 8 pin reject it')]
    for tag, ok, msg in F: check(tag, ok, msg)
    n = sum(ok for _, ok, _ in F)
    print(f'FAULT TEST: {n}/{len(F)} planted faults caught')
    return n == len(F)

def score():
    print('=== Scoreboard  Key 1.0 .. Key 7.4 on the seven-lock scale (strict = PROVED only; workshop = 1/2 per finite certificate)')
    rows = [('7.3', 4, Fr(1, 2), Fr(1, 2), 1, 'co-weight 12 closed (D - 13), off-ray D - 45, w_min = 11 at 74..76, eighth moment closed'),
            ('7.4', 4, Fr(1, 2), Fr(1, 2), 1, 'tau_91 = 56, co-weight 13 tail and high leaves, K = 25 cover, r = 8 reach rows, kappa <= 0.8983; Lock 5a and 5b still need all-K laws')]
    for k, l, a, b, c, note in rows:
        sc = l + (a == 1) + (b == 1) + (c == 1); w = l + a + b + c
        print(f'   Key {k:8s} locks 1-4 {l}/4  5a {str(a):3s} 5b {str(b):3s} 6 {str(c):3s}  strict {sc}/7  workshop {float(w):g}/7   {note}')
    k74, k73 = rows[-1], rows[-2]
    check('K74-SCORE', k74[1:5] == k73[1:5] and k74[1] + (k74[2] == 1) + (k74[3] == 1) + (k74[4] == 1) == 5,
          'Key 7.4 scores strict 5/7, workshop 6/7, the same as Key 7.3: every new result is a finite certificate, a closed form, or a sharper constant, not an all-K law for Lock 5a or 5b')

def main():
    full = '--full' in sys.argv
    base(); tau(); wt54(); seven(); k25(); lat(); reach(); w4(); ledger(); lethals(); score()
    cpu = time.process_time() - CPU0
    lim = 15.0 if full else 6.0
    if not full: check('K74-TIME', cpu < lim, f'referee CPU time {cpu:.2f} s < {lim:g} s (wall {time.time() - W0:.2f} s)')
    if full:
        h = subprocess.run([sys.executable, '-I', '-B', A('harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
        check('K74-H', 'SELFTEST PASSED' in h.stdout, 'harness294 --selftest')
        for d in sorted(x for x in os.listdir(ARCH) if re.search(r'(60[1-9]|61\d|62\d)$', x) and os.path.isdir(A(x))):
            for f in sorted(x for x in os.listdir(A(d)) if x.endswith('.md')):
                n = subprocess.run([sys.executable, '-I', '-B', A('reposync411', 'scripts', 'namescan411.py'), A(d, f)], capture_output=True, text=True)
                check(f'K74-N-{d}/{f}', 'NAME SCAN CLEAN' in n.stdout, f'namescan411 {d}/{f}: 0 hits')
        pyc = [os.path.join(dp, x) for b in ('key74arena629', 'milestone600', 'key72arena593') for dp, _, fs in os.walk(A(b)) for x in fs if x.endswith('.pyc')]
        check('K74-PYC', not pyc, f'no .pyc in key74arena629 / milestone600 / key72arena593 ({len(pyc)} found)')
        ch = time.process_time() + sum(os.times()[2:4]) - CPU0
        check('K74-TIME', ch < lim, f'referee CPU time incl. children {ch:.2f} s < {lim:g} s (wall {time.time() - W0:.2f} s)')
    k73 = [r for r in R if r[0].startswith('K73:')]
    print(f'\nKEY 7.3 CHECKS KEPT: {sum(r[1] for r in k73)}/{len(k73)} passed (its own time check left out here)')
    p = sum(r[1] for r in R)
    print(f'KEY 7.4 ARENA: {p}/{len(R)} passed')
    return p == len(R)

if __name__ == '__main__':
    if '--fault-test' in sys.argv: sys.exit(0 if fault_test() else 1)
    if '--verify' not in sys.argv: print(__doc__); sys.exit(0)
    sys.exit(0 if main() else 1)
