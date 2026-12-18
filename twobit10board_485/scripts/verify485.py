# Build 485 verifier -> raw/verify.txt
import os, sys
sys.dont_write_bytecode = True
from sympy import isprime, n_order
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
L = []
def chk(ok, msg): L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1])
rows = []
for l in open(os.path.join(RAW, 'P0_hunt_1e12.txt')):
    t = l.split(); rows.append(dict(p=int(t[1]), o2=int(t[3]), o3=int(t[5]), v2=int(t[7]), tp=int(t[9]), deep=t[10] == 'DEEP'))
N = 512 * 729
ok = all(isprime(r['p']) and n_order(2, r['p']) == r['o2'] and n_order(3, r['p']) == r['o3'] and (N * 85) % r['o2'] == 0 and r['tp'] == r['o3'] // gcd(r['o3'], 124416)
         and (r['v2'] >= 10) == r['deep'] for r in rows)
chk(ok, f'all {len(rows)} listed primes: prime, orders of 2 and 3 recomputed independently, ord_2 | 2^9 3^6 85, t-period and depth flag correct')
# independent Python rescan below 1e8 (p = 1 mod 1024)
py = sorted(p for p in range(1025, 10 ** 8, 1024) if pow(2, N * 85, p) == 1 and isprime(p))
chk(py == sorted(r['p'] for r in rows if r['p'] < 10 ** 8), f'independent Python scan of p = 1 mod 1024 below 10^8 finds the same {len(py)} primes')
pure = sorted(r['p'] for r in rows if r['deep'] and N % r['o2'] == 0)
chk(pure == [65537, 1492993], f'deep primes (2^10 | ord_3) with ord_2 | 2^9 3^6 below 10^12: {pure} only, both already on Build 454\'s board')
f5 = sorted(r['p'] for r in rows if r['deep'] and N % r['o2'] and (N * 5) % r['o2'] == 0)
f17 = sorted(r['p'] for r in rows if r['deep'] and N % r['o2'] and (N * 17) % r['o2'] == 0)
f85 = sorted(r['p'] for r in rows if r['deep'] and (N * 5) % r['o2'] and (N * 17) % r['o2'] and (N * 85) % r['o2'] == 0)
chk(f5 == [286721, 921601, 16588801] and len(f17) == 3 and len(f85) == 4, f'deep primes needing a clock lift: x5 {f5}; x17 {f17}; x85 {f85}')
chk(isprime(65537) and n_order(3, 65537) // gcd(n_order(3, 65537), 124416) == 128, 'control: 65537 t-period 128 at L = 124,416 (Build 454 value)')
np_ = sum(l.startswith('[PASS]') for l in L); L.append(f'\nverify485: {np_} PASS, {len(L) - np_} FAIL'); print(L[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
