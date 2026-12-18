"""Build 455 verifier -> twobit8inhom_455/raw/verify.txt only.  Run: python3 -I -B verify455.py"""
import sys, json, math
sys.dont_write_bytecode = True
import mpmath as mp
D = '/mnt/project-files/twobit8inhom_455'
out = []; nok = nall = 0
def chk(name, ok, info=''):
    global nok, nall; nall += 1; nok += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name} {info}')
r = json.load(open(D + '/raw/E2_inhom_D1000.json'))
chk('E2 at 10^1000: brackets certified, 4/4 twin families dead, no generic-m failure', r['brackets'] and all(f['dead'] and not f['fails'] for f in r['fams']) and len(r['fams']) == 4)
chk('every reduction bound sits far below the lifted minimum', all(f['worst'] < f['ymin'] / 10 for f in r['fams']), str([round(f['worst']) for f in r['fams']]))
r1 = json.load(open(D + '/raw/E2_inhom_D100.json')); chk('E2 at 10^100 agrees (4/4 dead)', all(f['dead'] for f in r1['fams']))
# exact algebra
A8 = 1 + 3**4 + 3**5 + 3**6 + 3**15 + 3**17 + 3**18
chk('65-family ghost: 2^23 (1 + 2^6) = A + 3^15 exactly; A = 1 mod 3 (odd m impossible)', 2**23 * 65 == A8 + 3**15 and A8 % 3 == 1)
def ispow3(v):
    while v % 3 == 0: v //= 3
    return v == 1
chk('exceptional m: 1 + 2^m is a power of 3 only for m = 1, 3 (checked m <= 4000)', [m for m in range(1, 4001) if ispow3(1 + 2**m)] == [1, 3])
chk('small-y exact search: only the ghost (23, 6, 15)', r['small'] == [[23, 6, 15]])
# lethal control: plant a true solution 2^i (1 + 2^m) = A' + 3^Y and check the reduction does NOT exclude it
mp.mp.dps = 400; a = mp.log(3) / mp.log(2)
m0, Y0 = 10, 300; i0 = next(i for i in range(400, 600) if 2**i * (1 + 2**m0) > 3**Y0); Ap = 2**i0 * (1 + 2**m0) - 3**Y0; assert 0 < Ap < 3**Y0
ps, qs = [], []; pm, qm, p, q = 0, 1, 1, 0; x = a
while q <= 10**120:
    ai = int(mp.floor(x)); pm, p = p, ai * p + pm; qm, q = q, ai * q + qm; ps.append(p); qs.append(q); x = 1 / (x - ai)
YM = 10**100; k = next(k for k in range(len(qs)) if qs[k] > 100 * YM)
b = mp.log(1 + mp.mpf(2)**m0) / mp.log(2)
for kk in range(k, len(qs)):
    eps = abs(qs[kk] * b - mp.nint(qs[kk] * b)) - YM * abs(qs[kk] * a - ps[kk])
    if eps > 0: break
yb = float((mp.log(2 * Ap) + mp.log(qs[kk]) - mp.log(eps)) / mp.log(3))
chk('lethal: planted solution (i, m, Y) = (i0, 10, 300) with 0 < A\' < 3^Y is NOT excluded (reduction bound >= planted Y)', yb >= Y0, f'bound {yb:.1f}')
chk('lethal: the planted identity is exact', 2**i0 * (1 + 2**m0) == Ap + 3**Y0)
out.append(f'TOTAL {nok}/{nall}')
open(D + '/raw/verify.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
