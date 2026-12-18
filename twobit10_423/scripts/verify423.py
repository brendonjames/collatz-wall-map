import sys, re, subprocess, os, json
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; R = f'{PF}/twobit10_423/raw'; env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []
def ck(ok, m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
c = open(f'{R}/P0_census.txt').read()
ck('S3 = 10: 37 pairs; digits all in {0,1}: []' in c, 'census j <= 800: 37 weight-10 pairs, none with digits in {0,1}')
ck('S3 =  4: 24 pairs; digits all in {0,1}: [(3, 5), (8, 9), (5, 10), (8, 11)]' in c, 'census control: the four true weight-4 values reappear')
ck("{0: [], 1: [0, 2, 4, 6, 8, 10], 2: [1, 5, 9], 3: [3, 7]" in c, 'parity pins for weight 10 (i = 0 impossible)')
d = open(f'{PF}/twobit10_423/scripts/tb423.py').read(); o = open(f'{PF}/twobit8_389/scripts/tb389.py').read()
diff = [(a, b) for a, b in zip(o.splitlines(), d.splitlines()) if a != b]
ck(len(diff) == 1 and 'assert w in' in diff[0][0] and len(o.splitlines()) == len(d.splitlines()), 'tb423 differs from tb389 in exactly one line (the weight assertion)')
m = open(f'{R}/E1_w10_main.txt').read()
ck('END w=10 I0=None part=main: 132 survivors after level 9' in m, 'main classes: 132 relaxed survivors at level 9 (L = 124416)')
st = json.load(open(f'{R}/E1_w10_main.txt.json'))['states']
ck(len(st) == 132 and all(len(set(s[3])) < len(s[3]) for s in st), 'every one of the 132 survivors carries a repeated residue (a digit-2 ghost)')
# exact recheck of the census at small j with plain integers
def s3(x):
    s = 0
    while x: x, r = divmod(x, 3); s += r
    return s
g = [(i, j) for j in range(1, 30) for i in range(j) if s3(2 ** i + 2 ** j) == 10]
ck(len(g) == 37 and g[-1] == (22, 28), 'plain-integer recount: 37 weight-10 pairs with j < 30, last (22, 28)')
h = subprocess.run(['python3', '-I', f'{PF}/harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True, env=env).stdout
ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = subprocess.run(['python3', '-I', f'{PF}/reposync411/scripts/namescan411.py', f'{PF}/twobit10_423/build423.md'], capture_output=True, text=True, env=env).stdout
ck('NAME SCAN CLEAN' in n, 'namescan411 on build423.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
