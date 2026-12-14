"""Build 289 tube engines (exact integer arithmetic only, no Fraction, no gcd).

Tube condition at step t:  frac( lam^t * xi / M ) not in (a/D, b/D),  lam = p/q,  for every t = 0, 1, 2, ...
B_{3,2}: p, q, M, D, a, b = 9, 8, 8, 9, 4, 5   (Build 286's (9/8)^t xi / 8 tube).
Closed survivor pieces are kept, including degenerate points; a cut is an OPEN interval.
"extinct at t" = the step index t after whose cut no piece is left (Build 286's convention).

Engine U (the brief's engine, generalised): xi = U / (D p^t); at step t the cut cells have period
  Pm = D M q^t and cut (a M q^t, b M q^t) mod Pm; then U -> p U.   Numbers grow like t log2(p) bits.
Engine X (B_{3,2} only, 'birth-age' engine): every endpoint is x = X / (9 * 8^d) in the step-t cell coordinate
  x = (9/8)^t xi / 8, where d is the endpoint's age; one step is X -> 9X, d -> d + 1. A cut born at cell k is
  X = 9k + 4 or 9k + 5 with d = 0. Numbers grow like 0.17 t + 3 d bits, and ages d stay small, because every
  edge is re-cut with probability about 1/9 per step.
"""
import math, time

# ---------------------------------------------------------------- engine U
def run_U(A, B, TMAX, p=9, q=8, M=8, D=9, a=4, b=5, record=None, every=1):
    pieces = [(D * A, D * B)]
    qt = 1; peak = 1
    for t in range(TMAX + 1):
        Pm = D * M * qt; c1 = a * M * qt; c2 = b * M * qt
        new = []
        for L, R in pieces:
            kL = L // Pm; kR = R // Pm
            cur = L
            for k in range(kL - 1, kR + 1):
                lo = k * Pm + c1; hi = k * Pm + c2
                if hi <= cur or lo >= R:
                    continue
                if lo >= cur:
                    new.append((cur, lo))
                cur = hi
                if cur > R:
                    break
            if cur <= R:
                new.append((cur, R))
        # a degenerate piece strictly inside a cut cannot arise (cut tests are strict), so nothing else to drop
        pieces = new
        n = len(pieces); peak = max(peak, n)
        if record is not None and t % every == 0:
            record(t, pieces, Pm)
        if n == 0:
            return t, peak, 0, []
        pieces = [(p * L, p * R) for L, R in pieces]
        qt *= q
    return None, peak, len(pieces), pieces

# ---------------------------------------------------------------- engine X (B_{3,2})
def _floor(X, d):           # floor(X / (9 * 8^d))
    return (X >> (3 * d)) // 9

def _le(X1, d1, X2, d2):    # X1/(9 8^d1) <= X2/(9 8^d2)
    if d1 >= d2:
        return X1 <= (X2 << (3 * (d1 - d2)))
    return (X1 << (3 * (d2 - d1))) <= X2

def run_X(A, B, TMAX, record=None, every=1, tlog=None):
    # step-0 coordinate x = xi/8 = 9 xi / (9 * 8^1)
    pieces = [(9 * A, 1, 9 * B, 1)]
    peak = 1; t0 = time.time()
    for t in range(TMAX + 1):
        new = []
        for XL, dL, XR, dR in pieces:
            kL = _floor(XL, dL); kR = _floor(XR, dR)
            cX, cd = XL, dL
            for k in range(kL - 1, kR + 1):
                lo = 9 * k + 4; hi = 9 * k + 5      # cut (lo/9, hi/9), age 0
                # skip if hi <= cur  or lo >= R
                if _le(hi, 0, cX, cd) or _le(XR, dR, lo, 0):
                    continue
                if _le(cX, cd, lo, 0):
                    new.append((cX, cd, lo, 0))
                cX, cd = hi, 0
                if not _le(cX, cd, XR, dR):
                    break
            if _le(cX, cd, XR, dR):
                new.append((cX, cd, XR, dR))
        pieces = new
        n = len(pieces); peak = max(peak, n)
        if record is not None and t % every == 0:
            record(t, pieces)
        if tlog is not None and t % tlog == 0 and t:
            print(f'    t = {t}: {n} pieces, peak {peak}, {time.time() - t0:.0f}s', flush=True)
        if n == 0:
            return t, peak, 0, []
        pieces = [(9 * XL, dL + 1, 9 * XR, dR + 1) for XL, dL, XR, dR in pieces]
    return None, peak, len(pieces), pieces

def X_to_U(pieces, t):
    """convert X-engine pieces at step t (cell coords) to U units 9^(t+1) xi: xi = 8 x (8/9)^t."""
    out = []
    for XL, dL, XR, dR in pieces:
        # x = X/(9 8^d);  xi = 8 x 8^t / 9^t;  U = 9^(t+1) xi = 9 * 8^(t+1) * x = X * 8^(t+1-d)
        out.append((XL << (3 * (t + 1 - dL)), XR << (3 * (t + 1 - dR))))
    return out
