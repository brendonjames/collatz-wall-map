# Build 509 P0: the fiber law. M_k(z; w) at depth d (phase P^d) depends only on z mod 2^(3k-1) -- checked on TRUE big-integer images
# (no masking): random z, random lift z + j*2^(3k-1), true phase P^d. Also: 2^(3k-2) is NOT a period (explicit counterexamples),
# and the uniform mean over u mod 2^(3k-1) is exactly ((1+w)^3/4)^k at every phase (exact rationals, k <= 4).
import os, random, json
from fractions import Fraction as Fr
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
MACH = {'B32': (9, 5, 9), 'B32P': (9, 5, -7), 'B52': (25, 5, 1)}
random.seed(509); out = {}; L = []
def p(s): L.append(s); print(s)
for name, (P, e3, e7) in MACH.items():
    def step(y): return (P*y + e3)//8 if y % 8 == 3 else (P*y + e7)//8
    def poly(z, d, k):
        res = {}
        def rec(z, d, k, s):
            if k == 0: res[s] = res.get(s, 0) + 1; return
            c = (3 - z) % 4
            for t in (c, c + 4): rec(step(z + t * P**d), d + 1, k - 1, s + bin(t).count('1'))
        rec(z, d, k, 0); return res
    good = tot = 0; counter = {}
    for k in range(1, 7):
        per = 1 << (3*k - 1)
        for _ in range(400):
            d = random.randrange(0, 40); z = random.randrange(0, 1 << 60) * 4 + 3 if random.random() < 0.5 else random.randrange(0, 1 << 62)
            if name == 'B32P' and z < 0: continue
            j = random.randrange(1, 1 << 40)
            tot += 1; good += poly(z, d, k) == poly(z + j*per, d, k)
        # smaller period fails
        found = False
        for _ in range(4000):
            d = random.randrange(0, 40); z = random.randrange(0, 1 << 40)
            if poly(z, d, k) != poly(z + per//2, d, k): found = True; break
        counter[k] = found
    # exact uniform mean
    meanok = True
    for k in range(1, 5):
        per = 1 << (3*k - 1)
        for d in range(0, 6):
            for w in (Fr(1, 2), Fr(4, 7), Fr(1, 4), Fr(16, 49)):
                tot_w = Fr(0)
                for u in range(per):
                    pp = poly(u, d, k); tot_w += sum(c * w**s for s, c in pp.items())
                meanok &= tot_w / per == ((1 + w)**3 / 4)**k
    p(f'{name}: M_k(z) == M_k(z + j 2^(3k-1)) on {good}/{tot} random true-integer pairs (k = 1..6, depths 0..39); '
      f'period 2^(3k-2) fails (counterexample found) for k = {[k for k in counter if counter[k]]}; uniform mean = ((1+w)^3/4)^k exactly (k <= 4, d <= 5, 4 tilts): {meanok}')
    out[name] = dict(fiber=[good, tot], counter=counter, mean=meanok)
json.dump(out, open(os.path.join(RAW, 'P0_fiber.json'), 'w'), indent=1)
open(os.path.join(RAW, 'P0_fiber.txt'), 'w').write('\n'.join(L) + '\n')
