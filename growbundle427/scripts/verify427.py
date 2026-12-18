import sys, re, subprocess, os, json
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; R = f'{PF}/growbundle427/raw'; env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []
def ck(ok, m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
P = open(f'{R}/P0_split.txt').read(); PJ = json.load(open(f'{R}/P0_split.json'))
ck(float(re.search(r'max relative error ([\d.e-]+)', P).group(1)) < 1e-10 and 'exactly in every case' in P, 'P0: split identity and sum W formula')
ck(all(v['bound'] > 1 for v in PJ.values()), 'P0: the split bound 2^(k-h) kappa_k exceeds 1 for every k (route documented as a no-go)')
ks = sorted(PJ, key=int); ck(all(PJ[ks[i + 1]]['kappa'] < PJ[ks[i]]['kappa'] for i in range(len(ks) - 1)), 'P0: kappa_k strictly decreasing k = 3..12')
L = json.load(open(f'{R}/E1_top_lambda.json'))
ref406 = {'1,1': 0.5, '2,2': 0.25383437, '3,3': 0.12938755, '4,4': 0.06602677}
ck(all(abs(L[k]['lam'] - v) < 2e-8 for k, v in ref406.items()), 'E1: lambda(j, j), j <= 4, reproduce 406')
ck(all(f'{j},{j}' in L and L[f'{j},{j}']['lam'] > 0 for j in range(1, 8)), 'E1: lambda(j, j) > 0 certified for j = 1..7')
rat = [L[f'{j+1},{j+1}']['lam'] / L[f'{j},{j}']['lam'] for j in range(4, 7)]
ck(all(abs(r - 0.5105) < 0.001 for r in rat), f'E1: lambda ratio -> 0.5105 ({[round(r, 4) for r in rat]})')
G = [json.loads(l) for l in open(f'{R}/E1_grow.jsonl')]
g8 = [r for r in G if r['k'] == 8][0]['rows']
ck(abs(g8['low2']['CS'] - 1.230569) < 1e-6 and abs(g8['top3']['CS'] - 0.855424) < 1e-6, 'E1: chunked engine reproduces 406 at k = 8')
ck(all(0.2 < r['rows']['low0']['norm'] < 0.26 for r in G if r['k'] >= 4), 'E1: j = 0 column flat (sqrt(288))')
# live recompute of one record
out = subprocess.run(['python3', '-I', f'{PF}/growbundle427/scripts/cs427.py', '7', '90760', '/tmp/v427.jsonl'], capture_output=True, text=True, env=env).stdout
live = json.loads(out.strip().splitlines()[-1]); ref = [r for r in G if r['k'] == 7][0]
ck(all(abs(live['rows'][k]['CS'] - ref['rows'][k]['CS']) < 1e-12 for k in ref['rows']), 'E1 live: k = 7 record recomputed identically')
F = open(f'{R}/E2_fit.txt').read()
lams = [float(x) for x in re.findall(r'j = \S+\s*: k = \d+\.\.\d+: Lambda = ([\d.]+)', F)]
ck(len(lams) == 6 and all(x < 16.757 for x in lams), f'E2: all six path-wise Lambda below 16.757 ({lams})')
ck('floor base 12.063' in F and 'floor base 8.574' in F, 'E2: growing-j floor curve')
h = subprocess.run(['python3', '-I', f'{PF}/harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True, env=env).stdout
ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = subprocess.run(['python3', '-I', f'{PF}/reposync411/scripts/namescan411.py', f'{PF}/growbundle427/build427.md'], capture_output=True, text=True, env=env).stdout
ck('NAME SCAN CLEAN' in n, 'namescan411 on build427.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
