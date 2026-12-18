import sys, re, subprocess, os
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; R = f'{PF}/multibit425/raw'; env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []
if not os.path.exists('/tmp/ib425'): subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', f'{PF}/multibit425/scripts/ibound425.c', '-o', '/tmp/ib425'])
def ck(ok, m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
V20 = '[31, 91, 93, 109, 117, 271, 279, 327, 333, 837, 1053, 2197, 2217, 9477, 19713, 20493, 65611, 65613, 65619, 65637]'
p0 = open(f'{R}/P0.txt').read()
ck(f'WEIGHT 3 values: {V20}' in p0, 'P0: census to 2^260 gives exactly the 20 weight-3 values')
ck('every weight-3 hit has g = 0: True' in p0 and p0.count('checked on all 16 parity patterns: True') == 2, 'P0: g = 0 and both mod-3 pins verified')
ck(p0.count('actual o') == 14 and 'False' not in p0.split('mod 8')[1].split('Ghost')[0], 'P0: mod-8 table matches all 14 a >= 1 hits')
# exact re-check of the 20 values from scratch
def tern(n):
    d = []
    while n: d.append(n % 3); n //= 3
    return d
ok = True
for v in eval(V20):
    b = bin(v)[2:]; d = tern(v)
    ok &= b.count('1') == 5 and all(x < 2 for x in d) and sum(d) == 3
ck(ok, 'all 20 values re-checked: binary weight 5, ternary digits 0/1 with weight 3')
A = open(f'{R}/E1_stageA_h18.txt').read()
ck('killed first by 65537: 469778824' in A and 'stage-1 survivors 67108472; joint survivors (clock 480) 1986' in A and 'refine at 97 + 414721: 12' in A, 'stage A: 536,887,296 -> 67,108,472 -> 1,986 -> 12')
Rf = open(f'{R}/E1_stageA_refine.txt').read()
ck(Rf.count('DEAD after primes [23041]') == 4 and 'ALL DEAD: True' in Rf, 'stage A refinement: 4 triples dead at 23041')
B = open(f'{R}/E1_stageB.txt').read()
ck(B.count('== h =') == 17 and len(re.findall(r'after refine at 97 \+ 414721: 0\b', B)) == 17 and 'SURVIVOR' not in B, 'stage B: 17 runs, 0 survivors')
C = open(f'{R}/E1_stageC.txt').read()
ck(C.count('== (h, i)') == 136 and len(re.findall(r'after refine at 97 \+ 414721: 0\b', C)) == 136 and 'SURVIVOR' not in C, 'stage C: 136 runs, 0 survivors')
D = open(f'{R}/E1_stageD_slices.txt').read()
ck('TOTAL: 680 slices, open leaves 0' in D and f'VALUES: {V20}' in D, 'stage D: 680 slices, 0 open, values = census')
Pa = open(f'{R}/CTRL_plants_stageA.txt').read(); Pb = open(f'{R}/CTRL_plants_BC.txt').read()
ck(Pa.count('planted exponents present in final states: True') == 4 and Pa.count('ALIVE') == 4, 'controls: 4/4 four-free plants survive 40+ primes')
ck(Pb.count('SURVIVOR') == 8 and 'BUG' not in Pb, 'controls: 8/8 three/two-free plants survive')
G = open(f'{R}/CTRL_regression391.txt').read()
ck('killed first by 65537: 522457113' in G and 'stage-1 survivors 10022225; joint survivors (clock 13920) 21' in G, 'regression: 391 stage 1 reproduced exactly')
# live lethal control: rerun the illegal-parity plant now
r = subprocess.run(['python3', '-I', f'{PF}/multibit425/scripts/drive425.py', '4', '18', '1', '0', '1', 'plant', '5', '41', '97', '18', '25', '70', '73'], capture_output=True, text=True, env=env).stdout if os.path.exists('/tmp/ib425') else ''
r2 = subprocess.run(['python3', '-I', f'{PF}/multibit425/scripts/drive425.py', '4', '18', '1', '0', '1', 'plant', '5', '41', '97', '18', '25', '70', '72'], capture_output=True, text=True, env=env).stdout if os.path.exists('/tmp/ib425') else ''
ck('joint survivors (clock 480) 0' in r and 'refine at 97 + 414721: 1' in r2, 'live lethal pair: illegal plant dies, legal plant lives')
E2 = open(f'{R}/E2_pairpair_scout.txt').read()
ck(E2.count('same survivor set: True') == 2 and 'found by G: True, by PP: True' in E2, 'E2: both routes agree; plant found by both')
h = subprocess.run(['python3', '-I', f'{PF}/harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True, env=env).stdout
ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = subprocess.run(['python3', '-I', f'{PF}/reposync411/scripts/namescan411.py', f'{PF}/multibit425/build425.md'], capture_output=True, text=True, env=env).stdout
ck('NAME SCAN CLEAN' in n, 'namescan411 on build425.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
