# Build 462 E1.B: orbits of the 3-smooth seeds 3^b, b <= BMAX, with exact landing pair and door.
# For x0 = 3^b the landing identity 3^n 3^b + B = 2^K has drift product P = 2^K / 3^(n + b) exactly,
# so log2 P = eps = K - (n + b) log2 3 (the landing pair is (n + b, K)). The drift is also summed along the
# path as an independent check of that identity. The door is the last odd value before 1, (4^k - 1)/3.
# usage: python3 -I -B e1pow462.py BMAX OUT
import sys, math
sys.dont_write_bytecode = True
from mpmath import mp, mpf, log
mp.dps = 60
L2_3 = log(3) / log(2)
BMAX = int(sys.argv[1]); OUT = sys.argv[2]
LN2 = math.log(2)

def walk(x):
    """returns (odd steps, halvings, door, drift sum of log(1+1/(3v)), first odd value below 10^6)"""
    n = 0; K = 0; dr = 0.0; entry = None
    while x != 1:
        if entry is None and x < 10 ** 6: entry = x
        bl = x.bit_length()
        if bl < 1000: dr += math.log1p(1.0 / (3.0 * x))
        y = 3 * x + 1
        tz = (y & -y).bit_length() - 1
        y >>= tz; n += 1; K += tz
        if y == 1: door = x; break
        x = y
    return n, K, door, dr, entry

rows = []
with open(OUT, 'w') as fo:
    fo.write('# b n_total K door eps=K-n_total*log2(3) P-1 drift_identity_err entry_below_1e6\n')
    for b in range(1, BMAX + 1):
        x0 = 3 ** b
        n, K, door, dr, entry = walk(x0)
        nt = n + b
        eps = mpf(K) - nt * L2_3
        Pm1 = mpf(2) ** eps - 1
        err = abs(float(eps) * LN2 - dr)
        rows.append((b, nt, K, door, float(eps), float(Pm1), err, entry))
        fo.write(f'{b} {nt} {K} {door} {mp.nstr(eps, 12)} {mp.nstr(Pm1, 8)} {err:.2e} {entry}\n')
        if b % 500 == 0: print('b', b, flush=True)
