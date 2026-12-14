#!/usr/bin/env python3
"""Build 307 E1.3b: where does the step-to-step correlation of Delta_t come from?
Exact edge tracking on B_{3,2}: edge = (X0, tb), x_t = 9^(j-1) X0 / 8^j, j = t - tb (initial endpoints tb = -1, X0 = xi).
Cut at step t in cell k makes edges X0 = 9k+4 (a right edge) and 9k+5 (a left edge), tb = t.
Contribution of edge e at step t: c_e = +phi(frac) for right edges, -phi(frac) for left edges; Delta_t = sum c_e.
Lag-1 covariance sum_t Delta_t Delta_(t+1) is split into: same edge (e at t and t+1), parent->child (edges born at step t
from a cut of a piece whose edges were alive at t), and the rest. Fractions are exact; phi is evaluated in Fraction and
then converted to float only for the products."""
import sys
from fractions import Fraction as F
p, s, a = 9, 3, 4; q = 8
def frac_num(X0, j):          # frac(x_t) = r / 8^j exactly
    m = q ** j; return (pow(p, j - 1, m) * X0) % m, m
def phi(r, m):
    G = min(max(p * r - a * m, 0), m); return (G - r) / (p * m)
def xval(e, t):
    X0, tb = e; j = t - tb
    return F(X0, p) if j == 0 else F(p ** (j - 1) * X0, q ** j)
def run(A, B, T=10 ** 7):
    pieces = [((A, -1), (B, -1))]
    prev = None; lag = {'same': 0.0, 'family': 0.0, 'rest': 0.0, 'cascade': 0.0}; tot = 0.0; S2 = 0.0; Dprev = None
    lag2 = 0.0
    for t in range(0, T):
        # contributions at step t (edges entering step t); step 0 = the initial cut (no Delta recorded)
        cur = {}; owner = {}
        if t >= 1:
            for i, (L, R) in enumerate(pieces):
                rL, mL = frac_num(L[0], t - L[1]); rR, mR = frac_num(R[0], t - R[1])
                cur[L] = cur.get(L, 0.0) - phi(rL, mL); cur[R] = cur.get(R, 0.0) + phi(rR, mR)
                owner[L] = i; owner[R] = i
            D = sum(cur.values()); S2 += D * D
            if prev is not None:
                pc, pown, born_from = prev
                tot += Dprev * D
                same = sum(v * pc[e] for e, v in cur.items() if e in pc)
                # family: edges born at step t-1 (tb == t-1) vs edges of their parent piece at t-1
                fam = 0.0
                for e, v in cur.items():
                    if e[1] == t - 1 and e in born_from:
                        par = born_from[e]
                        fam += v * sum(pc.get(x, 0.0) for x in par)
                # cascade copies: edge (X0, tb) at t and edge (X0, tb - 1) at t-1 sit at the SAME fraction (x_(t-1)(copy) = x_t)
                casc = sum(v * pc[(e[0], e[1] - 1)] for e, v in cur.items() if (e[0], e[1] - 1) in pc and e[1] >= 0)
                lag['same'] += same; lag['family'] += fam; lag['cascade'] += casc; lag['rest'] += Dprev * D - same - fam - casc
            Dprev = D
        # cut
        new = []; born = {}
        for (L, R) in pieces:
            xL, xR = xval(L, t), xval(R, t)
            kL = xL.numerator // xL.denominator; kR = xR.numerator // xR.denominator
            cL = L; cx = xL
            for k in range(kL - 1, kR + 1):
                lo, hi = F(9 * k + 4, 9), F(9 * k + 5, 9)
                if hi <= cx or lo >= xR: continue
                eR = (9 * k + 4, t); eL = (9 * k + 5, t)
                if cx <= lo: new.append((cL, eR)); born[eR] = (L, R)
                cL, cx = eL, hi; born[eL] = (L, R)
                if cx > xR: break
            if cx <= xR: new.append((cL, R))
        if t >= 1: prev = (cur, owner, born)
        pieces = new
        if not pieces: break
    return t, S2, tot, lag
for A, B in ((256, 512), (512, 1024)):
    t, S2, tot, lag = run(A, B)
    print(f'[{A},{B}] extinct t={t}  lag-1 corr = {tot / S2:+.4f}  split: same-edge {lag["same"] / S2:+.4f}  parent->newborn {lag["family"] / S2:+.4f}  cascade-copy (same X0, born one step apart) {lag["cascade"] / S2:+.4f}  rest {lag["rest"] / S2:+.4f}', flush=True)
