#!/usr/bin/env python3
"""Build gate for softtree441. usage: verify441.py   (writes raw/verify.txt)"""
import sys, subprocess, os
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; B = f'{PF}/softtree441'; R = f'{B}/raw'; S = f'{B}/scripts'
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []; lines = []
def ck(ok, m): res.append(bool(ok)); s = f'[{"PASS" if ok else "FAIL"}] {m}'; lines.append(s); print(s)
def run(a): return subprocess.run(a, capture_output=True, text=True, env=env).stdout
os.makedirs('/tmp/v441', exist_ok=True)
subprocess.run(['gcc', '-O2', '-o', '/tmp/v441/tie', f'{S}/tie441.c'], check=True)
run(['python3', '-I', '-B', f'{S}/p0_441.py', '1500', '/tmp/v441/P0.txt'])
p0 = open('/tmp/v441/P0.txt').read()
ck(p0 == open(f'{R}/P0_smooth.txt').read(), 'P0 live rerun (b <= 1500) reproduces raw/P0_smooth.txt')
ck("{'free q>1': 1100, 'not free': 400}" in p0 and 'free 259/300' in p0 and 'free among distinct pairs: 45/63' in p0, 'P0: 1100/1500 free, 259/300 opening, 45/63 classes')
ck("[((3, 5), [1]), ((306, 485), [62, 63, 64, 65])]" in p0 and 'q >= 1.049297421' in p0, 'P0: only mediant hits (3,5) and (306,485); record q_free 1.049297')
ck('(971, 1539, ' in p0 and "(7621, 12079, " in p0 and 'needs 4^k - 1 > 1069.1' in p0, 'P0: eps < 0.0015 window = mediant pairs only; 341 door closed from (1636, 2593)')
e1 = open(f'{R}/E1_tree.txt').read()
ck('337204 of 500000' in e1 and ': True  [PROVED' in e1, 'E1: soft subtree 337204/500000 below 10^6, closed toward the root')
ck('soft share (exact tail + bulk) 0.6694' in e1 and 'free with the radical tax 60' in e1 and 'killed by the tax 3441' in e1, 'E1: entry price 0.669; radical tax leaves 60 free of 3501 drift-soft (N = 5000)')
e2 = run(['python3', '-I', '-B', f'{S}/e2_441.py', f'{R}/E2_sweep_1e7.txt', f'{R}/E2_sweep_1e9.txt', '/tmp/v441/E2.txt'])
ck(open('/tmp/v441/E2.txt').read() == open(f'{R}/E2_tie.txt').read(), 'E2 live rerun reproduces raw/E2_tie.txt')
ck('c = [7, -21, 35, -35, 21, -7, 1]; matches the word count for every T <= 60: True' in e2 and 'else e stays: True' in e2, 'E2: step law + collector closed form (PROVED)')
ck('max escape 153' in e2 and 'max escape 132' in e2 and 'mean escape measured 20.7428' in e2, 'E2: sweeps max 132 (10^7), 153 (10^9); mean 20.7428 vs 726/35')
sw = run(['/tmp/v441/tie', '4', '10000000', '600'])
ck(sw == open(f'{R}/E2_sweep_1e7.txt').read(), 'E2: live C sweep [4, 10^7] reproduces raw/E2_sweep_1e7.txt')
ct = run(['python3', '-I', '-B', f'{S}/ctrl441.py', '/tmp/v441/tie', '/tmp/v441/CTRL.txt'])
ck('CTRL SUMMARY: ALL PASS' in ct and ct.count('PASS ') == 10, 'lethal controls C1-C4 (10/10)')
h = run(['python3', '-I', '-B', f'{PF}/harness294/blindspot_harness.py', '--selftest']); ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = run(['python3', '-I', '-B', f'{PF}/reposync411/scripts/namescan411.py', f'{B}/build441.md']); ck('NAME SCAN CLEAN' in n, 'namescan411 on build441.md')
lines.append(f'\n{sum(res)}/{len(res)} checks passed'); print(lines[-1])
open(f'{R}/verify.txt', 'w').write('\n'.join(lines) + '\n'); sys.exit(0 if all(res) else 1)
