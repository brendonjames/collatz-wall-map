import sys, subprocess, os, re
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; B = f'{PF}/tankdisp435'; R = f'{B}/raw'; S = f'{B}/scripts'
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []
def ck(ok, m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
def run(a): return subprocess.run(a, capture_output=True, text=True, env=env).stdout
subprocess.run(['gcc', '-O2', '-fopenmp', '-o', '/tmp/v435', f'{S}/tankres435.c'], check=True)
live = run(['/tmp/v435', '9', '10', '22', '3', '/tmp/v435_r9'])
stored = open(f'{R}/P0_relay9_ring.txt').read()
ck(all(l in stored for l in live.strip().split('\n')), 'P0 live: relay ringdown histograms B = 10..22 identical to stored')
an = run(['python3', '-I', f'{S}/p0ana435.py'])
ck('173 cells (V >= 5), mean Z +0.457, E[Z^2] 4.805' in an and '357 cells (V >= 5), mean Z -0.022, E[Z^2] 1.212' in an, 'P0.1: 383 reproduced (4.805 / 1.212)')
ck('E[Z^2] 1.484; those boxes carry 74.7% of sum Z^2' in an, 'P0.2: B = 23-25 carry 74.7%; rest 1.484')
ck('pattern (x+1, -x, -x, x-1) exact on every B = 10..30: True' in an and 'B 25: x_B =   24660' in an, 'P0.3: mod-4 law exact on 21 boxes; x_25 = 24660')
ck('deep cells r >= 8: 42 cells, E[Z^2] 1.602' in an, 'P0.4: deep relay cells 1.60 vs chain 5/3')
e1 = open(f'{R}/E1_memory.txt').read()
ck('lags outside the band (s <= 60): 1 -> [(20, -0.017)]' in e1 and 'chi-square vs geometric (7 bins, last = 7+): 2.94' in e1, 'E1: xi*** memoryless (1/60 lags), geometric runs chi2 2.94')
ck('B5 one orbit per cell: 20 orbits, 3980 kicks' in e1 and 'mean 137 of' in e1, 'E1: B5 triples share ~137 kicks; per-cell set 3980 kicks')
e2 = run(['python3', '-I', f'{S}/e2_435.py'])
ck('stationary density at the middle rho(|D| < 0.33) = 0.2747' in e2 and 'Brier score model 0.2211 vs constant 0.2500' in e2, 'E2 live: B32 plateau rho(0) = 0.2747; B5 Brier 0.2211 vs 0.2500')
ct = run(['python3', '-I', f'{S}/ctrl435.py']); ck('CONTROLS ALL PASS' in ct, 'lethal controls C1-C4')
h = run(['python3', '-I', f'{PF}/harness294/blindspot_harness.py', '--selftest']); ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = run(['python3', '-I', f'{PF}/reposync411/scripts/namescan411.py', f'{B}/build435.md']); ck('NAME SCAN CLEAN' in n, 'namescan411 on build435.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
