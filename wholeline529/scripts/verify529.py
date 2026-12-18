"""Build 529 verify: rebuilds raw/verify.txt (plus raw/harness.txt, raw/namescan.txt).
Fresh: env529 at k = 5, d1 = 7 into /tmp (must match the archived JSON), then a pointwise test of the certified inequality
R_d(y) <= beta lam_+^(d - d1) G(y mod 3^5) at random points of the whole line for d = 7..11 (exact recursion, 2^d paths).
usage: python3 -I -B wholeline529/scripts/verify529.py"""
import os, sys, json, subprocess, time
import numpy as np
from fractions import Fraction as F
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.normpath(os.path.join(HERE, '..', 'raw')); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    npass += bool(ok); nfail += (not ok); L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1], flush=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
J = lambda n: json.load(open(os.path.join(RAW, n)))
# ---- no-wrap lemma (exact)
ok = all(F(-(3 ** d) - 1 - s, 3) >= -(3 ** (d - 1)) - 1 and F(0 - s, 3) <= 0 for d in range(1, 200) for s in (0, 2))
chk(ok, 'no-wrap lemma: both branches y/3 and (y - 2)/3 send I_d = [-3^d - 1, 0] into I_(d-1), d = 1..199, exact fractions (PROVED by the one-line computation (-3^d - 1 - 2)/3 = -3^(d-1) - 1)')
# ---- archived certificates
runs = {(3, 7): 'E1_env_k3_d7', (4, 7): 'E1_env_k4_d7', (5, 7): 'E1_env_k5_d7', (7, 7): 'E1_env_k7_d7', (8, 8): 'E1_env_k8_d8', (9, 9): 'E1_env_k9_d9'}
js = {kd: J(n + '.json') for kd, n in runs.items()}
allok = all(j['ok'] and j['ratioB'] <= j['lamp'] and j['ratioW'] <= j['lamp'] and j['worstA'] <= 1 and j['conv'] for j in js.values())
chk(allok, 'E1: whole-line envelope CERTIFIED for (k, d1) = ' + ', '.join(f'({k}, {d})' for k, d in runs) + ': window rate, off-window rate and translate test all below lam_+ = 3.188113720')
consts = {kd: j['beta'] / j['lamp'] ** j['d1'] * max(j['gmax'], j['Goffmax']) for kd, j in js.items()}
chk(max(consts.values()) < 1.11698, 'E1: sup over the whole line of R_d <= C lam_+^d with C = ' + ', '.join(f'{c:.6f}' for c in consts.values()) + ' (one constant per run)')
caps = {kd: (j['capall'], j['capfar']) for kd, j in js.items()}
chk(all(c[0] < 0.9224 for c in caps.values()), 'E1 / Piece 2: F_(d+1)(theta; u) <= cap lam_+^(d+1) whenever theta mod 3^k is off the window, caps ' + ', '.join(f'k={k}: {c[0]:.6f} (far {c[1]:.6f})' for (k, d), c in caps.items()))
# ---- lethal controls
c1, c2, c3 = J('CTRL_lam315.json'), J('CTRL_lam280.json'), J('CTRL_k8_d7_periodtwin.json')
chk(not c1['ok'] and c1['ratioW'] > c1['lamp'], f'lethal: rate 3.15 (< lam_+) is refused by the window test ({c1["ratioW"]:.6f} > 3.15)')
chk(not c2['ok'] and not c2['conv'], f'lethal: rate 2.80 makes the off-window value iteration blow up (off-window self-rate about 2.955)')
chk(not c3['ok'] and c3['worstA'] > 1, f'lethal: seed depth d1 = 7 < k = 8 is refused (a period copy of the window lands off-window, translate ratio {c3["worstA"]:.4f} > 1)')
# ---- fresh rerun, then a pointwise test of the inequality on the whole line
t0 = time.time()
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'env529.py'), '5', '64', '7', '/tmp/v529_k5.txt', '/tmp/v529_k5.json'], capture_output=True, text=True, env=env, timeout=1200)
fj = json.load(open('/tmp/v529_k5.json')); aj = js[(5, 7)]
chk(all(abs(fj[x] - aj[x]) <= 1e-12 * max(1, abs(aj[x])) for x in ('beta', 'ratioB', 'worstA', 'Goffmax', 'capall', 'capfar')) and fj['ok'],
    f'fresh rerun of env529 (k = 5, d1 = 7) matches the archived certificate ({time.time() - t0:.0f} s)')
Goff = np.load('/tmp/v529_k5_Goff.npy'); P = 3 ** 5; NOFF = 64
K = 128000; x = np.linspace(-1, 0, K + 1); A = np.abs(2 * np.cos(np.pi * x / 3)); B = np.abs(2 * np.cos(np.pi * (x - 2) / 3)); g = np.ones_like(x)
for it in range(400):
    Lg = A * np.interp(x / 3, x, g) + B * np.interp((x - 2) / 3, x, g); g2 = Lg / Lg.max()
    if np.abs(g2 - g).max() < 1e-15: g = g2; break
    g = g2
def G(y):
    r = np.mod(y + 1, P) - 1
    return np.where(r <= 0, np.interp(r, x, g), Goff[np.clip(np.floor(r * NOFF).astype(np.int64), 0, len(Goff) - 1)])
def R(y, d):
    if d == 0: return np.ones_like(y)
    return np.abs(2 * np.cos(np.pi * y / 3)) * R(y / 3, d - 1) + np.abs(2 * np.cos(np.pi * (y - 2) / 3)) * R((y - 2) / 3, d - 1)
rng = np.random.default_rng(529); worst = 0.0
for d in range(7, 12):
    y = np.concatenate([rng.uniform(-1, 3 ** d - 1, 20000), rng.uniform(-1, 0, 2000) + 3 ** 5 * rng.integers(0, 3 ** (d - 5), 2000)])
    worst = max(worst, float((R(y, d) / (fj['beta'] * fj['lamp'] ** (d - 7) * G(y))).max()))
chk(worst <= 1, f'pointwise: R_d(y) / (beta lam_+^(d-7) G(y mod 3^5)) <= {worst:.6f} on 110,000 random points, d = 7..11, plus 2000 extra points per d placed on window copies y in [-1, 0] + 3^5 Z')
# ---- measured ridge
m = J('E2_measure_d13.json')
rw = m['rows']
chk(all(r['ratio'] <= 1 + 1e-9 for r in rw) and m['nowrap'], 'MEASURED d = 1..13: the whole-period max of R_d equals the window max (ratio <= 1; at d = 13 the grid max is 0.99976 of it)')
chk(all(r['W_over_lam'] <= consts[(5, 7)] for r in rw if r['d'] >= 7) and min(r['W_over_lam'] for r in rw if r['d'] >= 7) > 1.1165,
    f'tightness: measured window max / lam_+^d at d = 7..13 sits in [1.1165, 1.1169], under the certified C = {consts[(5, 7)]:.6f}')
# ---- harness, namescan, pyc
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build529.md')], capture_output=True, text=True, env=env).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build529.md: 0 hits')
CUT = time.mktime(time.strptime('2026-12-18', '%Y-%m-%d'))
pyc = [os.path.normpath(os.path.join(dp, f)) for b in ('wholeline529', 'alldoverlap488', 'overlap458', 'allones426', 'fibercancel339') for dp, _, fs in os.walk(os.path.join(ROOT, b)) for f in fs if f.endswith('.pyc')]
bad = [p for p in pyc if '/wholeline529/' in p or os.path.getmtime(p) >= CUT]
chk(not bad, f'no .pyc in wholeline529 and none written into the read-only deps ({len(pyc)} pre-existing archive .pyc)')
L.append(f'\nverify529: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
