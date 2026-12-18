#!/usr/bin/env python3
"""Build 499 E1: a deterministic (no sampling) pair operator for 470's neighbour chain.
State = a neighbour pair (yA, lA, S, c, lB): phase of A's start, the two piece lengths, the space between them; c = 0: the
space is kept as its real size (spaces < SC = 16, so its integer part is explicit); c = 1: only its fractional part is kept and
its integer digit is a fair coin (the 470 rule for long spaces).  All values are rounded to a grid 1/N (the discretization).
One step, for every state and every digit (weights 1/q each, exact enumeration instead of draws):
  stretch by lam = p/q (A's phase gets frac(lam yA + d/q)); the space either stretches exactly (c = 0) or gets its fractional part
  shifted by a fresh digit (c = 1, q branches); measure 2 kc(LA, S mod 1, LB) and 2 G(LB) exactly as 432/470 do;
  cut both stretched pieces by the gaps (k + a/p, k + (a+1)/p); emit B's internal sister pairs and the bridge pair
  (last child of A, space, first child of B).  Each surviving piece is the right element of exactly one pair.
  A swallowed A (no survivor) re-pairs B's first child with the left neighbour X of A, read from the current population of pairs
  whose right element is A (first-order closure of the line); a double swallow is dropped and its weight reported.
Power iteration: the pair measure is renormalized every step; the family factor 1 + KC/KV is read from the converged measure.
usage: op499.py NAME p q a N STEPS [SC] OUT"""
import sys, math, os, json
from collections import defaultdict
sys.dont_write_bytecode = True
import numpy as np
NAME = sys.argv[1]; p, q, a = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); N = int(sys.argv[5]); STEPS = int(sys.argv[6])
SC = float(sys.argv[7]) if len(sys.argv) > 8 else 16.0; OUT = sys.argv[-1]
lam = p / q; g0, g1 = a / p, (a + 1) / p
NG = 1 << 20; z = np.arange(NG + 1) / NG
dd = np.minimum(z, 1 - z); f = np.maximum(0, 1 / p - dd) - 1 / p ** 2
H = np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2) / NG])
Gt = np.concatenate([[0], np.cumsum((H[1:] + H[:-1]) / 2) / NG]); IH = Gt[-1]
def G(x):
    n = math.floor(x); r = x - n; idx = r * NG; i0 = min(int(idx), NG - 1); w = idx - i0
    return n * IH + Gt[i0] * (1 - w) + Gt[i0 + 1] * w
def kc(A, S, B): return G(A + S + B) - G(A + S) - G(S + B) + G(S)
def rd(x): return round(x * N) / N
def cut(x, L):
    """closed survivors of [x, x+L] minus the open gaps; absolute coordinates"""
    e = x + L; out = []; cur = x
    k0 = math.floor(x) - 1; k1 = math.floor(e) + 1
    for k in range(k0, k1 + 1):
        lo, hi = k + g0, k + g1
        if hi <= cur or lo >= e: continue
        if lo > cur: out.append((cur, lo))
        cur = max(cur, hi)
    if cur < e: out.append((cur, e))
    return [(s, t) for s, t in out if t - s > 1e-13]
def key(yA, lA, S, c, lB):
    return (rd(yA % 1.0), rd(lA), rd(S % 1.0) if c else rd(S), c, rd(lB))
out = []
def P(s): print(s, flush=True); out.append(s)
# start: a fresh family, two unit pieces across a long (coin) space
pop = {key(0.0, 1.0, 0.5, 1, 1.0): 1.0}
hist = []
for t in range(STEPS):
    # closure table: pairs indexed by their right element (phase of B's start, lB)
    CL = defaultdict(list)
    for (yA, lA, S, c, lB), w in pop.items():
        yB = (yA + lA + S) % 1.0 if c == 0 else None
        CL[(rd(yB) if yB is not None else None, lB)].append((yA, lA, S, c, w))
    CLn = {}
    for k_, lst in CL.items():
        tw = sum(x[4] for x in lst); CLn[k_] = [(yA, lA, S, c, w / tw) for yA, lA, S, c, w in lst]
    CLlen = defaultdict(list)   # fallback by length only (used when A followed a coin space: its phase was a fresh draw)
    for (yA, lA, S, c, lB), w in pop.items(): CLlen[lB].append((yA, lA, S, c, w))
    for k_ in list(CLlen):
        tw = sum(x[4] for x in CLlen[k_]); CLlen[k_] = [(yA, lA, S, c, w / tw) for yA, lA, S, c, w in CLlen[k_]]
    new = defaultdict(float); KC = KV = 0.0; dropped = 0.0; tot = sum(pop.values())
    for (yA, lA, S, c, lB), w in pop.items():
        w /= tot
        LA, LB = lam * lA, lam * lB
        for dA in range(q):
            yA2 = (lam * yA + dA / q) % 1.0
            brs = [(lam * S, 1.0 / q)] if c == 0 else [((lam * S + dB / q) % 1.0, 1.0 / q ** 2) for dB in range(q)]
            for Sx, wt in brs:
                ww = w * wt
                KC += ww * 2 * kc(LA, Sx % 1.0, LB); KV += ww * 2 * G(LB)
                xB = yA2 + LA + Sx
                cA = cut(yA2, LA); cB = cut(xB, LB)
                for i in range(len(cB) - 1):
                    s0, e0 = cB[i]; s1, e1 = cB[i + 1]
                    new[key(s0, e0 - s0, s1 - e0, 0, e1 - s1)] += ww
                if not cB: continue
                fs, fe = cB[0]
                if cA:
                    ls, le = cA[-1]; sp = fs - le; cc = c
                    if cc == 0 and sp >= SC: cc = 1
                    new[key(ls, le - ls, sp, cc, fe - fs)] += ww
                else:
                    # closure: the left neighbour X of A
                    yAkey = rd(yA % 1.0)
                    lst = CLn.get((yAkey, rd(lA))) or CLlen.get(rd(lA))
                    if not lst: dropped += ww; continue
                    for yX, lX, SX, cX, wx in lst:
                        if cX == 0:
                            xX = yA2 - lam * (SX + lX); cX_ = cut(xX, lam * lX)
                            if not cX_: dropped += ww * wx; continue
                            ls, le = cX_[-1]; sp = fs - le; cc = c
                            if cc == 0 and sp >= SC: cc = 1
                            new[key(ls, le - ls, sp, cc, fe - fs)] += ww * wx
                        else:
                            for dX in range(q):
                                xX = (lam * yX + dX / q) % 1.0; cX_ = cut(xX, lam * lX)
                                if not cX_: dropped += ww * wx / q; continue
                                ls, le = cX_[-1]
                                new[key(ls, le - ls, (fs - le) % 1.0, 1, fe - fs)] += ww * wx / q
    # prune
    tw = sum(new.values()); pop = {k_: v for k_, v in new.items() if v > 1e-13 * tw}
    fac = 1 + KC / KV; hist.append((t, len(pop), fac, dropped, tw))
    if t % 5 == 0 or t == STEPS - 1:
        P(f'{NAME} N={N} step {t}: states {len(pop)}, growth {tw:.4f}, step factor {fac:.5f}, dropped (double swallow / no closure) {dropped:.2e}')
tail = [h[2] for h in hist[-20:]]
P(f'{NAME} (p, q, a) = ({p}, {q}, {a}), N = {N}, SC = {SC}: FAMILY FACTOR (mean of last 20 steps) = {np.mean(tail):.5f} (spread {max(tail) - min(tail):.1e}); '
  f'growth {np.mean([h[4] for h in hist[-20:]]):.5f}; states {len(pop)}; dropped weight per step {np.mean([h[3] for h in hist[-20:]]):.2e}')
json.dump({'name': NAME, 'p': p, 'q': q, 'a': a, 'N': N, 'SC': SC, 'hist': hist}, open(OUT + '.json', 'w'))
open(OUT + '.txt', 'w').write('\n'.join(out) + '\n')
