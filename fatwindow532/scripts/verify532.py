"""Build 532 verify: rebuilds raw/verify.txt (+ harness.txt, namescan.txt).  usage: python3 -I -B fatwindow532/scripts/verify532.py"""
import os, sys, json, subprocess, time
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.normpath(os.path.join(HERE, '..', 'raw')); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    npass += bool(ok); nfail += (not ok); L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1], flush=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
# ---- P0: the density, fresh at a different truncation
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 't1map532.py'), '120', '200000', '/tmp/v532_t1.txt', '/tmp/v532_t1.json'], capture_output=True, env=env, timeout=900)
a = json.load(open('/tmp/v532_t1.json')); b = json.load(open(os.path.join(RAW, 'P0_T1_density.json')))
chk(a['invF'] <= a['tail'] * 1.01 and a['inv1'] <= 2 * a['tail'], f'P0: h = sum (2/3)^t [y < r_t] is invariant for the full map and for T_1 to the truncation tail ({a["invF"]:.1e}, {a["inv1"]:.1e} vs tail {a["tail"]:.1e}, TMAX = 120)')
chk(abs(a['dens'] - b['dens']) < 1e-15 and abs(a['dens'] - a['dens_kac']) < 1e-15, f'P0: predicted 1-density {b["dens"]:.6f} is the same at TMAX 120 and 160, and equals 1/E[return time]')
chk(b['jumps'][:4] == ['3/2', '9/8', '729/512', '5859/4096'], 'P0: the density jumps at g\'s own 1-remainders 3/2, 9/8, 729/512, 5859/4096, ...')
chk(abs(b['twopiece'][0] - b['twopiece'][1]) > 0.05, f'P0: the 2-piece constant guess is not invariant (P_1 weight {b["twopiece"][0]:.4f} vs {b["twopiece"][1]:.4f} on the two sides of 729/512)')
# exact check of the one-step identity P s_c = (2/3)(s_(3/2) + s_F(c)) for c in (1, 3/2) and = (2/3) s_F(c) for c < 1, at rational points
ok = True; TW = Fr(2, 3)
for c in [Fr(5, 4), Fr(7, 5), Fr(1, 3), Fr(9, 10), Fr(13, 9)]:
    Fc = Fr(3, 2) * (c - (1 if c >= 1 else 0))
    for y in [Fr(i, 97) for i in range(1, 145)]:
        lhs = TW * ((1 if TW * y < c else 0) + ((1 if 1 + TW * y < c else 0) if y < Fr(3, 4) else 0))
        rhs = TW * ((1 if c > 1 else 0) + (1 if y < Fc else 0))
        ok &= lhs == rhs
chk(ok, 'P0 lemma (exact rationals): pushing the step [r < c] through the map gives (2/3)([c > 1] + [r < F(c)]) at 720 test points')
# ---- E2
e = json.load(open(os.path.join(RAW, 'E2_forbidden_1e6.json')))
chk(e['undecided1'] == 0 and e['undecided2'] == 0 and e['agree463'], f'E2: F to 10^6 with 0 undecided interval tests; agrees with 463 on [2, 199600]')
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'e2_532.py'), '200000', '/tmp/v532_e2.txt', '/tmp/v532_e2.json'], capture_output=True, env=env, timeout=900)
f = json.load(open('/tmp/v532_e2.json'))
chk(f['F'] == [d for d in e['F'] if d <= 200000], 'E2: a fresh run to 200000 gives exactly the first part of the 10^6 list')
Fl = e['F']; n = len(Fl)
txt = open(os.path.join(RAW, 'E2_forbidden_1e6.txt')).read()
two = 40056 / n; seed = (1978 + 619) / n
chk(n == 47393 and 'by run class L1: 2:40056, 8:4603, 11:1978, 14:619, 16:133, 26:3' in txt, f'E2: |F ∩ [1, 10^6]| = {n}; classes 2:40056, 8:4603, 11:1978, 14:619, 16:133, 26:3')
chk(abs(two - b['two']) < 0.001 and abs(seed - b['seeded']) < 0.001 and abs(n / 1e6 - b['perletter']) < 1e-4,
    f'P0 x E2: the invariant density predicts two-zero share {b["two"]:.4f} (measured {two:.4f}), seeded share {b["seeded"]:.4f} ({seed:.4f}), gaps per letter {b["perletter"]:.6f} ({n / 1e6:.6f})')
# lethal: the uniform density on [1, 3/2) must miss
mu = {}
for Lc in range(1, 80):
    lo = max(Fr(1), 1 + TW ** (Lc + 1)); hi = min(Fr(3, 2), 1 + TW ** Lc); mu[Lc] = (hi - lo) * 2
m2 = (Fr(13, 9) - Fr(4, 3)) * 2
lo8 = 1 + TW ** 9; hi8 = 1 + TW ** 8; m8 = ((hi8 - lo8) - (Fr(6758, 6561) - Fr(20195, 19683))) * 2
rate = m2 + m8 + mu[11] + mu[14] + Fr(463, 1000) * mu[16]
dens_u = 1 / sum((Lc + 1) * m for Lc, m in mu.items())
chk(abs(float(m2 / rate) - two) > 0.01 or abs(float(dens_u) - 0.199278) > 0.005, f'lethal: the uniform density predicts two-zero share {float(m2 / rate):.4f} and 1-density {float(dens_u):.4f}: misses')
# ---- harness, namescan, pyc
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build532.md')], capture_output=True, text=True, env=env).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build532.md: 0 hits')
CUT = time.mktime(time.strptime('2026-12-18', '%Y-%m-%d'))
pyc = [os.path.normpath(os.path.join(dp, f_)) for b_ in ('fatwindow532', 'greedyrise492', 'detour17_463', 'gapblock430') for dp, _, fs in os.walk(os.path.join(ROOT, b_)) for f_ in fs if f_.endswith('.pyc')]
bad = [p for p in pyc if '/fatwindow532/' in p or os.path.getmtime(p) >= CUT]
chk(not bad, f'no .pyc in fatwindow532 and none written into the read-only deps ({len(pyc)} pre-existing archive .pyc)')
L.append(f'\nverify532: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
