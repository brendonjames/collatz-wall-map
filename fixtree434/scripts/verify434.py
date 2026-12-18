import sys, subprocess, os, re
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; B = f'{PF}/fixtree434'; R = f'{B}/raw'; S = f'{B}/scripts'
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []
def ck(ok, m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
def run(a): return subprocess.run(a, capture_output=True, text=True, env=env).stdout
os.makedirs('/tmp/v434', exist_ok=True)
subprocess.run(['gcc', '-O2', '-o', '/tmp/v434/ft', f'{S}/fixtree434.c'], check=True)
subprocess.run(['gcc', '-O2', '-o', '/tmp/v434/rat', f'{S}/rat434.c'], check=True)
c3 = run(['/tmp/v434/ft', '3', '32']); c7 = run(['/tmp/v434/ft', '7', '32'])
ck(re.search(r'^20 254 ', c3, re.M) and re.search(r'^20 350 ', c7, re.M) and re.search(r'^32 798 ', c3, re.M), 'P0 live: Fix(pi_20) = 254 / 350 (382) and Fix(pi_32) = 798 for 3x+1')
p0 = run(['python3', '-I', f'{S}/p0_434.py', '3', '128'])
ck('violations (U odd: exactly one child splits; U even: both or none; m = 1 mod 4: always exactly one): 0' in p0 and ' 128    10682 ' in p0, 'P0.2 live: pairing law 0 violations to depth 128; Fix(128) = 10682')
od = run(['python3', '-I', f'{S}/oddtree434.py', '400', '300000', '3', '7', '11', '15', '19', '35', '31', '63'])
ck(re.search(r'^ 19 .*\s82\s+1185 .*1186$', od, re.M) and re.search(r'^ 35 .*\s51\s+733 .*734$', od, re.M) and re.search(r'^ 11 .*\s4\s+5 .*6$', od, re.M), 'P0.3 live: odd trees die (19 at 82 -> Fix 1186; 35 at 51 -> 734; 11 at 4 -> 6)')
ck(all(re.search(rf'^ *{m} .*>400', od, re.M) for m in (3, 7, 15, 31, 63)), 'P0.3 live: odd tree alive at depth 400 for m = 3, 7, 15, 31, 63')
r3 = run(['/tmp/v434/rat', '3', '18'])
ck('-1/1   (a=0, p=1)' in r3 and '1/3   (a=1, p=2)' in r3 and 'distinct rational fixed points: 35' in r3, 'P0.4 live: rational search (len <= 18) finds -2^k and 2^k/3 families')
st = open(f'{R}/P0_rational_m3.txt').read(); ck('words with a + p <= 24 tested: 771751938  distinct rational fixed points: 47' in st, 'P0.4: stored full search len <= 24 for 3x+1: 47 points')
ln = open(f'{R}/P0_lines_m3.txt').read(); ck(' 384  152966    767' in ln, 'P0.5: Fix(384) = 152966 with 767 lines')
tr = run(['python3', '-I', f'{S}/traces434.py', '16', '12', '3', '7'])
ck(tr.count('rule vs telescoped Per_k: 0 mismatches') == 2 and 'primitive orbits of exact period k at N = 16: [182, ' in tr, 'E1 live: trace rule 0 mismatches (N = 16), primitive orbits only at powers of 2')
e1 = open(f'{R}/E1_traces_N20.txt').read(); ck('[254, 1960, 254, 9992, 254, 1960, 254, 26608' in e1 and '[350, 2012, 350, 10016' in e1, 'E1: stored Per_k at N = 20 (3x+1, 7x+1)')
dr = run(['python3', '-I', f'{S}/drop434.py']); bad = 0; nrow = 0
for line in dr.split('\n'):
    f = line.split()
    if len(f) >= 9 and f[0] in ('3x+1', '5x+1', 'C1'):
        N, s = int(f[1]), int(f[2]); lk = float(f[6]); mis = int(f[7]); nrow += 1
        if abs(lk - mis * (1 - 2 ** (s - N))) > 2e-3: bad += 1
ck(nrow == 60 and bad == 0, f'E2 live: leak*2^N = |E_s|(1 - 2^(s-N)) on all {nrow} rows (E_s one point per class here): {bad} mismatches')
ct = run(['python3', '-I', f'{S}/ctrl434.py']); ck('CONTROLS ALL PASS' in ct, 'lethal controls C1-C4')
h = run(['python3', '-I', f'{PF}/harness294/blindspot_harness.py', '--selftest']); ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = run(['python3', '-I', f'{PF}/reposync411/scripts/namescan411.py', f'{B}/build434.md']); ck('NAME SCAN CLEAN' in n, 'namescan411 on build434.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
