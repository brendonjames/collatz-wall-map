# Build 510 E2: the 2-adic series picture of the eternal set and the hull lemma, exact rationals / big ints.
#  (a) every eternal 2-adic point is x(eps) = -5 - (4/9) sum_t eps_t (8/9)^t (2-adic sum); the SAME series summed in the reals lies in [-9, -5].
#      For eventually periodic eps both sums are one rational (a geometric series), so x(eps) lies in the hull -> never a positive integer.
#  (b) hull lemma on rationals A/b (b odd <= 17, |A/b| <= 2^12): every rational that free-runs 150 steps lies in [-9, -5]; and it is a periodic point.
#  (c) gate statistics from the E1 histogram are written by ana510.py.
import os, json, random
from fractions import Fraction as Fr
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
random.seed(510); L = []; out = {}
def p(s): L.append(s); print(s)
for name, (e3, e7) in {'B32': (5, 9), 'B32P': (5, -7)}.items():
    a_ = Fr(-(e7 - e3), 9); q = Fr(8, 9)     # D_t = a_ * q^t * (2-adic), and r0 = -e3
    # (a) periodic words: rational sum, 2-adic class, real value
    ok = 0; tot = 0; inhull = True
    lo, hi = min(-e3, -e7), max(-e3, -e7)
    for _ in range(400):
        pre = [random.getrandbits(1) for _ in range(random.randrange(0, 6))]; per = [random.getrandbits(1) for _ in range(random.randrange(1, 7))]
        # sum over t of eps_t q^t with eps = pre + per^infinity
        sp = sum(Fr(e) * q**t for t, e in enumerate(pre))
        P = len(per); sper = sum(Fr(e) * q**t for t, e in enumerate(per)) * q**len(pre) / (1 - q**P)
        x = Fr(-e3) + a_ * (sp + sper)
        inhull &= lo <= x <= hi
        # 2-adic check: x mod 2^(3K-1) equals the cube corner for the first K-1 letters, K = 30
        K = 30; n = 3*K - 1; M = 1 << n
        eps = (pre + per * 40)[:K - 1]
        corner = (-e3 + sum((-(e7 - e3) * 8**t * pow(9, -(t + 1), M)) for t in range(K - 1) if eps[t])) % M
        xm = (x.numerator * pow(x.denominator, -1, M)) % M
        tot += 1; ok += (xm == corner)
    p(f'{name}: eventually periodic switch words: 2-adic sum of -e3 + (-(e7-e3)/9) sum eps_t (8/9)^t matches the cube corner mod 2^89 on {ok}/{tot}; the same rational lies in [{lo}, {hi}] every time: {inhull}')
    out[name] = dict(periodic=[ok, tot], hull=inhull)
    # (b) hull lemma on rationals
    eternal = []; maxfr_out = 0; maxpt = None
    for b in range(1, 18, 2):
        for A in range(-b * 4096, b * 4096 + 1):
            if Fr(A, b).denominator != b: continue
            # y = A/b as a 2-adic number; free iff A * b^-1 = 3 mod 4; step keeps the denominator b
            y = A; k = 0
            while k < 150:
                if (y * pow(b, -1, 8)) % 4 != 3: break
                e = e3 if (y * pow(b, -1, 8)) % 8 == 3 else e7
                y = (9*y + e*b) // 8; k += 1
            if k == 150: eternal.append(Fr(A, b))
            elif not (lo <= Fr(A, b) <= hi) and k > maxfr_out: maxfr_out, maxpt = k, Fr(A, b)
    ins = all(lo <= x <= hi for x in eternal)
    p(f'{name}: rationals A/b, b odd <= 17, |A/b| <= 4096: {len(eternal)} survive 150 free steps: {sorted(set(eternal))[:12]}{" ..." if len(set(eternal)) > 12 else ""}; all in the hull: {ins}; '
      f'longest free run outside the hull: {maxfr_out} steps (at {maxpt})')
    out[name].update(eternal=[str(x) for x in sorted(set(eternal))], eternal_in_hull=ins, longest_outside=[maxfr_out, str(maxpt)])
json.dump(out, open(os.path.join(RAW, 'E2_series.json'), 'w'), indent=1)
open(os.path.join(RAW, 'E2_series.txt'), 'w').write('\n'.join(L) + '\n')
