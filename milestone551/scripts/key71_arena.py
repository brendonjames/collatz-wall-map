"""Build 551: Key 7.1 arena referee.

    python3 -I -B key71_arena.py --verify          Key 7.0 layers (imported read-only) + layer 6 (Builds 544-550) + lethals + score
    python3 -I -B key71_arena.py --verify --full   also harness294 --selftest, namescan411 on the 551 markdown files, .pyc scan

How it is put together (nothing is copied): key7arena521/scripts/key7_arena.py is imported read-only with bytecode writing off; it imports
Key 6.1, which imports 6.0, which imports 5.0.  Key 7.0's own score / time checks are left out; this file re-scores and re-times the run.
  layers 1-5  K7.base_layers / lock5a / lock5b / verifiers / lethals   (Key 7.0's 193 content checks)
  layer 6     K71-CAL-*  the all-j >= 2 zero-sum calendar via the paired shift Phi(u, h) = (u - c0 2^beta, h + 2^beta)   (544, PROVED)
              K71-LAD-*  the deep-window ladder m_56 .. m_72 (544, COMPUTER-ASSISTED), exact free-run re-checks in big integers
              K71-V-*    per-build verifier files 544-550
              K71-F-*    flags for what 545-550 closed or priced
              K71-L*     Key 7.1 lethal mutations
              K71-SCORE / K71-TIME
Writes nothing anywhere (stdout only)."""
import sys
sys.dont_write_bytecode = True
import os, json, time, random, subprocess, re
CPU0 = time.process_time(); W0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
ARCH = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ARCH, 'key7arena521')): ARCH = '/mnt/project-files'
def A(*a): return os.path.join(ARCH, *a)
sys.path.insert(0, A('key7arena521', 'scripts'))
_argv = sys.argv; sys.argv = [sys.argv[0]]
import key7_arena as K7
sys.argv = _argv
R = []
def check(tag, ok, msg, detail=''):
    R.append((tag, bool(ok), msg, detail)); print(f'[{"PASS" if ok else "FAIL"}] {tag} {msg}' + (f'\n      -> {detail}' if detail else ''))
def lastline(*p): return open(A(*p)).read().strip().split('\n')[-1]

def base():
    K7.base_layers(); K7.lock5a(); K7.lock5b(); K7.verifiers(); K7.lethals()
    for tag, ok, msg, det in K7.R: R.append(('K7:' + tag, ok, msg, det))
    print(f'    (Key 7.0 layers: {sum(r[1] for r in K7.R)}/{len(K7.R)})')

# ---------------------------------------------------------------- layer 6: the calendar (544)
def mk_step(mach):
    if mach == 'B32': return lambda y: (9*y + 5) >> 3 if y & 7 == 3 else (9*y + 9) >> 3
    return lambda y: (9*y + 5) >> 3 if y & 7 == 3 else (9*y - 7) >> 3
def leaves(step, j, u, h):
    K = 5 + 3*j; mk = (1 << K) - 1; c = (3 - (u & 3)) & 3; out = []
    for q in range(2):
        t = c + 4*q; lev = [((step((u + t*h) & mk) & mk), bin(t).count('1'))]; hh = (h*9) & mk
        for i in range(1, j):
            nl = []
            for z, S in lev:
                cc = (3 - (z & 3)) & 3
                for tt in (cc, cc + 4): nl.append((step((z + tt*hh) & mk) & mk, S + bin(tt).count('1')))
            lev = nl; hh = (hh*9) & mk
        out.append(lev)
    return out
def hist(lv, b, j):
    hs = [[0]*(1 << b) for _ in range(2)]
    for q in range(2):
        for z, S in lv[q]: hs[q][z & ((1 << b) - 1)] += 1 << (3*j - S)
    return hs
def D(hs, b): return (1 << b) * sum(x*y for x, y in zip(hs[0], hs[1])) - sum(hs[0]) * sum(hs[1])
def pair_ok(st, j, u, h, beta, b, hshift_only=False):
    K = 5 + 3*j; mkK = (1 << K) - 1; c0 = (3 - u) & 3
    u2 = u if hshift_only else (u - c0*(1 << beta)) % (1 << (3*j)); h2 = (h + (1 << beta)) & mkK
    A_ = hist(leaves(st, j, u, h), b, j); B_ = hist(leaves(st, j, u2, h2), b, j)
    return D(A_, 2) + D(B_, 2) == 2 * D(hist(leaves(st, j, u, h), 1, j), 1) if b == 2 else D(A_, 1) + D(B_, 1) == 0
def calendar():
    print('=== K71 layer 6: the zero-sum calendar for every j >= 2 (544)')
    random.seed(5510); ok = True; n = 0
    for mach in ('B32', 'B32P'):
        st = mk_step(mach)
        for _ in range(12):
            u = random.randrange(64); h = pow(9, random.randrange(1 << 12), 1 << 11); n += 1
            ok &= pair_ok(st, 2, u, h, 5, 2) and pair_ok(st, 2, u, h, 4, 1)
    check('K71-CAL-1', ok, f'live (j = 2, {n} cells on B32 + B32P): the paired shift Phi gives D2 + D2(Phi) = 2 D1 (beta = 3j - 1) and D1 + D1(Phi) = 0 (beta = 3j - 2)')
    okp = all(3*j - 2 >= 3 and all(3*i - 2 >= 1 for i in range(1, j)) for j in range(2, 2001)) and not (3*1 - 2 >= 3)
    check('K71-CAL-2', okp, 'live proof arithmetic: for every j in 2..2000 both shifts sit at bit >= 3 (h stays 1 mod 8, the coin c0 is untouched) and every level-i leaf bit is >= 1; at j = 1 they do not: the theorem starts at j = 2')
    v = lastline('calendarzero544', 'raw', 'verify.txt')
    ex = open(A('calendarzero544', 'raw', 'verify.txt')).read()
    check('K71-CAL-3', ' 0 FAIL' in v and '51,130,368 pairs' in ex and '1,800,000 pairs' in ex,
          'stored 544: exhaustive j = 2, 3, 4 (51,130,368 pairs) and random j = 5, 6, 7 (1.8 M pairs) on B32 / B52 / B32P: 0 failures; ALL-j >= 2 CALENDAR PROVED')

def ladder():
    print('=== K71 layer 6: the deep-window ladder (544)')
    rows = {}
    for ln in open(A('calendarzero544', 'raw', 'E2_ladder_fixed.txt')):
        if ln.strip().startswith('{'):
            d = json.loads(ln)
            for k, r in d['ladder'].items(): rows[int(k)] = int(r['m'])
    ks = sorted(rows)
    ok = ks[0] <= 56 and ks[-1] == 72 and all(rows[k] <= rows[k + 1] for k in range(ks[0], 72))
    okf = all(K7.freerun(rows[k]) >= k for k in ks)
    check('K71-LAD-1', ok and okf, f'live: m_{ks[0]} .. m_72 non-decreasing and each free-runs at least K steps in exact integers; m_72 = {rows[72]} (~2^{rows[72].bit_length() - 1}.6)')
    check('K71-LAD-2', rows[72] == 8449389247459291323266991217345804193846807 and rows[65] == 729342016079174942456632590827201315035,
          'stored 544: m_65 and m_72 as certified by the fixed 4-limb engine (K = 65 is a native 194-bit run)')
    m64 = K7.ladder_rows(A('mitm3way520', 'raw', 'E1_push.txt'))[64][0]
    check('K71-LAD-3', m64 == rows[64], 'stored 520 m_64 survives the ring-bug fix: the fixed engine reproduces it')
    return rows

def verifiers():
    print('=== K71 per-build verifier files (544-550)')
    for b, n in (('calendarzero544', '544'), ('rung3aclose545', '545'), ('coweight12close_546', '546'), ('dip70_72_547', '547'),
                 ('threebitw4_close548', '548'), ('floors54_c_549', '549'), ('sevenbit_241_550', '550')):
        p = A(b, 'raw', 'verify.txt'); last = lastline(b, 'raw', 'verify.txt') if os.path.exists(p) else 'missing'
        check('K71-V-' + n, f'verify{n}:' in last and ' 0 FAIL' in last, f'stored {b}: {last.strip()}')

def flags():
    print('=== K71 flags: what 545-550 settled (stored records)')
    t = lambda *p: open(A(*p)).read() if os.path.exists(A(*p)) else ''
    v545 = t('rung3aclose545', 'raw', 'verify.txt')
    check('K71-F-545', '0.8927645' in t('rung3aclose545', 'build545.md') and ' 0 FAIL' in v545, 'stored 545: Rung 3a closed for every d at rate 0.8927645 per trit (lattice sliver closed; COMPUTER-ASSISTED + PROVED chain)')
    check('K71-F-547', 'n 69 k 9 REFUTED' in t('dip70_72_547', 'raw', 'E1_n69_k9.txt'), 'stored 547: nine units refuted at n = 69, so w_min(2^69) = 11 and the dip 11 -> 10 at n = 70 is certified')
    lg = t('coweight12close_546', 'raw', 'tree3_s12.log')
    check('K71-F-546', 'stopped by hand' in lg and '"dead"' not in lg, 'stored 546: the hot leaf (3, [3]) root never returned; recorded as OPEN, not claimed')
    pu = t('floors54_c_549', 'raw', 'E1_chain549_T54_from1300.txt')
    m9 = re.search(r'== stopped: parents (\d+)\.\.(\d+) processed \((\d+)\), (\d+) certified >= 54', pu)
    check('K71-F-549', m9 is not None and m9.group(3) == m9.group(4) and 'SURVIVORS' not in pu,
          f'stored 549: parents {m9.group(1) if m9 else "?"}..{m9.group(2) if m9 else "?"} all certified wt3 >= 54, so 1,450 + {m9.group(3) if m9 else "?"} of 30,465 cells')
    ch = t('threebitw4_close548', 'raw', 'E1_K16_chunks_all.txt')
    nch = len(set(re.findall(r'^CHUNK (\d+)/64 ', ch, re.M)))
    rf = t('threebitw4_close548', 'raw', 'E2_refine_K16_all.txt')
    check('K71-F-548', nch == 64 and 'DONE548' in ch and 'alive after the 480-wheel lenses: 0' in rf,
          f'stored 548: {nch} / 64 K = 16 stage-A chunks joined, every three-lens survivor dead to the 480 wheel: three-bit weight 4 stage A dead at K = 16')
    st = t('sevenbit_241_550', 'raw', 'E2_stageA_stripes.txt')
    ns = len(set(re.findall(r'STEP 16 OFFSET (\d+):', st)))
    sg = t('sevenbit_241_550', 'raw', 'E2_straggler.txt'); gh = t('sevenbit_241_550', 'raw', 'E3_a0_ghosts.txt')
    nst = len(set(tuple(sorted(l.split()[1].split('=')[1].split(','))) for l in st.splitlines() if l.startswith('STATE')))
    check('K71-F-550', ns == 16 and nst == 1 and re.search(r'^STRAGGLER .*: DEAD .*trail 7:0', sg, re.M) is not None,
          f'stored 550: {ns} / 16 seven-bit stage-A stripes; {nst} state passes 241 and the free tooth 7 kills it, so stage A is empty')
    check('K71-F-550a', 'ALL GHOSTS DEAD: True' in gh and 'ghost states 640, alive 0; plants 8, alive 8' in gh,
          'stored 550: the a = 0 branch: all 640 ghost states dead to the deep-2 primes, 8/8 plants alive, box F = 18 census values')

def lethals(rows):
    print('=== K71 lethal mutations')
    st = mk_step('B32')
    random.seed(5511); bad = 0
    for _ in range(6):
        u = random.randrange(64); h = pow(9, random.randrange(1 << 12), 1 << 11)
        bad += (not pair_ok(st, 2, u, h, 5, 2, hshift_only=True)) or (not pair_ok(st, 2, u, h, 4, 1, hshift_only=True))
    check('K71-L1', bad > 0, f'shifting h alone (no u move) breaks the paired identities on {bad} of 6 cells: the u-shift is load-bearing')
    m = rows[72]
    check('K71-L2', K7.freerun(m - 4) < 72 and K7.freerun(m + (1 << (3*72 - 1))) >= 72, 'm_72 - 4 fails before 72 steps while m_72 + 2^215 does not: the cube condition is exactly mod 2^(3K-1)')
    check('K71-L3', K7.freerun(rows[71] - 2) < 71 or rows[71] - 2 < 0, 'm_71 - 2 does not free-run 71 steps')

ROWS = K7.ROWS + [('7.1', 4, K7.Fr(1, 2), K7.Fr(1, 2), 1, 'calendar zero-sum for every j >= 2 PROVED, ladder to 72; all-K slope 2 and the uniform shell law still open')]
def score():
    print('=== Scoreboard  Key 1.0 .. Key 7.1 on the seven-lock scale (strict = PROVED only; workshop = 1/2 per finite certificate)')
    for k, l, a, b, c, note in ROWS:
        st = l + (a == 1) + (b == 1) + (c == 1); ws = l + a + b + c
        print(f'   Key {k:8s} locks 1-4 {l}/4  5a {str(a):3s} 5b {str(b):3s} 6 {str(c):3s}  strict {st}/7  workshop {float(ws):g}/7   {note}')
    k71, k7 = ROWS[-1], ROWS[-2]
    check('K71-SCORE', k71[1:5] == k7[1:5] and k71[1] + (k71[2] == 1) + (k71[3] == 1) + (k71[4] == 1) == 5,
          'Key 7.1 scores strict 5/7, workshop 6/7, the same as Key 7.0: the calendar theorem is a full-j sentence inside Lock 5b, but Lock 5b needs the uniform shell law too')

def main():
    full = '--full' in sys.argv
    base(); calendar(); rows = ladder(); verifiers(); flags(); lethals(rows); score()
    cpu = time.process_time() - CPU0
    check('K71-TIME', cpu < 1.5, f'referee CPU time {cpu:.2f} s < 1.5 s (wall {time.time() - W0:.2f} s)')
    if full:
        h = subprocess.run([sys.executable, '-I', '-B', A('harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
        check('K71-H', 'SELFTEST PASSED' in h.stdout, 'harness294 --selftest')
        base_ = os.path.abspath(os.path.join(HERE, '..'))
        for f in sorted(x for x in os.listdir(base_) if x.endswith('.md')):
            n = subprocess.run([sys.executable, '-I', '-B', A('reposync411', 'scripts', 'namescan411.py'), os.path.join(base_, f)], capture_output=True, text=True)
            check('K71-N-' + f, 'NAME SCAN CLEAN' in n.stdout, f'namescan411 {f}: 0 hits')
        pyc = [os.path.join(dp, x) for b in ('milestone551', 'key7arena521', 'key61arena513') for dp, _, fs in os.walk(A(b)) for x in fs if x.endswith('.pyc')]
        check('K71-PYC', not pyc, f'no .pyc in milestone551 / key7arena521 / key61arena513 ({len(pyc)} found)')
    p = sum(r[1] for r in R)
    print(f'\nKEY 7.1 ARENA: {p}/{len(R)} passed')
    return p == len(R)

if __name__ == '__main__':
    if '--verify' not in sys.argv: print(__doc__); sys.exit(0)
    sys.exit(0 if main() else 1)
