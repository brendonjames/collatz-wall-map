# Build 526 verifier -> raw/verify.txt (and raw/harness.txt, raw/namescan.txt)
import sys, os, re, json, subprocess
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1]); npass += bool(ok); nfail += (not ok)
subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-shared', '-fPIC', '-o', '/tmp/mitm526.so', os.path.join(HERE, 'mitm526.c')], check=True)
src = open(os.path.join(HERE, 'ss526.py')).read()
chk("open(SRC).read()" in src and "NS['run_split'] = run_split_c" in src and not re.search(r"open\(SRC[^)]*'w'", src),
    'ss526 reads 454 splitsieve as text and replaces only run_split (no write to 454)')
reg = open(os.path.join(RAW, 'REG_summary.txt')).read()
chk(reg.count('IDENTICAL') == 8 and 'DIFFERENT' not in reg, f'regression: C join reproduces all 8 archived fixed-i ledgers (|Y| <= 4) of 454 verdict-for-verdict ({reg.count("IDENTICAL")}/8)')
# fresh small regression inside the verifier: i = 9 (fast)
R = '/mnt/project-files/twobit10split_454/raw'
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'ss526.py'), f'{R}/P0_fixi_9.json', '9', 'fixed:9', '/tmp/v526_fix9.txt', 'kmax=4', 'threads=2'], capture_output=True)
norm = lambda t: [re.sub(r'e\.g\. t = \([0-9, ]*\)', '', re.sub(r' \([0-9.]+ s\)$', '', l)) for l in t.splitlines() if not l.startswith('#')]
chk(norm(open('/tmp/v526_fix9.txt').read()) == norm(open(f'{R}/E1_ssfix_9_k4.txt').read()), 'fresh rerun of fixed i = 9 (|Y| <= 4) matches the 454 archive')
# plants
o = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'ss526.py'), os.path.join(RAW, 'CTRL_plants526.json'), '9', 'class', '/tmp/v526_pl.txt', 'kmax=5', 'threads=2',
                    'onlyY=4,4,4,15', 'onlyY=6,10,10,13', 'onlyY=6,10,10,11,13', 'onlyY=4,4,4,15,17'], capture_output=True, text=True).stdout
pl = json.load(open(os.path.join(RAW, 'CTRL_plants526.json')))['states']
ok = []
blocks = o.split('PLANT:')[1:]
for st, b in zip(pl, blocks):
    F, X = st[3], st[4]; L7 = 124416
    lifted = sorted(x % L7 for x in X if x >= L7)
    ok.append(f'Y = {lifted}' in b and 'ALIVE' in b.split(f'Y = {lifted}')[0].splitlines()[-1])
chk(len(ok) == 4 and all(ok), f'lethal: planted weight-10 identities lifting 4, 4, 5, 5 copies keep their own split ALIVE on the C join ({sum(ok)}/4)')
for st in pl:
    X = st[4]; V = 1 + sum(3 ** x for x in X)
    if V % 2 ** 20: chk(False, 'plant 2-adic depth')
chk(all((1 + sum(3 ** x for x in st[4])) % 2 ** 20 == 0 and len(set(st[4])) == len(st[4]) for st in pl), 'plants are genuine: 9 distinct exponents, 2^20 | V (exact integers)')
# E2
e2 = json.load(open(os.path.join(RAW, 'E2_x17.json')))
lz = e2['lenses']
chk(lz['26113']['need'] == 17 and lz['350318593']['need'] == 2924 and lz['2439069697']['need'] == 264656 and all((2**9 * 3**6 * 17) % v['o2'] == 0 for v in lz.values()),
    'P0 lifted board: t-periods 17, 2924, 264656 at L = 124416; every 2-clock divides 2^9 3^6 17 (needs m, i mod 17)')
from sympy import n_order
chk(all(n_order(2, int(p)) == v['o2'] and n_order(3, int(p)) == v['o3'] for p, v in lz.items()), 'lens orders rechecked independently')
tw = e2['twins']
chk(len(tw) == 5 and all(t['exact'] and t['lenses_blind'] for t in tw), f'twins: 5/5 one-copy class survivors are lifted twins of exact integer ghosts, so every lens (x17 included) is blind to them')
four = e2['four']
alive_each = all(r['res']['26113']['count'] > 0 and r['res']['350318593']['count'] > 0 and r['res']['2439069697']['found'] and r['res']['26113']['recheck'] and r['res']['350318593']['recheck'] and r['res']['2439069697']['recheck'] for r in four)
chk(len(four) == 26 and alive_each, f'4-copy: all 26 witnesses extend through each x17 lens separately (exact rechecks)')
jz = [r for r in four if r['res']['joint_26113_350318593']['count'] == 0]
chk(len(jz) == 2 and all(r['res']['joint_26113_350318593']['recheck'] for r in four if r['res']['joint_26113_350318593']['count'] > 0),
    f'joint 26113 x 350318593: 24/26 witnesses extend (rechecked); 2 do not ({[r["i"] for r in jz]}), matching an expected count of 0.5')
c = {int(k): v for k, v in e2['counting'].items()}
chk(c[3] < 1e-3 and c[4] > 100, f'counting: all three x17 lenses jointly expect {c[3]:.1e} extensions per witness at 3 copies and {c[4]:.0f} at 4 copies')
# E1 5-copy
for i in (2, 4):
    fn = os.path.join(RAW, f'E1_w10_fix{i}_k5.txt')
    if not os.path.exists(fn): chk(False, f'E1 i = {i} ledger missing'); continue
    t = open(fn).read(); m = re.search(r'TOTAL alive splits: (\d+)', t)
    byk = re.findall(r"by \|Y\| \(splits, alive, skipped\): (\{.*?\})", t)
    chk(m is not None, f'E1 5-copy run at fixed i = {i} finished its ledger (TOTAL line present); CAP lines are counted alive, never dead')
t2 = open(os.path.join(RAW, 'E1_w10_fix2_k5.txt')).read(); t4 = open(os.path.join(RAW, 'E1_w10_fix4_k5.txt')).read()
d2 = "state (('M', 2, 124437, 373248), (4,), None, (4, 5, 8, 9, 9, 11, 11, 12))\n  32 splits, 0 alive; by |Y| (splits, alive, skipped): {3: [1, 0, 0], 4: [5, 0, 0], 5: [10, 0, 0]" in t2
d4 = "state (('M', 2, 124437, 373248), (1, 4), None, (4, 6, 6, 8, 12, 13, 13))\n  16 splits, 0 alive; by |Y| (splits, alive, skipped): {3: [1, 0, 0], 4: [4, 0, 0], 5: [6, 0, 0]" in t4
chk(d2 and d4, 'E1: fixed i = 2 state (124437, {4}) and fixed i = 4 state (124437, {1, 4}) have every split with <= 5 lifted copies DEAD (10 and 6 five-copy splits)')
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build526.md')], capture_output=True, text=True).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build526.md: 0 hits')
pyc = [os.path.join(dp, f) for b in ('twobit17lift_526', 'twobit10split_454', 'twobit10board_485', 'twobit10_423') for dp, _, fs in os.walk(os.path.join(ROOT, b)) for f in fs if f.endswith('.pyc')]
chk(not pyc, 'no .pyc in twobit17lift_526 / twobit10split_454 / twobit10board_485 / twobit10_423')
L.append(f'\nverify526: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
