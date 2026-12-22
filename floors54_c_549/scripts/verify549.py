"""Build 549 verify: rebuilds raw/verify.txt (+ harness.txt, namescan.txt).  usage: python3 -I -B floors54_c_549/scripts/verify549.py
Live: compiles both engines (into /tmp), reruns the chain on parents 0..9 with the early-exit engine and the plain one and compares them
with 522's archive, recomputes the orders o_L used for the 47 cell, and re-reads every archived log."""
import os, sys, re, subprocess, filecmp, shutil
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.normpath(os.path.join(HERE, '..', 'raw')); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
import regress549 as RG
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    npass += bool(ok); nfail += (not ok); L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1], flush=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
rd = lambda f: open(os.path.join(RAW, f)).read() if os.path.exists(os.path.join(RAW, f)) else ''
# ---- engines
chk(filecmp.cmp(os.path.join(HERE, 'fast482_copy.h'), os.path.join(ROOT, 'fast108_482', 'scripts', 'fast482.h'), shallow=False)
    and filecmp.cmp(os.path.join(HERE, 'cold405_copy.h'), os.path.join(ROOT, 'raykiller405', 'scripts', 'cold405.h'), shallow=False),
    'fast482_copy.h and cold405_copy.h are byte-for-byte copies of the archived headers')
ok = True
for e in (0, 1):
    ok &= subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', f'-DEARLY={e}', '-o', f'/tmp/v549_fl{e}', os.path.join(HERE, 'fastlift549.c')], capture_output=True).returncode == 0
ok &= subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-DEARLY=1', '-o', '/tmp/v549_cw', os.path.join(HERE, 'coweight549.c')], capture_output=True).returncode == 0
chk(ok, 'fastlift549.c (EARLY = 0 and 1) and coweight549.c compile (into /tmp)')
SW = os.path.join(ROOT, 'floors54_522', 'raw', 'P0_cells_Bw52.txt')
logs = {}
for e in (0, 1):
    od = f'/tmp/v549_out{e}'; shutil.rmtree(od, ignore_errors=True); os.makedirs(od)
    subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'chain549.py'), f'/tmp/v549_fl{e}', SW, od, '600', '10', '0', '54'],
                   capture_output=True, text=True, env=dict(env, W549=f'/tmp/v549_w{e}', OMP_NUM_THREADS='4'), timeout=1200)
    logs[e] = os.path.join(od, 'E1_chain549_T54_from0.txt')
# EARLY = 0 must equal 522 exactly; EARLY = 1 equal up to the cap
n0, ok0, bad0 = RG.compare(logs[0], 10 ** 9) if os.path.exists(logs[0]) else (0, 0, ['missing'])
chk(n0 >= 1 and ok0 == n0, f'live: the plain engine (EARLY = 0) reproduces 522\'s chain logs exactly, min-hist included ({ok0}/{n0} batches)')
n1, ok1, bad1 = RG.compare(logs[1], 54) if os.path.exists(logs[1]) else (0, 0, ['missing'])
chk(n1 >= 1 and ok1 == n1, f'live: the early-exit engine gives identical survivors and identical min-hist below 54 ({ok1}/{n1} batches)')
n, okb, bad = RG.compare(os.path.join(RAW, 'P0_regress_chain549_from0.txt'), 54)
chk(n == 27 and okb == 27, f'archived regression: parents 0..269 with the early-exit engine, {okb}/{n} batches identical to 522 (survivors exact, min-hist exact below 54)')
# ---- E1 push
p = rd('E1_chain549_T54_from1300.txt')
bl = re.findall(r'^batch (\d+)\.\.(\d+) \(bounds \[([\d, ]+)\]\): (CLEARED|SURVIVORS \d+)', p, re.M)
st = re.search(r'== stopped: parents (\d+)\.\.(\d+) processed \((\d+)\), (\d+) certified >= 54, elapsed (\d+)s', p)
contig = bl and int(bl[0][0]) == 1300 and all(int(bl[i + 1][0]) == int(bl[i][1]) + 1 for i in range(len(bl) - 1))
chk(st is not None and contig and all(b[3] == 'CLEARED' for b in bl) and int(st.group(3)) == int(st.group(4)),
    f'E1: push from parent 1300: {st.group(3) if st else "?"} parents in one contiguous run (1300..{st.group(2) if st else "?"}), every batch CLEARED, all certified wt3 >= 54')
tot = 1450 + (int(st.group(3)) if st else 0)
chk(st is not None, f'E1: certified so far: 522\'s 1,450 parents + {st.group(3) if st else "?"} here = {tot:,} of 30,465 parent cells (sorted hardest first)')
# ---- 47 cell
t44 = rd('P0_regress_TH44.txt')
chk('cell c 531440 t 62157 TH 44:' in t44 and '108: 0 (min 47)' in t44 and 'FLOOR over cells (capped at TH = 44): 44' in t44, 'P0: the copied co-weight lifter reproduces 421\'s line for cell (531440, 62157) at threshold 44: 0 survivors, minimum 47')
a, b = rd('P0_classmode_regress_perres.txt'), rd('P0_classmode_regress_class.txt')
ga = re.findall(r'residues in (\d+) -> out (\d+) \(D-pairs (\d+)\)', a); gb = re.findall(r'residues in (\d+) -> out (\d+) \(D-pairs (\d+)\)', b)
chk(ga and ga == gb, f'P0: class mode and per-residue mode give the same residue and D-pair counts at every stage ({ga})')
t48 = rd('P0_cell47_TH48.txt')
m1 = re.search(r'extra L 108 .*?residues in (\d+) -> out (\d+) \(D-pairs (\d+)\), min joint over all lifts (\d+)', t48)
m3 = re.search(r'extra L 90 .*?-> out (\d+) .*?\n.*?SURVIVORS (\d+) residues, floor >= (\d+)', t48, re.S)
chk(m1 and m1.groups() == ('118558', '14', '18', '47'), f'P0: threshold 48: 118,558 residues reach L = 108 and 14 survive it (18 D-pairs), all at joint bound 47')
chk(m3 and m3.group(3) == '47', f'P0: after L = 60 and L = 90 as well, {m3.group(2) if m3 else "?"} residues still sit at 47: the 47 is NOT broken by any modulus this build could afford')
sm = rd('P0_cell47_TH48_smallL.txt')
chk('residues in 14 -> out 19711' in sm, 'P0: the cheap small moduli (L = 49 here) cannot prune: 14 residues x 1,421 lifts -> 19,711 survivors')
# orders used
sys.path.insert(0, os.path.join(ROOT, 'cyclotail341', 'scripts'))
try:
    import lib341 as LB
    want = {108: 30769400156463619560, 60: 441727494120, 90: 1209119645349000, 49: 15269042880, 120: 195851919820989518578800, 144: 135804622021004520236925941760}
    got = {l: LB.ord2(LB.factor_3L(l))[0] for l in want}
    chk(got == want, 'orders of 2 mod the odd part of 3^L - 1 recomputed (lib341, exact factorizations) for L = 49, 60, 90, 108, 120, 144')
except Exception as ex:
    chk(False, f'orders recomputation failed: {ex}')
from math import gcd
lcm = lambda x, y: x // gcd(x, y) * y
M108 = lcm(1596218129234820 * 24928, 30769400156463619560)
chk(lcm(M108, 195851919820989518578800) // M108 == 5542648395519895 and lcm(M108, 135804622021004520236925941760) // M108 == 3163455044349872,
    'P0 pricing: L = 120 and 144 need 5.54e15 and 3.16e15 lifts per residue after L = 108 (the queue\'s route is out of reach)')
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build549.md')], capture_output=True, text=True, env=env).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build549.md: 0 hits')
pyc = [os.path.join(dp, f_) for dp, _, fs in os.walk(os.path.join(HERE, '..')) for f_ in fs if f_.endswith('.pyc')]
chk(not pyc, 'no .pyc in floors54_c_549')
L.append(f'\nverify549: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
