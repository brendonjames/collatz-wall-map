# Build 364 E1: exact radical-height quality census of the natural A + B = C splits of 2^n (and a C_3 family).
#   split1: 1 + (2^n - 1) = 2^n                     q1 = n log 2 / log(2 rad(2^n - 1))
#   split3: 3^(D-1) + R_n = 2^n, R_n = 2^n - 3^(D-1)  q3 = n log 2 / log(6 rad(R_n))   (R_n odd, prime to 3)
#   split2: P_k + 3^k S_k = 2^n at the middle cut k (P_k = 2^n mod 3^k), divided by the gcd
#   family: 1 + 3^k = M_k  (M_k = 3^k + 1 has base-3 digits 1 0...0 1, so M_k is in C_3)
import sys, os, math, json
sys.path.insert(0, os.path.dirname(__file__))
from radlib364 import quality, positive_triple
mode, N, secs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
RAW = '/mnt/project-files/radheight364/raw/'
res = []; out = []
def say(s): out.append(s); print(s, flush=True)
for n in range(1, N + 1):
    if mode == 'split1':
        A, B, C = 1, 2 ** n - 1, 2 ** n
        if B == 0: continue
    elif mode == 'split3':
        e = int(n * math.log(2) / math.log(3))
        while 3 ** (e + 1) < 2 ** n: e += 1
        while 3 ** e > 2 ** n: e -= 1
        A, B, C = 3 ** e, 2 ** n - 3 ** e, 2 ** n
    elif mode == 'split2':
        D = int(n * math.log(2) / math.log(3)) + 1; k = max(1, D // 2)
        P = 2 ** n % 3 ** k
        if P == 0 or P == 2 ** n: continue
        A, B, C, g = positive_triple(P, 2 ** n - P, 2 ** n)
    elif mode == 'family':
        A, B, C = 1, 3 ** n, 3 ** n + 1
    q, r = quality(A, B, C, secs=secs)
    res.append((n, None if q is None else round(q, 6)))
    say(f'n={n}: q = {"unfactored" if q is None else f"{q:.6f}"}')
fq = [(q, n) for n, q in res if q is not None]
mx = max(fq); over = [n for q, n in fq if q > 1]
say(f'SUMMARY {mode}: factored {len(fq)} of {len(res)}; max q = {mx[0]:.6f} at n = {mx[1]}; q > 1 at n = {over}; mean q over n >= 20: {sum(q for q, n in fq if n >= 20) / max(1, len([1 for q, n in fq if n >= 20])):.4f}')
json.dump(res, open(RAW + f'E1_{mode}.json', 'w'))
open(RAW + f'E1_{mode}.txt', 'w').write('\n'.join(out) + '\n')
