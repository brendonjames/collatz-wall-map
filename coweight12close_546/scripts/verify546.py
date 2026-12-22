"""Build 546 verify: rebuilds raw/verify.txt (+ harness.txt, namescan.txt).
Checks the checkpointed split-tree driver against 524's archived node record, its resume rule, and the honest record of the (3, [3]) root
attempt.  The live rerun of node (10, [4, 5]) takes about 35 s.  usage: python3 -I -B coweight12close_546/scripts/verify546.py"""
import os, sys, json, subprocess, shutil, re
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.normpath(os.path.join(HERE, '..', 'raw')); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    npass += bool(ok); nfail += (not ok); L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1], flush=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', SCO='12')
arch = json.load(open(os.path.join(ROOT, 'coweight12c_524', 'raw', 'E2_subtree4_s12.json')))
ref = [r for r in arch['rows'] if r['k'] == 10 and r['E'] == [4, 5]][0]
keys = ('alive', 'base', 'nalive', 'classes', 'killed')
rec = [json.loads(l) for l in open(os.path.join(RAW, 'reg_10_45.jsonl')) if l.strip()]
chk(len(rec) == 1 and all(rec[0][k] == ref[k] for k in keys), f'regression (archived): node (10, [4, 5]) through the 546 driver = 524\'s record (dead, base {ref["base"]}, kills {ref["killed"]})')
lg = open(os.path.join(RAW, 'reg_10_45.log')).read()
chk('resumed 1 finished nodes' in lg and lg.count('node (10, [4, 5])') == 1, 'checkpoint: the second run resumed the finished node from the jsonl and searched nothing again')
# live: fresh driver run in a scratch copy of the script folder (so the archived raw is not touched)
tmp = '/tmp/v546'; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp + '/scripts'); os.makedirs(tmp + '/raw')
shutil.copy(os.path.join(HERE, 'tree546.py'), tmp + '/scripts/tree546.py')
r = subprocess.run([sys.executable, '-I', '-B', tmp + '/scripts/tree546.py', 'live', '900', '10', '4,5'], capture_output=True, text=True, env=env, timeout=1200)
lv = [json.loads(l) for l in open(tmp + '/raw/live.jsonl') if l.strip()] if os.path.exists(tmp + '/raw/live.jsonl') else []
chk(len(lv) == 1 and all(lv[0][k] == ref[k] for k in keys), 'live: node (10, [4, 5]) recomputed now through the driver matches 524 field for field')
t3 = open(os.path.join(RAW, 'tree3_s12.log')).read()
m = re.search(r'stopped by hand: root node \(3, \[3\]\) had not returned after (\d+) s', t3)
chk(m is not None and not os.path.exists(os.path.join(RAW, 'tree3_s12.jsonl')) or (m and open(os.path.join(RAW, 'tree3_s12.jsonl')).read().strip() == ''),
    f'hot leaf (3, [3]): the root node did not return in {m.group(1) if m else "?"} s of wall time; 0 nodes finished, so the leaf stays OPEN (recorded, not claimed)')
src = open(os.path.join(HERE, 'tree546.py')).read()
chk("sys.path.insert(0, '/mnt/project-files/coweight12c_524/scripts')" in src and 'dont_write_bytecode = True' in src, 'the driver imports 524\'s engine read-only with bytecode off')
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build546.md')], capture_output=True, text=True, env=env).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build546.md: 0 hits')
pyc = [os.path.join(dp, f_) for b_ in ('coweight12close_546', 'coweight12c_524') for dp, _, fs in os.walk(os.path.join(ROOT, b_)) for f_ in fs if f_.endswith('.pyc')]
chk(not [p for p in pyc if 'coweight12close_546' in p], f'no .pyc in coweight12close_546 ({len(pyc)} pre-existing elsewhere)')
L.append(f'\nverify546: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
