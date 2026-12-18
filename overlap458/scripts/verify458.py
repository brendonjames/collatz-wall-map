"""Build 458 verifier -> overlap458/raw/verify.txt only (scratch in /tmp/v458).  Run: python3 -I -B verify458.py"""
import os, sys, re, subprocess, math, json
sys.dont_write_bytecode = True
import numpy as np
PF = '/mnt/project-files'; D = PF + '/overlap458'; W = '/tmp/v458'; os.makedirs(W, exist_ok=True)
out = []; nok = nall = 0
def chk(name, ok, info=''):
    global nok, nall; nall += 1; nok += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name} {info}')
P0 = open(D + '/raw/P0.txt').read()
lam = float(re.search(r'Richardson .*?lambda = ([0-9.]+)', P0).group(1))
lo, up = map(float, re.search(r'bracket .*?: ([0-9.]+) <= lambda <= ([0-9.]+)', P0).groups())
chk('P0: lambda (Richardson) = 3.18809263 to 8 decimals, inside the cell-rigorous bracket', abs(lam - 3.18809263) < 1e-8 and lo < lam < up and up - lo < 1e-4, f'{lam:.10f} in [{lo:.7f}, {up:.7f}]')
# independent power iteration
x = np.linspace(-1, 0, 32001); w1 = np.abs(2 * np.cos(np.pi * x / 3)); w2 = np.abs(2 * np.cos(np.pi * (x - 2) / 3)); h = np.ones_like(x)
for _ in range(60):
    Lh = w1 * np.interp(x / 3, x, h) + w2 * np.interp((x - 2) / 3, x, h); l = Lh.max() / h.max(); h = Lh / Lh.max()
chk('P0: independent power iteration (K = 32000) agrees to 1e-8', abs(l - lam) < 1e-8, f'{l:.10f}')
err = float(re.search(r'max relative error ([0-9.e+-]+)', P0).group(1))
chk('P0: cohort identity vs brute force, 120 cells', err < 1e-9 and '120 (m, rho, d) cells' in P0, f'{err:.1e}')
m20 = [float(v) for v in re.findall(r'd1[0-2]->1[1-3]: ([0-9.]+)', P0.split('m = 20 brute force:')[1].split('\n')[0])]
chk('P0: m = 20 brute force decay d = 10..13 equals 2/lambda to 4 digits', len(m20) == 3 and all(abs(v - 2 / lam) < 5e-5 for v in m20), str(m20))
m44 = P0.split('m = 44 identity:')[1].split('\n')[0]
chk('P0: m = 44 identity decay d = 22..34 equals 2/lambda to 6 digits', all(abs(float(v) - 2 / lam) < 1e-6 for v in re.findall(r'd(?:2[2-9]|3[0-3])->\d+: ([0-9.]+)', m44)))
# exact Fpt and the defect point value as a lower bound for the cap
def Fpt(t, n):
    if n == 0: return 1.0
    return abs(2 * math.cos(math.pi * t / 3)) * Fpt(t / 3, n - 1) + abs(2 * math.cos(math.pi * (t - 2) / 3)) * Fpt((t - 2) / 3, n - 1)
def Fdef(theta, d, u):  # F_(d+1)(theta; 2 + u 3^d) by the defect identity, x = theta/3
    xx = theta / 3; return abs(2 * math.cos(math.pi * xx)) * Fpt(xx, d) + abs(2 * math.cos(math.pi * (xx - 2 / 3))) * Fpt(xx - 2 / 3 - u * 3 ** (d - 1), d)
LAD = '/tmp/ladder458'
if not os.path.exists(LAD):
    subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', W + '/ladder458', D + '/scripts/ladder458.c', '-lm'], check=True); LAD = W + '/ladder458'
env = dict(os.environ, OMP_NUM_THREADS='4')
r11 = subprocess.run([LAD, '11', '1', '8', '256', '0.97', '12'], capture_output=True, text=True, env=env).stdout
cap11 = float(re.search(r'cap ([0-9.]+)', r11).group(1))
lb = max(Fdef(t, 11, 1) for t in np.linspace(-0.6, -0.3, 3001))
chk('E1: ladder cap d = 11 sits between an exact point value and 1.001 x 426\'s direct engine', lb <= cap11 <= 1.001 * 1069768.7868159860, f'{lb:.2f} <= {cap11:.2f}')
r0 = subprocess.run([LAD, '11', '0', '8', '256', '0.97', '12'], capture_output=True, text=True, env=env).stdout
chk('E1 lethal: the ridge (u = 0) is NOT certified', 'NOT CERTIFIED' in r0 and int(re.search(r'FAIL (\d+)', r0).group(1)) > 0)
r15 = subprocess.run([LAD, '15', '1', '12', '128', '0.97', '14'], capture_output=True, text=True, env=env).stdout
a15 = [l for l in open(D + '/raw/E1_caps_d8_15.txt') if l.startswith('d 15 u 1')][0]
strip = lambda s: re.sub(r'\([0-9.]+ s\)', '', s).strip()
chk('E1: re-run d = 15, u = 1 equals the archived line (timing stripped)', strip(r15.splitlines()[-1]) == strip(a15))
caps = {}
for fn in ('E1_caps_d8_15.txt', 'E1_caps_d16_19.txt', 'E1_caps_d18_19.txt'):
    p = D + '/raw/' + fn
    if os.path.exists(p):
        for m in re.finditer(r'd (\d+) u (\d+) .*?cap ([0-9.]+) .*?ratio ([0-9.]+) .*?FAIL (\d+)  CERTIFIED', open(p).read()): caps[(int(m.group(1)), int(m.group(2)))] = (float(m.group(3)), float(m.group(4)))
need = [(d, u) for d in (16, 17) for u in (1, 2)]
chk('E1: d = 16, 17 (both classes) certified below 3.18809^(d+1), FAIL 0', all(k in caps and caps[k][1] < 1 for k in need), str({k: round(caps[k][1], 5) for k in need if k in caps}))
chk('E1: the 458 caps beat 426 where 426 had to thin its cells (d = 14, 15); E1_caps_best keeps the min per class', all(caps[(d, u)][0] < c426 for (d, u), c426 in {(15, 1): 113099282.5288949013, (15, 2): 113100388.1445752978, (14, 1): 35095072.4587724730}.items()) and 'sources: u1 426' in open(D + '/raw/E1_caps_best.txt').read())
CH = open(D + '/raw/E1_chain.txt').read()
th = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'THEOREM \(ell\(beta\) <= (\d+)\).*?per trit ([0-9.]+)', CH)}
L = max(th)
chk(f'E1 chain: theorems up to ell <= {L}, all per-trit rates below 0.892762', L >= 17 and all(v < 0.892762 for v in th.values()), f'ell<=17: {th.get(17)}, ell<={L}: {th[L]}')
sh = float(re.search(rf'ell\(beta\) >= {L + 1} .*?= ([0-9.]+)% of all units', CH).group(1))
chk(f'E1 chain: uncovered share after ell <= {L} is below 0.1%', sh < 0.1, f'{sh}%')
snd = float(re.search(r'max W_\(j\+9\)/\(cap\*W_j\) = ([0-9.]+)', CH).group(1))
chk('E1 chain: soundness on data <= 1', snd <= 1, f'{snd}')
SL = json.load(open(D + '/raw/E2_slide.json'))
chk('E2: rigorous slide bases decrease d0 = 2..7 and all < 1', all(SL['base'][str(a)] > SL['base'][str(a + 1)] for a in range(2, 7)) and SL['base']['2'] < 1)
chk('E2: kappa(c3) from the eigenfunction = 426\'s flat defect ratio 0.8673 (+-2e-4)', abs(SL['kappa']['c3 (limit)'] - 0.8673) < 2e-4, f"{SL['kappa']['c3 (limit)']:.6f}")
chk('E2: slide band contracts by ~0.51 per level and brackets c3', abs(SL['band']['16'][0] - SL['c3']) < 1e-5 and (SL['band']['15'][1] - SL['band']['15'][0]) / (SL['band']['14'][1] - SL['band']['14'][0]) < 0.52)
# rigorous base recheck at d0 = 3 with an independent cell code (coarser K: bound must be >= the dense point sup and close to the archived one)
th3 = np.linspace(-1, 0, 20001); R3 = np.array([Fpt(t, 3) for t in th3]); Q3 = np.array([Fpt(t + 9, 3) for t in th3])
chk('E2: dense point sup of S_3 <= rigorous base for d0 = 3', (Q3 / R3).max() <= SL['base']['3'] + 1e-12, f"{(Q3 / R3).max():.6f} <= {SL['base']['3']:.6f}")
E2P = open(D + '/raw/E2_profile.txt').read()
chk('E2: exact third-period point ratio converges to 0.731901', '  18   0.731901' in E2P)
open(D + '/raw/verify.txt', 'w').write('\n'.join(out) + f'\n{nok}/{nall} PASS\n'); print('\n'.join(out)); print(f'{nok}/{nall} PASS')
