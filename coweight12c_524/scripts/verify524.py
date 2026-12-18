# Build 524 verifier -> raw/verify.txt (and raw/harness.txt, raw/namescan.txt)
import sys, os, re, json, subprocess
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1]); npass += bool(ok); nfail += (not ok)
# regression vs 399 (co-weight 11, leaf (4, [4])): archived line, and a fresh rerun (10 s)
arch = open('/mnt/project-files/shadowray399/raw/E2_tree_hot.txt').read()
chk("node (4, [4]): dead base 2062  kills {'6481': 2062}" in arch, "399's archived co-weight 11 leaf (4, [4]): dead, base 2062, all killed by 6481")
subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-shared', '-fPIC', '-o', '/tmp/leafjoin524.so', os.path.join(HERE, 'leafjoin524.c')], check=True)
env = dict(os.environ, SCO='11', PYTHONDONTWRITEBYTECODE='1')
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'leaves524.py'), 'REG', '/tmp/v524_reg_s11_leaf4', '4', '4'], capture_output=True, text=True, env=env)
r = json.loads(open('/tmp/v524_reg_s11_leaf4.txt').read().splitlines()[1])
chk(r['alive'] is False and r['base'] == 2062 and r['killed'] == {'6481': 2062} and r['classes'] == 64,
    f"fresh C-join rerun of co-weight 11 leaf (4, [4]): dead, base {r['base']}, kills {r['killed']}, {r['t']} s (399: 702 s, 484: 1186 s)")
rows = json.load(open(os.path.join(RAW, 'E1_sweep_s12.json')))
js = [x['j'] for x in rows]
chk(js == list(range(22, 3, -1)), f'E1 sweep finished all 19 co-weight 12 top leaves j = 22..4 ({len(rows)} rows)')
dead = [x for x in rows if not x['alive']]
chk(len(dead) == 18 and all(x['j'] >= 5 for x in dead), 'E1: leaves j = 5..22 are DEAD (18/19)')
chk(all(x['base'] == 0 for x in rows if x['j'] >= 17) and all(set(x['killed']) == {'6481'} and x['killed']['6481'] == x['base'] > 0 for x in rows if 5 <= x['j'] <= 16),
    'E1: j = 17..22 have no base rows at all; for j = 5..16 every base row is killed by 6481 alone')
l4 = [x for x in rows if x['j'] == 4][0]
chk(l4['alive'] and l4['base'] == 5013 and l4['killed']['6481'] == 4882 and l4['nalive'] == 131 and l4['classes'] == 14,
    f"E1: leaf (4, [4]) is ALIVE at co-weight 12: base {l4['base']}, 6481 kills {l4['killed']['6481']}, {l4['nalive']} rows survive every stage in {l4['classes']} classes")
pl = open(os.path.join(RAW, 'P0_plant_s12.txt')).read()
pls = re.findall(r'plant (\d+): c = (\d+), n = (\d+), D = (\d+), zeros (\[.*?\]); leaf \((\d+), \[\d+\]\): (ALIVE|DEAD)', pl)
okp = []
for seed, c, n, D, Z, j, v in pls:
    c, n, D, Z = int(c), int(n), int(D), json.loads(Z)
    okp.append(v == 'ALIVE' and c > 1 and c * 2 ** (n + 1) + 1 + 2 * sum(3 ** z for z in Z) == 3 ** D and len(Z) == 12 and int(j) == Z[0])
chk(len(okp) == 2 and all(okp), f'lethal: 2/2 planted genuine 12-zero c != 1 solutions (exact identities rechecked) stay ALIVE on their own leaves j = {[p[5] for p in pls]}, inside the 6481 zone')
src = open(os.path.join(HERE, 'leaves524.py')).read()
chk("keyD = ('dir', L0, tuple(gA), tuple(gBg), Mb)" in src, 'side-B cache key includes the B grouping (the bug that crashed the first subtree run is fixed)')
sub = json.load(open(os.path.join(RAW, 'E2_subtree4_s12.json')))
first3 = {(r['k'], tuple(r['E'])): r for r in sub['rows']}
cr = open(os.path.join(RAW, 'E2_subtree4_s12_crashed_run.log')).read()
same = all(f"node ({k}, {list(E)}): {'ALIVE' if first3[(k, E)]['alive'] else 'dead'} base {first3[(k, E)]['base']}" in cr for (k, E) in [(5, (4,)), (5, (4, 5)), (6, (4, 5))] if (k, E) in first3)
chk(same and (5, (4,)) in first3, 'E2: the subtree nodes computed before the crash agree with the fixed rerun')
nd = sum(not r['alive'] for r in sub['rows']); na = sum(r['alive'] for r in sub['rows'])
chk(len(sub['rows']) >= 3, f'E2 subtree below leaf (4, [4]): {len(sub["rows"])} nodes searched ({nd} dead, {na} alive), {len(sub["open"])} left open at the deadline')
# closure: every alive node has both children (k+1, E) and (k+1, E + [k+1]) searched; the leaves of that tree are all dead
nodes = {(r['k'], tuple(r['E'])): r['alive'] for r in sub['rows']}
root = (4, (4,)); frontier = [root]; leaves = []; complete = True
while frontier:
    k_, E_ = frontier.pop(); kids = [(k_ + 1, E_), (k_ + 1, E_ + (k_ + 1,))]
    for c in kids:
        if c not in nodes: complete = False; continue
        (frontier if nodes[c] else leaves).append(c)
chk(complete and not sub['open'] and all(not nodes[c] for c in leaves) and len(leaves) == 7,
    f'E2 closure: the binary split tree below leaf (4, [4]) is complete with {len(leaves)} terminal nodes, all dead, 0 open => leaf (4, [4]) is closed')
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build524.md')], capture_output=True, text=True).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build524.md: 0 hits')
pyc = [os.path.normpath(os.path.join(dp, f)) for b in ('coweight12c_524', 'shadowray399', 'axes324', 'coweight12leaves_484', 'coweight12full_453') for dp, _, fs in os.walk(os.path.join(ROOT, b)) for f in fs if f.endswith('.pyc')]
import time as _t
CUT = _t.mktime(_t.strptime('2026-12-18', '%Y-%m-%d'))   # this overnight run started 2026-12-18; older .pyc are archive state, left untouched
own = [p_ for p_ in pyc if '/coweight12c_524/' in p_]; new_ = [p_ for p_ in pyc if os.path.getmtime(p_) >= CUT]
chk(not own and not new_, f'no .pyc in coweight12c_524, and no .pyc written into the read-only deps by this run ({len(pyc) - len(new_)} pre-existing archive .pyc in axes324, untouched)')
L.append(f'\nverify524: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
