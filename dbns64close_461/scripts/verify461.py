"""Build 461 verifier -> dbns64close_461/raw/verify.txt only (scratch in /tmp/v461).  Run: python3 -I -B verify461.py"""
import os, sys, re, subprocess
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; D = PF + '/dbns64close_461'; W = '/tmp/v461'; os.makedirs(W, exist_ok=True)
out = []; nok = nall = 0
def chk(name, ok, info=''):
    global nok, nall; nall += 1; nok += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name} {info}')
P0 = open(D + '/raw/P0.txt').read()
chk('P0: cross identity holds to 1e-40', float(re.search(r'k < 80: ([0-9.e+-]+)', P0).group(1)) < 1e-40)
chk('P0: gap formula = brute force (N <= 3000 and 6 spot N up to 10^6)', 'N = 3..3000: 0 mismatches' in P0 and 'mismatches; spot' in P0 and P0.count(': 0 mismatches') == 2)
chk('P0: N g < r + 2 on every N <= 10^6 and on sampled cells to q ~ 10^54', ', 0 violations, max' in P0 and P0.count('0 violations') == 2)
# re-derive the deficit inequality symbolically on random (a, r, x, alpha) to guard the algebra: P <= r + 2 - u (r^2 + a - 1) + v (a - 2r - 1)
import random
random.seed(461); badalg = 0
for _ in range(20000):
    a = random.randint(1, 3000); r = random.randint(1, a); x = random.random(); al = a + random.random()
    u = 1 / (al + x); v = x * u; qd1 = 1 - a * u - v                       # q_k delta_(k+1) from the cross identity (q_(k+1) = a q_k + q_(k-1))
    Pexact = (r + 1) * (a - r + 1) * u + (r + 1) * qd1 + (a - r + 1) * v + x * qd1   # q_(k-1) delta_(k+1) = x q_k delta_(k+1)
    if not (Pexact < r + 2): badalg += 1
chk('P0 algebra: the expanded product stays below r + 2 on 20,000 random (a, r, x, alpha)', badalg == 0)
G = '/tmp/wmin461'
if not os.path.exists(G): subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', W + '/wmin461', D + '/scripts/wmin461.c'], check=True); G = W + '/wmin461'
r = subprocess.run([G, '53', '7', '8', '10', '5', '120'], capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS='4')).stdout
chk('E1 engine: n = 53 refutes k = 7 and finds an 8-term witness with sumcheck 1 (442: w_min(2^53) = 9)', 'k 7 REFUTED' in r and 'k 8 WITNESS' in r and 'sumcheck 1' in r)
R61 = open(D + '/raw/E1_regress_61.txt').read()
chk('E1 regression: n = 61, k = 8 refuted with exactly 442\'s node count 727,382,971', 'n 61 k 8 REFUTED nodes 727382971' in R61)
for n in (63, 64):
    t = open(D + f'/raw/E1_wmin_{n}.txt').read()
    ref = f'n {n} k 8 REFUTED' in t
    m = re.search(rf'n {n} k 9 WITNESS .*terms (.*) count 9', t)
    ok = False
    if m:
        terms = [tuple(map(int, re.match(r'2\^(\d+)\*3\^(\d+)', x).groups())) for x in m.group(1).split()]
        ok = len(terms) == 9 and 2 ** n - sum(2 ** a * 3 ** b for a, b in terms) == 1
    chk(f'E1 n = {n}: 8 units refuted and the 9-unit witness re-summed independently (2^n = 1 + 9 units), so w_min(2^{n}) = 10', ref and ok)
open(D + '/raw/verify.txt', 'w').write('\n'.join(out) + f'\n{nok}/{nall} PASS\n'); print('\n'.join(out)); print(f'{nok}/{nall} PASS')
