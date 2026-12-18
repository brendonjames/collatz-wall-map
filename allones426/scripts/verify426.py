import sys, re, subprocess, os, json, math
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; R = f'{PF}/allones426/raw'; S = f'{PF}/allones426/scripts'; env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []
def ck(ok, m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
for src, exe in (('conv426.c', '/tmp/conv426'), ('ladder426.c', '/tmp/ladder426')):
    if not os.path.exists(exe): subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', f'{S}/{src}', '-o', exe, '-lm'])
STAR = 3.18809263
p0 = open(f'{R}/P0.txt').read(); P = json.load(open(f'{R}/P0.json'))
ck('2046 bases, 0 mismatches' in p0, 'P0: depth = opening run of 1-trits on all 2,046 bases')
sh = [round(float(re.search(rf'm = {m}: .*share ([\d.]+)', p0).group(1)), 3) for m in range(10, 15)]
ck(sh == [0.737, 0.742, 0.785, 0.798, 0.823], f'P0: shares reproduce 403 {sh}')
ck(all(2.6 < P[str(m)]['V'] / P[str(m - 1)]['V'] < 2.9 for m in range(12, 19)), 'P0: growth ratio of V_m(-1/2) in (2.6, 2.9) for m = 12..18')
sp = math.prod(abs(2 * math.cos(math.pi / 3 ** t)) for t in range(1, 19))
ck(abs(sp - P['18']['spine']) < 1e-6 * sp, 'P0: spine = prod |2cos(pi/3^t)| at m = 18')
D = open(f'{R}/E1_defect.txt').read()
ck(float(re.search(r'max relative error ([\d.e-]+)', D).group(1)) < 1e-6, 'E1: two-branch identity holds on 126 random checks')
ck('ridge above ceiling in every row: True' in D, 'C3: exact ridge never certified')
ck('(target 11940.9354718952)' in D and '11940.9354718952 (target' in D and '10421.9440156775 (target' in D, 'C1: engine regression bit for bit')
ck('True (the defect needs' in D and 'ratio 1.000000001' in D, 'C2 flat mu = 0 and C4 tamper')
caps = {}; cur = None
for line in open(f'{R}/E1_caps_best.txt'):
    if line.startswith('# d'): t = line.split(); cur = (int(t[2]), int(t[4])); caps[cur] = {}; continue
    t = line.split()
    if len(t) >= 2 and cur: caps[cur][int(t[0])] = float(t[1])
below = [d for (d, n), v in caps.items() if max(b for mu, b in v.items() if mu != 2) < STAR ** n]
ck(sorted(below) == list(range(2, 16)), f'E1: caps below 3.18809^n for d = 2..15 ({len(below)} rows)')
# live re-run of one cap with the engine and one ladder regression
r = subprocess.run(['/tmp/conv426', '10', '256', str(3 ** 9 - 2)], capture_output=True, text=True, env=dict(env, OMP_NUM_THREADS='4')).stdout.split()
ck(abs(float(r[1]) - 105287.8112022730) < 1e-6, 'E1 live: d = 9 cap re-run = 105287.8112022730')
L = open(f'{R}/E1_ladder.txt').read()
ck('u 2 (mu = 2 + 2*3^8 at n = 9): bound 33075.02' in L and 'max 40464507.4379937500' in L, 'ladder: regression at d = 8 and n = 15 table max matches direct engine')
C = open(f'{R}/E2_chain.txt').read()
ck('THEOREM (ell(beta) <= 15)' in C and 'per trit 0.892567' in C and 'max W_(j+9)/(cap*W_j) = 0.2769' in C, 'E2: ell <= 15 theorem at 0.892567; soundness 0.277')
ck('2^16 classes of beta mod 3^16 = 0.2284% of all units' in C and 'm = 1000: new global bound / 339 bound = 1.090e-02' in C, 'E2: 0.23% uncovered; global constant x0.0109')
T = open(f'{R}/E2_threegroups.txt').read()
dec = [float(x) for x in re.findall(r'd=(?:9|10|11|12)->\d+: ([\d.]+)', T)]
ck(len(dec) == 4 and all(abs(x - 2 / STAR) < 0.0005 for x in dec), f'E2: deep-cohort decay = 2/3.18809 within 5e-4 ({dec})')
h = subprocess.run(['python3', '-I', f'{PF}/harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True, env=env).stdout
ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = subprocess.run(['python3', '-I', f'{PF}/reposync411/scripts/namescan411.py', f'{PF}/allones426/build426.md'], capture_output=True, text=True, env=env).stdout
ck('NAME SCAN CLEAN' in n, 'namescan411 on build426.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
