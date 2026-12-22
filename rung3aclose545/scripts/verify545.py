# Build 545 verifier. Writes raw/verify.txt.   python3 -I -B scripts/verify545.py
import os, sys, json, subprocess, math, random
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
J = lambda f: json.load(open(os.path.join(RAW, f)))
env = J('env_k9_d9.json'); env529 = json.load(open(os.path.join(ROOT, 'wholeline529', 'raw', 'E1_env_k9_d9.json')))
chk(f"envelope rebuilt from 529's script reproduces 529's k = 9 certificate (ok, beta, lam_+, capall {env['capall']:.6f})",
    env['ok'] and abs(env['beta'] - env529['beta']) < 1e-6 * env529['beta'] and abs(env['lamp'] - env529['lamp']) < 1e-12 and abs(env['capall'] - env529['capall']) < 1e-9)
E = J('E1_lattice_k9.json')
chk(f"E1: c_r(Ghat) non-increasing in r (push lemma sanity), c_9 = {E['cG'][9]:.6f}", E['mono'] and all(E['cG'][r + 1] <= E['cG'][r] * (1 + 1e-9) for r in range(len(E['cG']) - 1)))
chk(f"E1: Ghat really touches the window value at the edges (ratio {E['Ghat_edge'][0]:.6f} >= 1: the edge is why the naive comparison fails)", min(E['Ghat_edge']) >= 1.0)
chk(f"E1: m >= 9 branch cap (beta/lam^9) c_9 max g = {E['kap_big']:.6f} < 1", E['kap_big'] < 1)
chk(f"E1: m = 2..8 branch caps all < 1 (max {max(E['kap_small'].values()):.6f})", len(E['kap_small']) == 7 and max(E['kap_small'].values()) < 1)
chk(f"E1: lattice sliver cap kappa_lat = {E['kap']:.6f} < 1 for every d >= 10", E['kap'] < 1 and abs(E['kap'] - max(E['kap_big'], max(E['kap_small'].values()))) < 1e-12)
C = J('CTRL_all_s.json')
chk(f"lethal control: let s = 0 mod 3 back in (the window itself, i.e. the ridge): cap {C['kap']:.4f} > 1.11, NOT closed", C['kap'] > 1.11)
P0 = open(os.path.join(RAW, 'P0_unroll.txt')).read()
chk('P0: unrolling identity, 5000 exact-argument tuples: PASS', 'P0 (1)' in P0 and 'PASS' in P0.split('\n')[0])
chk('P0 control: a shift that is not a multiple of 3 breaks the naive unrolling on 500/500 tuples', '500/500' in P0)
chk('P0: pointwise lattice values sit below the certified cap', 'P0 (2)' in P0 and P0.strip().split('\n')[-1].endswith('PASS'))
# fresh mini-check of the identity in verify (exact arguments, d <= 7)
a = lambda y: abs(2 * math.cos(math.pi * float(y % 3) / 3)); b = lambda y: abs(2 * math.cos(math.pi * float((y - 2) % 3) / 3))
def R(d, y):
    if d == 0: return 1.0
    y = y % 3 ** d; return a(y) * R(d - 1, y / 3) + b(y) * R(d - 1, (y - 2) / 3)
def paths(w, r):
    Lp = [(1.0, w)]
    for _ in range(r): Lp = [(t * a(y), y / 3) for t, y in Lp] + [(t * b(y), (y - 2) / 3) for t, y in Lp]
    return Lp
random.seed(54545); worst = 0
for _ in range(300):
    d = random.randint(2, 7); r = random.randint(1, d); s = random.randint(-500, 500); w = -Fr(random.randrange(10**6), 10**6)
    worst = max(worst, abs(R(d, w + s * 3 ** r) - sum(t * R(d - r, y + s) for t, y in paths(w, r))) / R(d, w + s * 3 ** r))
chk(f'fresh: unrolling identity on 300 new tuples (d <= 7), max rel. error {worst:.1e}', worst < 1e-12)
# a(theta) = a(w) for theta = w + s 3^r, r >= 1  (the weights only see theta mod 3)
chk('fresh: weights are 3-periodic in absolute value, a(y + 3) = a(y), b(y + 3) = b(y) at 1000 points', all(abs(a(Fr(i, 997) + 3) - a(Fr(i, 997))) < 1e-14 and abs(b(Fr(i, 997) + 3) - b(Fr(i, 997))) < 1e-14 for i in range(-500, 500)))
G = J('E2_chain.json')
chk(f"E2: all-d cap max(0.970415, 0.820941, 0.922337, kappa_lat) = {G['KAPALL']:.6f} < 1", G['KAPALL'] < 1 and abs(G['KAPLAT'] - E['kap']) < 1e-12)
chk(f"E2: deep groups summable (q = {G['q']:.4f} < 1) and the global constant is finite: V_m <= {G['Ctot']:.4f} lam_+^m", G['q'] < 1 and 0 < G['Ctot'] < 10)
chk(f"E2: per-trit rate sqrt(lam_+/4) = {G['per_trit']:.7f} (= 0.8927645) replaces 339's {G['per_trit_339']:.6f}", abs(G['per_trit'] - 0.8927645) < 5e-8 and abs(G['per_trit_339'] - 0.897791) < 5e-7)
chk("E2: 458's ell(beta) <= 18 theorem reproduced unchanged inside chain545 (0.892206)", abs(G['theorem458']['18']['per_trit'] - 0.892206) < 5e-7)
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:])
chk('harness294 blindspot selftest passed', 'SELFTEST PASSED' in h.stdout)
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build545.md')], capture_output=True, text=True).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns)
chk('namescan411 on build545.md: 0 hits', 'NAME SCAN CLEAN' in ns)
L.append(f'\nverify545: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
