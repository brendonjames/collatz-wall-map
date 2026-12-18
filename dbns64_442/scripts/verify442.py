#!/usr/bin/env python3
"""Build gate for dbns64_442. usage: verify442.py   (writes raw/verify.txt)"""
import sys, subprocess, os, re
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; B = f'{PF}/dbns64_442'; R = f'{B}/raw'; S = f'{B}/scripts'
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []; lines = []
def ck(ok, m): res.append(bool(ok)); s = f'[{"PASS" if ok else "FAIL"}] {m}'; lines.append(s); print(s)
def run(a): return subprocess.run(a, capture_output=True, text=True, env=env).stdout
os.makedirs('/tmp/v442', exist_ok=True)
subprocess.run(['gcc', '-O2', '-o', '/tmp/v442/wmin', f'{S}/wmin442.c'], check=True)
p0 = open(f'{R}/P0_floor.txt').read()
ck('mismatches 0' in p0 and 'agree with exact 3^q vs 2^p for q < 20000: True' in p0, 'P0: gap formula == brute sorting; convergent sides exact')
ck('infimum of phi(g)/log2 m over 2^7 <= m < 2^999: 0.7842' in p0 and 'infimum over 2^64 <= m < 2^999: 0.9497' in p0, 'P0: certified floor 0.7842 log2 m (was 0.2974); 0.9497 past 2^64')
ck('0 below the new floor' in p0 and re.search(r'overclaim control .*: (\d+) steps violate', p0) and int(re.search(r'overclaim control .*: (\d+) steps violate', p0).group(1)) > 0, 'P0: 3119 greedy steps all above the floor; the 4N overclaim is caught')
# live exact minima: n <= 54 (fast) must reproduce the archived run line by line
live = run(['/tmp/v442/wmin', '2', '54', '1', '9', '10', '5', '200000000000'])
arch = [l for l in open(f'{R}/E1_wmin_2_64.txt').read().split('\n') if re.match(r'(setup|n ([2-9]|[1-4]\d|5[0-4]) )', l)]
def verdicts(ls): return [tuple(l.split()[:4]) for l in ls if re.match(r'n \d+ k \d+ (WITNESS|REFUTED)', l)]
ck(verdicts(live.split('\n')) == verdicts(arch), 'E1 live: exact search n = 2..54 reproduces every archived verdict (n, k, witness/refuted)')
A = open(f'{R}/E1_wmin_2_64.txt').read() + open(f'{R}/E1_wmin_62.txt').read()
ck(all(f'n {n} k 8 WITNESS' in A for n in (53, 55, 56, 57, 58, 59, 60, 62)) and all(f'n {n} k 7 REFUTED' in A for n in (53, 55, 56, 57, 58, 59, 60, 62)), 'E1: w_min = 9 exactly for n = 53, 55..60, 62')
ck('n 61 k 8 REFUTED' in A and 'n 61 k 9 WITNESS' in A, 'E1: w_min(2^61) = 10 exactly (8 units refuted, 9-unit witness)')
ck(all(l.endswith('sumcheck 1') for l in A.split('\n') if 'WITNESS' in l), 'E1: every witness sum-checked exactly')
B63 = open(f'{R}/E1_wmin_63.txt').read(); B64 = open(f'{R}/E1_wmin_64.txt').read()
ck('n 63 k 7 REFUTED' in B63 and 'n 64 k 7 REFUTED' in B64, 'E1: n = 63, 64 need at least 9 terms (7 units refuted)')
e2 = open(f'{R}/E2_look.txt').read(); e5 = open(f'{R}/E2_look_1e5.txt').read()
ck('n = 20000 la2: w = 1400' in e2 and 'n = 20000 greedy: w = 1527' in e2 and 'n = 100000 la2: w = 5958, n/w = 16.784' in e5 and 'n = 100000 greedy: w = 6250' in e5, 'E2: lookahead 1400 vs 1527 at n = 2*10^4; 16.784 vs 16.000 bits/term at 10^5')
lk = run(['python3', '-I', '-B', f'{S}/look442.py', '1000,5000', 'greedy,la2', '24', '/tmp/v442/look.txt'])
ck('n = 1000 la2: w = 97' in lk and 'n = 5000 la2: w = 405' in lk, 'E2 live: la2 at n = 1000, 5000 reproduced')
ct = run(['python3', '-I', '-B', f'{S}/ctrl442.py', '/tmp/v442/wmin', '/tmp/v442/CTRL.txt'])
ck('CTRL SUMMARY: ALL PASS' in ct and ct.count('PASS ') == 6, 'lethal controls (6/6)')
h = run(['python3', '-I', '-B', f'{PF}/harness294/blindspot_harness.py', '--selftest']); ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = run(['python3', '-I', '-B', f'{PF}/reposync411/scripts/namescan411.py', f'{B}/build442.md']); ck('NAME SCAN CLEAN' in n, 'namescan411 on build442.md')
lines.append(f'\n{sum(res)}/{len(res)} checks passed'); print(lines[-1])
open(f'{R}/verify.txt', 'w').write('\n'.join(lines) + '\n'); sys.exit(0 if all(res) else 1)
