"""Build 530 verify: rebuilds raw/verify.txt (+ harness.txt, namescan.txt).  usage: python3 -I -B eighthmoment530/scripts/verify530.py"""
import os, sys, json, subprocess, time, itertools, cmath, math
import numpy as np
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.normpath(os.path.join(HERE, '..', 'raw')); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    npass += bool(ok); nfail += (not ok); L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1], flush=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
# ---- P0 regression against 459, fresh
if os.path.exists('/tmp/v530_p0.jsonl'): os.remove('/tmp/v530_p0.jsonl')
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'p0_530.py'), '8', '/tmp/v530_p0.jsonl', '4873729', '2384195', '90760'], capture_output=True, env=env, timeout=600)
old = {}
for l in open(os.path.join(ROOT, 'kappasum459', 'raw', 'E2_offdiag.jsonl')):
    r = json.loads(l)
    if r['k'] == 8: old[r['alpha']] = r['rows']
new = [json.loads(l) for l in open('/tmp/v530_p0.jsonl')]
dev = max(abs(r['rows'][nm]['FLn'] - old[r['alpha']][nm]['FLn']) / old[r['alpha']][nm]['FLn'] for r in new if r['alpha'] in old for nm in old[r['alpha']])
chk(dev < 1e-12 and len([r for r in new if r['alpha'] in old]) >= 2, f'P0 regression: the t-resolved evaluator reproduces 459 FLn at k = 8 (two archived alphas, all 12 groupings), max relative deviation {dev:.1e}')
# ---- gamma identity and the exact factorisation, on every record
recs = []
for k in range(5, 13):
    p = os.path.join(RAW, f'E1_diag_k{k}.jsonl')
    if os.path.exists(p): recs += [json.loads(l) for l in open(p)]
g = [v['A0'][a]['gamma'] for r in recs for v in r['rows'].values() for a in ('1', '2')]
rc = max(abs(v['A0'][a]['recon'] - v['A0'][a]['FLn_A0']) / v['A0'][a]['FLn_A0'] for r in recs for v in r['rows'].values() for a in ('1', '2'))
chk(max(abs(x - 1) for x in g) < 1e-9, f'identity: sum_t |G_t|^4 = 3^(k-1) 6^(k-1) exactly, for every alpha and A0 ({len(recs)} records, k = 5..12; max |gamma - 1| = {max(abs(x - 1) for x in g):.1e})')
# exact integer-free check of the identity at k = 4, 5: brute sum over a unit class mod 3^k
okid = True
for k in (3, 4, 5, 6):
    for c in (1, 2):
        s = sum(math.prod(abs(1 + cmath.exp(2j * math.pi * u / 3 ** e)) ** 4 for e in range(2, k + 1)) for u in range(c, 3 ** k, 3))
        okid &= abs(s - 3 ** (k - 1) * 6 ** (k - 1)) < 1e-6 * s
chk(okid, 'identity brute force: for k = 3..6 and both unit classes, the class sum of prod |1 + e(u/3^s)|^4 equals 3^(k-1) 6^(k-1)')
chk(rc < 1e-9, f'factorisation FL / sqrt(2^(k-1)) = kappa 2^-j / 12 per A0 holds on every record (max rel. error {rc:.1e})')
fit = json.load(open(os.path.join(RAW, 'E1_fit.json')))
n5 = fit['res']['5']['n']
chk(n5 == 6561, f'E1: k = 5 swept over all {n5} units alpha < N/2 (true max); k = 6..12 on samples ' + ', '.join(f'{k}:{fit["res"][k]["n"]}' for k in sorted(fit['res'], key=int) if k != '5'))
cs = all(fit['res'][k]['rows'][nm]['kappa'] ** 2 <= fit['res'][k]['rows'][nm]['M4'] * (1 + 1e-12) for k in fit['res'] for nm in fit['res'][k]['rows'])
chk(cs, 'mean-square step: max kappa^2 <= max M4 in every (k, grouping, j)')
# ---- E2
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'e2_530.py'), '3', '10', '/tmp/v530_e2.txt', '/tmp/v530_e2.json'], capture_output=True, env=env, timeout=600)
a, b = json.load(open('/tmp/v530_e2.json')), json.load(open(os.path.join(RAW, 'E2_moments.json')))
same = all(abs(a[k]['1']['L'][p] - b[k]['1']['L'][p]) < 1e-12 and abs(a[k]['1']['share'][p] - b[k]['1']['share'][p]) < 1e-9 for k in a for p in a[k]['1']['L'])
chk(same, 'E2: fresh rerun k = 3..10 identical to the archived moments and pair-locked shares')
o489 = json.load(open(os.path.join(ROOT, 'highcoset489', 'raw', 'E1_spectrum.json')))
m = max(abs(b[k]['1']['L'][str(p)] - o489[k][key]) for k in b for p, key in ((1, 'rms'), (2, 'l4'), (3, 'l6'), (4, 'l8')))
chk(m < 1e-9, f'E2: L2, L4, L6, L8 for k = 3..14 match 489 (max deviation {m:.1e})')
# brute-force pair-locked sum at k = 3, p = 2 and 3, straight from the tuple definition
k = 3; M = 3 ** (k + 1); mass = 6.0 ** (k - 1)
Fv = lambda x: math.prod(4 * math.cos(math.pi * (x % 3 ** s) / 3 ** s) ** 2 for s in range(2, k + 1)) * cmath.exp(2j * math.pi * x / M) / mass
S = [pow(1 + 3 * t, -1, M) for t in range(3 ** (k - 1))]; units = [x for x in range(1, M) if x % 3]
okb = True
for p in (2, 3):
    tot = 0.0
    for al in units:
        Hs = [abs(Fv(al * y % M)) ** 2 for y in S]
        for ys in itertools.product(range(len(S)), repeat=p):
            mult = {}
            for y in ys: mult[y] = mult.get(y, 0) + 1
            tot += math.factorial(p) / math.prod(math.factorial(c) for c in mult.values()) * math.prod(Hs[y] for y in ys)
    bf = tot / len(units); arch = b['3']['1']['share'][str(p)] * b['3']['1']['L'][str(p)] ** (2 * p)
    okb &= abs(bf - arch) < 1e-9 * arch
chk(okb, 'E2 brute force at k = 3: the pair-locked sum from explicit p-tuples (weight = number of rearrangements) equals the power-sum formula, p = 2, 3')
chk(abs(b['3']['1']['share']['2'] - 1.0) > 0.05, f'lethal: the pair-locked share is not the trivial value 1 (k = 3, p = 2 share {b["3"]["1"]["share"]["2"]:.4f}), so the split is a real measurement')
s14 = b['14']['1']
chk(s14['share']['4'] < 0.05 and s14['top']['1%'] > 0.97, f'E2 at k = 14: pair-locked share of mean|J|^8 = {s14["share"]["4"]:.4f}; top 1% of alphas carry {s14["top"]["1%"]:.4f} of it')
ks = sorted(int(x) for x in b)
pr = [b[str(ks[i + 1])]['1']['D']['1'] / b[str(ks[i])]['1']['D']['1'] for i in range(len(ks) - 1)]
chk(max(abs(x - 2 ** -0.5) for x in pr) < 1e-9, 'E2: the p = 1 pair-locked part falls by exactly 2^(-1/2) per k (it is the diagonal identity)')
# ---- harness, namescan, pyc
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True, env=env)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build530.md')], capture_output=True, text=True, env=env).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build530.md: 0 hits')
CUT = time.mktime(time.strptime('2026-12-18', '%Y-%m-%d'))
pyc = [os.path.normpath(os.path.join(dp, f)) for b_ in ('eighthmoment530', 'highcoset489', 'kappasum459', 'growbundle427', 'groupgram406') for dp, _, fs in os.walk(os.path.join(ROOT, b_)) for f in fs if f.endswith('.pyc')]
bad = [p for p in pyc if '/eighthmoment530/' in p or os.path.getmtime(p) >= CUT]
chk(not bad, f'no .pyc in eighthmoment530 and none written into the read-only deps ({len(pyc)} pre-existing archive .pyc)')
L.append(f'\nverify530: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
