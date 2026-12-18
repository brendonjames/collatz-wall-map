#!/usr/bin/env python3
"""Build gate for beta5merge443. usage: verify443.py   (writes raw/verify.txt)"""
import sys, subprocess, os, tempfile, shutil, re
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; B = f'{PF}/beta5merge443'; R = f'{B}/raw'; S = f'{B}/scripts'
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []; lines = []
def ck(ok, m): res.append(bool(ok)); s = f'[{"PASS" if ok else "FAIL"}] {m}'; lines.append(s); print(s)
def run(a): return subprocess.run(a, capture_output=True, text=True, env=env).stdout
os.makedirs('/tmp/v443', exist_ok=True)
subprocess.run(['gcc', '-O2', '-o', '/tmp/v443/merge', f'{S}/merge443.c'], check=True)
p0 = open(f'{R}/P0_coset.txt').read()
ck(p0.count('inside the lift set: True') == 87 and 'inside the lift set: False' not in p0, 'P0: 87 coset cells, every residue inside the lift set')
ck(p0.count('j <= 4: True') == 12 and 'coverage 0.980' in p0, 'P0: <2> mod p^j = all lifts (p = 3, 5, 7, 17 at three depths); 343-coverage 0.980 at t = 20')
# live: streaming engine to t = 24 for p = 5 and 7 reproduces the archived lines
d = tempfile.mkdtemp(prefix='v443_')
ok = True
for p in (5, 7):
    live = run(['/tmp/v443/merge', str(p), '24', d])
    arch = open(f'{R}/E1_U{p}.txt').read().split('\n')[:24]
    ok &= live.split('\n')[:24] == arch
shutil.rmtree(d)
ck(ok, 'E1 live: streaming census for p = 5, 7 to t = 24 reproduces raw/E1_U5.txt, raw/E1_U7.txt line by line')
u5 = open(f'{R}/E1_U5_t32.txt').read(); u7 = open(f'{R}/E1_U7.txt').read()
ck('t 32 U 3370675156 collisions 10688936' in u5 and 't 31 U 1690682046' in u5, 'E1: U_5(32) = 3,370,675,156 and U_5(31) = 1,690,682,046')
ck('t 31 U 1684323867' in u7, 'E1: U_7(31) = 1,684,323,867')
an = run(['python3', '-I', '-B', f'{S}/ana443.py', '/tmp/v443/ana.txt'])
ck(an == open(f'{R}/E1_analysis.txt').read() and an.count('agrees with 402 on every t <= 26: True') == 2, 'E1 analysis live rerun; both p agree with 402 to t = 26')
ck('| 1.993678 |' in an and 'beta(t) -> 2' in an, 'E1: beta_5(32) = 1.99368; mu decays geometrically -> beta -> 2')
e2 = run(['python3', '-I', '-B', f'{S}/e2_443.py', '20', '3,5,7', '/tmp/v443/e2.txt'])
ck(e2 == open(f'{R}/E2_birthday.txt').read(), 'E2 live rerun reproduces raw/E2_birthday.txt')
ck('k=12: 57741' in e2 and '| 0.545 |' in e2 and '| 0.835 |' in e2 and 'actual/predicted 0.8658' in e2 and 'actual/predicted 0.8096' in e2, 'E2: static ratios 0.545 / 0.835 reproduced; mod p^2 birthday prices 0.866 / 0.810')
ct = run(['python3', '-I', '-B', f'{S}/ctrl443.py', '/tmp/v443/merge', '/tmp/v443/CTRL.txt'])
ck('CTRL SUMMARY: ALL PASS' in ct and ct.count('PASS ') == 5, 'lethal controls C1-C4 (5/5)')
h = run(['python3', '-I', '-B', f'{PF}/harness294/blindspot_harness.py', '--selftest']); ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = run(['python3', '-I', '-B', f'{PF}/reposync411/scripts/namescan411.py', f'{B}/build443.md']); ck('NAME SCAN CLEAN' in n, 'namescan411 on build443.md')
lines.append(f'\n{sum(res)}/{len(res)} checks passed'); print(lines[-1])
open(f'{R}/verify.txt', 'w').write('\n'.join(lines) + '\n'); sys.exit(0 if all(res) else 1)
