"""Build 456 verifier -> reach65537_456/raw/verify.txt only (scratch /tmp/v456).  Run: python3 -I -B verify456.py"""
import os, sys, json, subprocess, re
from math import comb
from fractions import Fraction
sys.dont_write_bytecode = True
D = '/mnt/project-files/reach65537_456'; W = '/tmp/v456'; os.makedirs(W, exist_ok=True)
out = []; nok = nall = 0
def chk(name, ok, info=''):
    global nok, nall; nall += 1; nok += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name} {info}')
J = json.load(open(D + '/raw/P0_reachpoly.json')); data = J['data']
chk('391/425 numbers: 65537 r=3 o=1 -> 1761, r=4 (o = 1 mod 3 mask) -> 8193', data['16']['3:1'] == 1761 and data['16']['4:mod3'] == 8193)
# any-mask reach = cumulative cyclic NAF count  sum_{w<=r} 2^w n/(n-w) C(n-w, w)
def naf(n, w): return 1 if w == 0 else 2 ** w * n * comb(n - w, w) // (n - w)
ok = all(data[str(n)][f'{r}:any'] == (1 if r >= 2 else 0) + sum(naf(n, w) for w in range(1, min(r, n // 2) + 1)) for n in range(6, 27, 2) for r in range(1, 7))
chk('exact-r any-mask reach == (0 if r >= 2) + sum_{1 <= w <= r} cyclic signed-NAF count N_w(n), all even n = 6..26, r = 1..6', ok)
# total cyclic signed NAF count of length n is 2^n + 1 (n even): sum_w naf(n, w)
chk('sum over w of cyclic signed NAF counts == 2^n + 1 for even n = 4..40', all(sum(naf(n, w) for w in range(n // 2 + 1)) == 2 ** n + 1 for n in range(4, 41, 2)))
# bijection: evaluate every cyclic NAF (n = 8, 12, 16) negacyclically and check all residues distinct
def bij(n):
    F = 2 ** n + 1; seen = set(); cnt = 0
    def rec(pos, val, first_nz, prev_nz):
        nonlocal cnt
        if pos == n: seen.add(val % F); cnt += 1; return
        rec(pos + 1, val, first_nz, False)
        if prev_nz or (pos == n - 1 and first_nz): return
        for s in (1, -1): rec(pos + 1, val + s * 2 ** pos, first_nz or pos == 0, True)
    rec(0, 0, False, False); return cnt, len(seen), F
for n in (8, 12, 16):
    c, s, F = bij(n); chk(f'n = {n}: {c} cyclic NAFs map onto {s} distinct residues of {F}', c == F and s == F)
# polynomial fits
fits = J['fits']
def P(key, n): return sum(Fraction(c) * n ** p for p, c in enumerate(fits[key]['poly']))
chk('8193 = P_4,mod3(16); P_4,mod3(18) = 14047, P(20) = 22561 (not of the form 2^k + 1: the clean 2^13 + 1 is a coincidence at n = 16)',
    P('4:mod3', 16) == 8193 and P('4:mod3', 18) == 14047 and P('4:mod3', 20) == 22561 and all((int(P('4:mod3', n)) - 1) & (int(P('4:mod3', n)) - 2) != 0 for n in (18, 20, 22, 24, 26)))
chk('1761 = P_3,1(16) = 1 - 2n - n^2 + n^3/2 at n = 16', P('3:1', 16) == 1761 and fits['3:1']['poly'] == ['1', '-2', '-1', '1/2'])
chk('every r <= 4 fit valid from n <= 8 and confirmed on independent n', all(fits[k]['valid_from'] <= 8 and fits[k]['extra_checks'] for k in fits if int(k.split(':')[0]) <= 4))
# rerun the reach DP (n = 8, 16) and compare
subprocess.run([sys.executable, '-I', '-B', D + '/scripts/reach456.py'], capture_output=True, check=True)
r = json.load(open(D + '/raw/P0_reach.json'))
chk('reach456 rerun agrees with reachpoly table at n = 8, 16', all(r[str(n)][str(rr)][str(o)] == data[str(n)][f'{rr}:{o}'] for n in (8, 16) for rr in range(1, 7) for o in range(rr + 1)))
# join benchmark rerun
subprocess.run(['gcc', '-O3', '-march=native', '-o', W + '/join456', D + '/scripts/join456.c'], check=True)
def run(*a): return subprocess.run([W + '/join456', *map(str, a)], capture_output=True, text=True, check=True).stdout
t = run(10); arch = open(D + '/raw/E1_join_K8_K10.txt').read()
cA = re.search(r'route A .*candidates (\d+)', t).group(1)
chk('K = 10 rerun: routes A and B agree (3,614,104 candidates) and match the archived run', 'same candidate count: yes' in t and cA == '3614104' and 'candidates 3614104' in arch)
for args in ((10, 5, 8, 41, 100, 12, 14, 17), (10, 1001, 2, 3, 998, 20, 33, 40)):
    t = run(*args); chk(f'lethal control: planted pair {args[1:5]} with free tuple {args[5:]} passes both routes', 'planted pair passes: yes' in t and 'same candidate count: yes' in t)
# survivor law: candidates ~= pairs^2 * |S| / 65537 / buckets
for K, f in ((12, 'E1_join_K12.txt'), (14, 'E2_join_K14_routeB.txt')):
    tt = open(D + '/raw/' + f).read(); c = int(re.search(r'route B .*candidates (\d+)', tt).group(1))
    pred = (2 ** (2 * K - 2)) ** 2 * 1761 / 65537 / 2 ** (K - 1)
    chk(f'K = {K}: candidates {c} vs information law {pred:.4g} (ratio within 0.5%)', abs(c / pred - 1) < 0.005, f'{c / pred:.5f}')
out.append(f'TOTAL {nok}/{nall}')
open(D + '/raw/verify.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
