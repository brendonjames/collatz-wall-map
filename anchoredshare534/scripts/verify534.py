"""Build 534 verify: rebuilds raw/verify.txt (+ harness.txt, namescan.txt).  usage: python3 -I -B anchoredshare534/scripts/verify534.py"""
import os, sys, json, subprocess, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.normpath(os.path.join(HERE, '..', 'raw')); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    npass += bool(ok); nfail += (not ok); L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1], flush=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
a54, a98 = json.load(open(os.path.join(RAW, 'P0_anchor_5_4.json'))), json.load(open(os.path.join(RAW, 'P0_anchor_9_8.json')))
chk(a54['twin_bad'] == 0 and a98['twin_bad'] == 0 and a54['twin_ok'] > 10 ** 5 and a98['twin_ok'] > 10 ** 5,
    f'P0: every birth has an anchored twin, width min((p/q)(b - a), 1/2): 5/4 {a54["twin_ok"]} births to n = 13, 9/8 {a98["twin_ok"]} to n = 9, 0 failures')
r = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'anchor534.py'), '5', '4', '10', '8', '/tmp/v534.txt', '/tmp/v534.json'], capture_output=True, env=env, timeout=600)
f = json.load(open('/tmp/v534.json'))
chk(f['S'] == a54['S'][:11] and f['B'] == a54['B'][:11] and f['twin_bad'] == 0, 'P0: fresh 5/4 rerun to n = 10 identical (S_open, births)')
s494 = open(os.path.join(ROOT, 'openpiece494', 'raw', 'E1_pieces_5_4.txt')).read()
chk(all(f' {a54["S"][n]} ' in s494 or f' {a54["S"][n]}  ' in s494 for n in (5, 9, 12)), 'P0: S_open on 5/4 matches 494 (n = 5, 9, 12)')
inc = [a54['X'][n] - a54['X'][n - 1] for n in range(2, len(a54['X']))]
chk(all(inc[i + 1] < inc[i] for i in range(3, len(inc) - 1)), f'E1: the closed-side excess X(n) on 5/4 has shrinking increments ({", ".join(f"{x:.4f}" for x in inc[-4:])}); X(13) = {a54["X"][-1]:.4f}')
chk(all(a54['A'][str(j)][m] >= 2 ** m for j in range(1, 9) for m in range(11)) and a54['A']['8'][10] > 2 ** 10, 'E1: A(2^-j, m) >= (q/2)^m for every j (the point bound), and a 2^-8 anchored piece already beats it at m = 10')
# E2
e = json.load(open(os.path.join(RAW, 'E2_piece3_w5_9.json')))
chk(e['S'][24] == 415837 and abs(e['lam'] - 1.6686) < 2e-4, f'E2: S_open(24) = 415,837 (494); 3-state model eigenvalue {e["lam"]:.5f}')
st = e['stat']
chk(abs(st[0] - 0.707) < 0.001 and abs(st[1] - 0.242) < 0.001 and abs(st[2] - 0.051) < 0.001, f'E2: model mix {st[0]:.4f} / {st[1]:.4f} / {st[2]:.4f} reproduces 494\'s 70.7 / 24.2 / 5.1')
M = e['M']
chk(M[0][2] == 0 and M[2] == [0.0, 2.0, 0.0], 'E2: structural zeros: a 1-piece word never has a 3-piece child; a 3-piece word always has exactly two 2-piece children')
# lethal: the uniform mix (1/3 each) is not stationary for M
import numpy as np
u = np.array([1 / 3] * 3) @ np.array(M); u /= u.sum()
chk(np.abs(u - np.array([1 / 3] * 3)).max() > 0.05, 'lethal: a uniform 1/3-1/3-1/3 mix is not a fixed point of the measured matrix')
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build534.md')], capture_output=True, text=True, env=env).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build534.md: 0 hits')
CUT = time.mktime(time.strptime('2026-12-18', '%Y-%m-%d'))
pyc = [os.path.normpath(os.path.join(dp, f_)) for b_ in ('anchoredshare534', 'openpiece494', 'resabovehalf_465', 'widthphase439') for dp, _, fs in os.walk(os.path.join(ROOT, b_)) for f_ in fs if f_.endswith('.pyc')]
bad = [x for x in pyc if '/anchoredshare534/' in x or os.path.getmtime(x) >= CUT]
chk(not bad, f'no .pyc in anchoredshare534 and none written into the read-only deps ({len(pyc)} pre-existing archive .pyc)')
L.append(f'\nverify534: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
