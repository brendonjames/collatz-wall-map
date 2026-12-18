import sys, re, subprocess, os, json
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; R = f'{PF}/swapwalk428/raw'; S = f'{PF}/swapwalk428/scripts'; env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []
def ck(ok, m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
if not os.path.exists('/tmp/s428'): subprocess.run(['gcc', '-O3', '-march=native', f'{S}/slice428.c', '-o', '/tmp/s428'])
ck('294915 swaps checked' in open(f'{R}/P0_swap.txt').read() and ', 0 failures' in open(f'{R}/P0_swap.txt').read(), 'P0: swap lemma 294,915 / 0 failures')
raw = open(f'{R}/E1_slices_raw.txt').read()
ck('D 7153 residues_hit 7152 words_on_zero 0' in raw and 'occupancy 913567 ' in raw, 'E1: slices reproduce 379 (7152/7153; 913,567 empties)')
live = subprocess.run(['/tmp/s428', '19', '12', '3'], capture_output=True, text=True).stdout
ck(all(l in raw for l in live.strip().split('\n')), 'E1 live: (19, 12) slice recomputed identically (all three output lines)')
J = json.load(open(f'{R}/E1_collisions.json'))
ck([J[k]['dmin'] for k in ('8,5,3', '19,12,3', '27,17,3', '30,13,5')] == [3, 5, 7, 9], 'E1: collision gaps 3, 5, 7, 9')
for key, lo in (('27,17,3', 0.90), ('30,13,5', 0.97)):
    v = J[key]; share = (v['emp_rand'] - v['emp_pred']) / (v['emp_rand'] - v['emp_obs'])
    ck(share > lo, f'E1: variance explains {share:.3f} of the empty deficit at {key}')
Y = json.load(open(f'{R}/E2_yardstick.json'))
ck(abs(Y['3P']['coin'] - 3.572) < 0.001 and abs(sum(v['coin'] for k, v in Y.items() if k != '3P') - 16.43) < 0.01, 'E2: coin column reproduces 379 (3.572, 16.43)')
cal = sum(v['cal'] for k, v in Y.items() if k != '3P')
ck(abs(cal - 10.15) < 0.01 and Y['3P']['cal'] < 1.0, f'E2: calibrated controls {cal:.2f}; 3x+1 positive {Y["3P"]["cal"]:.3f}')
h = subprocess.run(['python3', '-I', f'{PF}/harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True, env=env).stdout
ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = subprocess.run(['python3', '-I', f'{PF}/reposync411/scripts/namescan411.py', f'{PF}/swapwalk428/build428.md'], capture_output=True, text=True, env=env).stdout
ck('NAME SCAN CLEAN' in n, 'namescan411 on build428.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
