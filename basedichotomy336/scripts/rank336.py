#!/usr/bin/env python3
"""Build 336 P0.1: exact rank of the constraints Psi(2^W x) = Psi(x) (x = 1, 2, ...) on base-B window sums of length r.
Weights live modulo telescoping: full rank = B^r - B^(r-1) means Psi == 0 on the integers.
Rank is computed modulo two large primes (a full rank mod p certifies full rank over Q; deficiency is reported for both).
usage: rank336.py B r Wmax [xmax]"""
import sys
sys.path.insert(0, '/mnt/project-files/invariance323/scripts')
from invariance323 import diffrow, RankMod, target_rank
import invariance323 as I
P2 = (1 << 89) - 1
class RankMod2(RankMod):
    pass
def rank_for(B, r, W, xmax, primes=(I.P, P2)):
    out = []
    for p in primes:
        I.P = p; R = RankMod(); x = 0; tgt = target_rank(B, r); last = 0
        while R.rank < tgt and x < xmax:
            x += 1
            if R.add(diffrow(2 ** W * x, x, B, r)): last = x
        out.append((R.rank, last if R.rank == tgt else x))
    I.P = primes[0]
    return tgt, out
if __name__ == '__main__':
    B, r, Wmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); xmax = int(sys.argv[4]) if len(sys.argv) > 4 else 20000
    for W in range(1, Wmax + 1):
        tgt, out = rank_for(B, r, W, xmax)
        (r1, x1), (r2, x2) = out
        print(f"B={B} r={r} W={W:2d}: rank {r1}/{tgt} (mod 2^61-1), {r2}/{tgt} (mod 2^89-1); {'FULL, last x needed ' + str(x1) if r1 == tgt else 'nullity ' + str(tgt - max(r1, r2)) + ' after x <= ' + str(x1)}", flush=True)
