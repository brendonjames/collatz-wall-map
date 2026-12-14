"""Build 286 E2.4: extinction of the real (9/8)^t tube, two independent exact implementations.
A: subtract forbidden open intervals (n+4/9, n+5/9) in a = (9/8)^t xi / 8; closed intervals kept, degenerate points kept.
B: intersect with allowed closed intervals [n+5/9, n+1+4/9] (different enumeration).
usage: tube286.py A B TMAX"""
import sys, os, math, time
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
def stepA(ivs, sc):
    new = []
    for lo, hi in ivs:
        n0 = math.floor(sc * lo) - 1; n1 = math.floor(sc * hi) + 1; cur = lo
        for n in range(n0, n1 + 1):
            f_lo = (n + Fr(4, 9)) / sc; f_hi = (n + Fr(5, 9)) / sc
            if f_hi <= cur or f_lo >= hi: continue
            if f_lo >= cur: new.append((cur, min(f_lo, hi)))
            cur = max(cur, f_hi)
            if cur > hi: break
        if cur <= hi: new.append((cur, hi))
    # the open cut removes (f_lo, f_hi): keep closed pieces, but a piece [x, x] with x strictly inside a cut must go
    out = []
    for a, b in new:
        if b < a: continue
        if a == b:
            v = sc * a; f = v - math.floor(v)
            if Fr(4, 9) < f < Fr(5, 9): continue
        out.append((a, b))
    return out
def stepB(ivs, sc):
    new = []
    for lo, hi in ivs:
        a0, a1 = sc * lo, sc * hi
        for n in range(math.floor(a0) - 1, math.floor(a1) + 1):
            L, H = n + Fr(5, 9), n + 1 + Fr(4, 9)
            lo2, hi2 = max(L, a0), min(H, a1)
            if lo2 <= hi2: new.append((lo2 / sc, hi2 / sc))
    return new
def run(A, B, TMAX, step):
    ivs = [(Fr(A), Fr(B))]; peak = 1
    for t in range(TMAX + 1):
        ivs = step(ivs, Fr(9, 8) ** t / 8); peak = max(peak, len(ivs))
        if not ivs: return t, peak, 0, None
    return None, peak, len(ivs), ivs
if __name__ == '__main__':
    A, B, TMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    t0 = time.time(); ra = run(A, B, TMAX, stepA); t1 = time.time(); rb = run(A, B, TMAX, stepB); t2 = time.time()
    print(f'[{A}, {B}]: impl A extinct at {ra[0]} (peak {ra[1]}, left {ra[2]}) {t1 - t0:.0f}s | impl B extinct at {rb[0]} (peak {rb[1]}, left {rb[2]}) {t2 - t1:.0f}s', flush=True)
