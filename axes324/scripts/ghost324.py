"""Build 324 -- the two-pair ghost 1110010 of R = 4 in base 3.
2^n = 256 + (3^b3 - 3^a3)/2 + (3^b4 - 3^a4)/2,  7 <= a3 < b3 < a4 < b4.   With a = n - 8:
      2^9 (2^a - 1) = 3^a3 (3^c1 - 1) + 3^a4 (3^c2 - 1),     c1 = b3 - a3, c2 = b4 - a4.
Mechanics used (all exact):
  (G1) v3(LHS) = v3(2^a - 1) = a3 >= 7  ->  a even, v3(a) = a3 - 1, so 2*3^(a3-1) | a and 3 does not divide a / (2*3^(a3-1)).
  (G2) the top: 3^b4 > 2^9(2^a - 1) > 3^b4 - 3^a4 >= (2/3) 3^b4, so b4 = T(a) is pinned by size (and must exist).
  (G3) then Y := 3^T - 3^a3 - 2^9(2^a - 1) = 3^a4 - 3^b3 = 3^b3 (3^m - 1), m = a4 - b3 >= 1:
       v3(Y) = b3 > a3 and Y / 3^b3 + 1 must be a power of 3.  Every a gives ONE exact test.
Box: a3 = 7..AMAX3, a = 2*3^(a3-1)*t, 3 does not divide t, t <= TMAX.  Residues mod 3^K are exact; T comes from high-precision logs
(a borderline flag is raised if the fractional part is within 1e-30 of an integer)."""
import sys, time, json
from mpmath import mp, mpf, log, ceil, floor
mp.dps = 80
L32 = log(2) / log(3)
def run(a3lo, a3hi, TMAX, K=80, out=None):
    M = 3 ** K; rows = []; t0 = time.time()
    for a3 in range(a3lo, a3hi + 1):
        base = 2 * 3 ** (a3 - 1); tested = surv1 = surv2 = border = 0
        for t in range(1, TMAX + 1):
            if t % 3 == 0: continue
            a = base * t; tested += 1
            # (G1) exact: v3(2^a - 1) must equal a3 (it does by construction for t not divisible by 3) -- verify cheaply mod 3^(a3+1)
            # (G2) T = ceil(log3(2^9 (2^a - 1))) ; need 3^T <= 1.5 * 2^9 (2^a - 1)
            x = (a + 9) * L32            # log3 of 2^(a+9); the -1 is invisible at this size
            T = int(ceil(x)); fr = T - x  # 3^T / 2^(a+9) = 3^fr
            if abs(x - floor(x)) < mpf(10) ** -30: border += 1
            if 3 ** fr > 1.5: continue    # no admissible top
            surv1 += 1
            Y = (pow(3, T, M) - 3 ** a3 - 512 * (pow(2, a, M) - 1)) % M
            if Y == 0: rows.append(dict(a3=a3, a=a, note='Y = 0 mod 3^K')); continue
            v = 0
            while Y % 3 == 0: Y //= 3; v += 1
            if v <= a3: continue          # needs b3 = v3(Y) > a3
            # Y / 3^b3 + 1 = 3^m with m = a4 - b3 ~ T - b3 >> K - v : so Y/3^v + 1 == 0 mod 3^(K - v)
            if (Y + 1) % 3 ** (K - v) == 0:
                surv2 += 1; rows.append(dict(a3=a3, a=a, b3=v, note='survives mod 3^K'))
        line = f'a3 = {a3}: a = {base} * t, t <= {TMAX}, 3 does not divide t: tested {tested}; admissible top {surv1}; v3(Y) > a3 and power-of-3 test survivors {surv2}; borderline logs {border}  [{time.time() - t0:.0f}s]'
        print(line, flush=True)
        if out: out.append(line)
    return rows
if __name__ == '__main__':
    a3lo, a3hi, TMAX = map(int, sys.argv[1:4]); out = []
    rows = run(a3lo, a3hi, TMAX, out=out)
    print('survivors:', rows)
    if len(sys.argv) > 4:
        open(sys.argv[4], 'w').write(__doc__ + '\n' + '\n'.join(out) + f'\nsurvivors: {rows}\n')
