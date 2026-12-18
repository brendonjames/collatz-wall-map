import sys, re, subprocess, os
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; R = f'{PF}/floors50_421/raw'; env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []
def ck(ok, m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
p0 = open(f'{R}/P0.txt').read()
ck(p0.count('exact order: True') == 6 and 'bound > true weight: 0' in p0, 'P0: six exact orders; planted control 0 overshoots')
ck('lift factor of L = 108 over it: 551853' in p0, 'P0: L = 108 lift factor 551,853')
e1 = open(f'{R}/E1_pipeline_T50.txt').read()
ck('38:1 40:4 42:30 44:141 46:489 48:1933 50:6725' in e1, 'L = 72 sweep reproduces the 371 histogram (low bins)')
ck('cells with Bw <= 48: 2598' in e1, 'all 2,598 L = 72 cells with bound <= 48 entered the chain')
ck(e1.count('survivors below 50: 0') == 1 and 'residues 44863' in e1, 'L = 108 stage: 44,863 cells in, 0 below 50')
ck(re.search(r'L 108 .*\n per-residue min joint bound: 56:', e1) is not None, 'minimum joint bound after L = 108 is 56')
rg = open(f'{R}/E1_regression_405path.txt').read()
ck('46:830 48:3328 50:10627 52:24810' in rg and rg.count('survivors below 52: 0') == 2, '405 path: regression histogram and both L = 108 cross-checks clean')
e2 = open(f'{R}/E2_coweight108.txt').read()
ck('CELLS 176  cells with floor < 44: 0' in e2 and e2.count('floor >= 44') == 176, 'co-weight: 176/176 cells reach >= 44')
h = subprocess.run(['python3', '-I', f'{PF}/harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True, env=env).stdout
ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = subprocess.run(['python3', '-I', f'{PF}/reposync411/scripts/namescan411.py', f'{PF}/floors50_421/build421.md'], capture_output=True, text=True, env=env).stdout
ck('NAME SCAN CLEAN' in n, 'namescan411 on build421.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
