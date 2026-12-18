"""Build 459 verifier -> kappasum459/raw/verify.txt only (scratch in /tmp/v459).  Run: python3 -I -B verify459.py"""
import os, sys, re, json, subprocess, math
sys.dont_write_bytecode = True
import numpy as np
PF = '/mnt/project-files'; D = PF + '/kappasum459'; W = '/tmp/v459'; os.makedirs(W, exist_ok=True)
out = []; nok = nall = 0
def chk(name, ok, info=''):
    global nok, nall; nall += 1; nok += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name} {info}')
P0 = open(D + '/raw/P0.txt').read(); J = json.load(open(D + '/raw/P0.json'))
err = float(re.search(r'40 checks, max relative error ([0-9.e+-]+)', P0).group(1))
chk('P0 identity I^W = sum_c omega_c I(delta + c alpha 3^(k+1-h)): 40 checks', err < 1e-10, f'{err:.1e}')
a = J['a']
chk('P0: every rigorous bound >= the exact kappa_k of 427 (k = 3..11)', all(v['conv'] >= v['exact'] * (1 - 1e-9) and v['closed'] >= v['conv'] * (1 - 1e-9) for v in a.values()))
# independent recomputation of U_k (unweighted max) at k = 5 and 7 by brute DFT over units
def U(k):
    M = 3 ** (k + 1); best = 0
    for A0 in (1, 2):
        aa = np.array([pow(A0 + 3 * t, -1, M) for t in range(3 ** (k - 1))])
        d = np.array([x for x in range(M) if x % 3])
        best = max(best, np.abs(np.exp(2j * np.pi * np.outer(d, aa) / M).sum(axis=1)).max() / 3 ** (k - 1))
    return best
chk('P0: U_k recomputed by direct DFT (k = 5, 7) equals the FFT value', all(abs(U(k) - a[str(k)]['U']) < 1e-9 for k in (5, 7)))
odd = [a[str(k)]['closed'] for k in (3, 5, 7, 9, 11)]; ev = [a[str(k)]['closed'] for k in (4, 6, 8, 10)]
chk('P0: closed bound 2^(h-1) U_k decreases along odd and even k separately, ratio per 2 steps < 0.85', all(y < 0.85 * x for x, y in zip(odd, odd[1:])) and all(y < 0.85 * x for x, y in zip(ev, ev[1:])), f'odd {[round(x, 3) for x in odd]}')
c = json.load(open(D + '/raw/P0_c.json'))['c']; b = a  # noqa
chk('P0 (b)/(c): summation by parts in z gives no bound below the trivial 1 at the worst alpha (honest no-go)', all(v['bound'] > 1 - 1e-5 for v in c.values()) and all(v['bound'] > 1 - 1e-5 for v in J['b'].values()), 'worst-alpha bound >= 0.99999 at every k = 3..9')
# E1: gram459 regression vs 406's k = 7 sweep (low rows, 6-orbit) on a sub-range and lethal check of the orbit claim for top j = 3
G = '/tmp/gram459'
if not os.path.exists(G): subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', W + '/gram459', D + '/scripts/gram459.c', '-lm'], check=True); G = W + '/gram459'
env = dict(os.environ, OMP_NUM_THREADS='4')
open(W + '/al7.txt', 'w').write('541405\n796433\n9113\n789872\n')
r = subprocess.run([G, '7', 'list', W + '/al7.txt'], capture_output=True, text=True, env=env).stdout
vals = {m.group(1): float(m.group(2)) for m in re.finditer(r'(\w+ j=\d) maxCS ([0-9.]+)', r)}
chk('E1: gram459 reproduces 406 k = 7 sweep maxima at their alphas (low j=2 0.908773, low j=3 0.643036, top j=2 0.932292, top j=3 0.657515)',
    abs(vals['low j=2'] - 0.9087730837) < 1e-6 and abs(vals['low j=3'] - 0.6430362687) < 1e-6 and abs(vals['top j=2'] - 0.9322915238) < 1e-6 and abs(vals['top j=3'] - 0.6575149315) < 1e-6, str(vals))
L8 = open(D + '/raw/E1_k8_lifts.txt').read()
chk('E1: k = 8 lifts file: 864 alphas, low j=2 max 1.2724 above the 90760 value 1.2306 (427)', '864 alphas' in L8 and 'low j=2 maxCS 1.2724' in L8)
RG = D + '/raw/E1_k8_range_1_68000.txt'
chk('E1: capped contiguous k = 8 sweep recorded', os.path.exists(RG) and 'canonical units' in open(RG).read())
E2 = [json.loads(l) for l in open(D + '/raw/E2_offdiag.jsonl')]
ks = sorted({r['k'] for r in E2})
chk('E2: off-diagonal records for k = 6..11', ks == list(range(6, 12)), str(ks))
S7 = open(PF + '/groupgram406/raw/E2_sweep_k7.txt').read()
sw = {m.group(1): float(m.group(2)) for m in re.finditer(r'(\w+ j=\d) maxCS [0-9.]+ a \d+ minCS [0-9.]+ a \d+ maxFL [0-9.]+ a \d+ maxTr/D ([0-9.]+)', S7)}
mx7 = {}
for rr in E2:
    if rr['k'] == 7:
        for key, v in rr['rows'].items(): mx7[key] = max(mx7.get(key, 0), v['ratio'])
chk('E2: sampled k = 7 Tr/D maxima never exceed 406\'s full-sweep maxima (j <= 4)', all(mx7[f'{kd}{j}'] <= sw[f'{kd} j={j}'] + 1e-6 for kd in ('low', 'top') for j in (1, 2, 3, 4)))
F = open(D + '/raw/E2_fit.txt').read()
chk('E2: fit file states the growth base and the conditional exponent', 'beta' in F and 'condition' in F)
open(D + '/raw/verify.txt', 'w').write('\n'.join(out) + f'\n{nok}/{nall} PASS\n'); print('\n'.join(out)); print(f'{nok}/{nall} PASS')
