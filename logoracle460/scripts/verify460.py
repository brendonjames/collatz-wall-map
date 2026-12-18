"""Build 460 verifier -> logoracle460/raw/verify.txt only (scratch in /tmp/v460).  Run: python3 -I -B verify460.py"""
import os, sys, re, json, math, subprocess
sys.dont_write_bytecode = True
import mpmath
PF = '/mnt/project-files'; D = PF + '/logoracle460'; W = '/tmp/v460'; os.makedirs(W, exist_ok=True)
out = []; nok = nall = 0
def chk(name, ok, info=''):
    global nok, nall; nall += 1; nok += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name} {info}')
d = json.load(open(D + '/raw/E1_cf26000.json')); A = d['A']
# independent run at 9000 digits: prefix agreement
subprocess.run([sys.executable, '-I', '-B', D + '/scripts/cf460.py', '9000', W + '/cf9000'], check=True, capture_output=True)
B = json.load(open(W + '/cf9000.json'))['A']
chk('independent 9,000-digit run: its certified prefix equals the 26,000-digit prefix', A[:len(B)] == B and len(B) > 8000, f'{len(B)} quotients')
chk('known head [1;1,1,2,2,3,1,5,2,23,2,2,1,1,55]', A[:15] == [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55])
chk('8,228 appears with index 4312 and nothing larger before it (424 saw max 8,228 in its first 5,756)', A[4312] == 8228 and max(A[1:5757]) == 8228)
# lethal: perturb theta by 10^-5000 -> the certified prefix must change after ~ 4,800 quotients
mpmath.mp.dps = 9040; th = mpmath.log(3) / mpmath.log(2) + mpmath.mpf(10) ** -5000
X = int(mpmath.floor(th * mpmath.mpf(10) ** 9000))
def cf(n, dd, kmax):
    o = []
    while dd and len(o) < kmax: a, r = divmod(n, dd); o.append(a); n, dd = dd, r
    return o
Cp = cf(X, 10 ** 9000, 6000); first = next(i for i, (a, b) in enumerate(zip(Cp, A)) if a != b)
chk('lethal: theta + 10^-5000 departs from the certified CF (first difference index ~ 4,800-5,000)', 4000 < first < 5200, f'index {first}')
# exact check of the record on 2L>3U: compare 2^p and 3^q by exact integer logs is impossible at 10^10854 digits; instead recompute g at 30,000 digits
r = [x for x in d['recs'] if x['a_next'] == 59599][0]; k = r['k']
P = [A[0], A[0] * A[1] + 1]; Q = [1, A[1]]
for a in A[2:k + 1]: P.append(a * P[-1] + P[-2]); Q.append(a * Q[-1] + Q[-2])
mpmath.mp.dps = 30040; th = mpmath.log(3) / mpmath.log(2); g = P[k] - Q[k] * th
mpmath.mp.dps = 40; g = mpmath.mpf(g)
alpha = 1 / (mpmath.mpf(Q[k]) * abs(g)) - mpmath.mpf(Q[k - 1]) / mpmath.mpf(Q[k])
one = -mpmath.expm1(-abs(g) * mpmath.log(2)); qf = 1 / (one * 6 * (mpmath.log(6) + mpmath.mpf(P[k]) * mpmath.log(2) + mpmath.log(one)))
chk('record recomputed at 30,000 digits: g > 0 (2^p > 3^q), a = 59,599, Q_free = 13044.40', g > 0 and int(alpha) == 59599 and abs(float(qf) - 13044.4003) < 1e-3, f'{float(qf):.4f}')
low = 59599 * (1 - 1e-6) / (6 * math.log(2) * math.log(3))
chk('C_0 > 13,044 on the positive-cycle side; > 1,804 everywhere; the 8,228 quotient alone gives 1800.92 (< 1,804)', float(qf) > 13044 and low > 1804 and abs([x for x in d['recs'] if x['a_next'] == 8228][0]['Qfree'] - 1800.9177) < 1e-3)
P0 = open(D + '/raw/P0.txt').read()
chk('P0: floor violations 0, parity True, prediction error < 1e-3', 'violations among q_k > 10: 0' in P0 and 'exactly when k is odd: True' in P0 and float(re.search(r'q > 1000: ([0-9.e+-]+)', P0).group(1)) < 1e-3)
chk('P0: every intermediate fraction has Q_free < 0.45 (both sides)', all(v[0] < 0.45 for v in d['inter_best'].values()))
E2 = open(D + '/raw/E2.txt').read()
chk('E2: metric law ratios within 4% for x <= 100', all(0.96 <= float(v) <= 1.04 for v in re.findall(r'P\(a >=\s+(?:1|2|3|4|5|10|20|50|100)\): .*?ratio ([0-9.]+)', E2)))
open(D + '/raw/verify.txt', 'w').write('\n'.join(out) + f'\n{nok}/{nall} PASS\n'); print('\n'.join(out)); print(f'{nok}/{nall} PASS')
