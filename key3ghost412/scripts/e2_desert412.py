"""Build 412 E2 + E1.2 (tree side).  Reads the exact accumulators of e2_desertmass412.c (depth 28, three machines).
E2: pi_n(F_k) / 4^-k, ghost-cylinder share, the one-step free-child identity F[n][k][w] = FC[n+1][k-1][w] (exact integers),
    and the survivor identity pi_(n+k)(free survivors of F_k at n) = pi~_n(F_k) / Z_(n+k).
E1.2: the landing law nu_n split into bulk (depth-(n-k+1) nodes outside F_k) and cone (inside F_k): exact M-weighted cone mass W,
    TV_3 of each part, the sharp cone bar eps*(bulk) = sup{W : every cone law keeps TV_3 < 1/18}, and the M-weighted mean pointwise
    landing TV (the triangle-inequality certificate).   usage: python3 -I e2_desert412.py > raw/E2.txt"""
import sys, json
sys.path.insert(0, '/mnt/project-files/key3ghost412/scripts'); sys.dont_write_bytecode = True
from fractions import Fraction as Fr
from lib412 import Tree, MAXN, KM, W
BARS = {'B32': Fr(1, 18), 'B52': Fr(1, 18), 'B32P': Fr(1, 12)}   # walshfive407 sharp 3-bit bars
BAR = None
def tv(v):
    s = sum(v); return sum(abs(Fr(x, 1) / s - Fr(1, 8)) for x in v) / 2 if s else None
def eps_star(bulk, BAR):
    """sharp: largest W such that for EVERY cone law gamma, TV((1-W) bulk + W gamma) < 1/18 (bulk normalized).
    worst gamma for subset S puts all mass in S: value (1-W) d_S + W (1 - |S|/8); need < 1/18 for all S."""
    s = sum(bulk); best = Fr(1)
    for S in range(1, 255):
        sz = bin(S).count('1'); d = sum(Fr(bulk[b], s) for b in range(8) if S >> b & 1) - Fr(sz, 8); top = 1 - Fr(sz, 8)
        if d >= BAR: return Fr(0)
        best = min(best, (BAR - d) / (top - d))
    return best
OUT = {}
for m in ('B32', 'B32P', 'B52'):
    T = Tree(m); O = OUT[m] = {'desert': {}, 'split': {}}
    Z = [sum(T.res(n, 1)) for n in range(MAXN + 1)]              # total tilted mass, scale 2^84
    # ---- E2: free-desert share and identities
    idfail = 0; idn = 0
    for n in range(MAXN):
        for k in range(2, KM + 1):
            for w in range(W):
                idn += 1; idfail += int(T.F[n][k][w]) != int(T.FC[n + 1][k - 1][w])
    print(f'[{m}] one-step free-child identity F[n][k][w] = FC[n+1][k-1][w]: {idn} integer identities, {idfail} failures')
    print(f'[{m}] pi_n(F_k) / 4^-k   (rows n, columns k = 1..8; uniform = 1)')
    for n in range(MAXN + 1):
        row = []
        for k in range(1, KM + 1):
            r = Fr(T.mass(T.F, n, k), Z[n]) * 4 ** k; row.append(r)
        g = [Fr(T.mass(T.G, n, k), Z[n]) for k in range(1, KM + 1)]
        O['desert'][n] = {'ratio': [str(x) for x in row], 'ghost_share': [str(x) for x in g]}
        if n % 2 == 0 or n >= 24:
            print(f'  n={n:2d} ' + ' '.join(f'{float(x):7.3f}' for x in row) + '   ghost-cyl share k=1..8: ' + ' '.join(f'{float(x):.4f}' for x in g))
    # survivor identity: unnormalized free survivors at n+k equal pi~_n(F_k); normalized boost = Z_n / Z_(n+k)
    print(f'[{m}] survivor boost Z_n/Z_(n+k) at n = 20 vs (32/27)^k:  ' + ' '.join(f'k={k}: {float(Fr(Z[20], Z[20 + k])):.4f}/{float(Fr(32, 27) ** k):.4f}' for k in range(1, 9)))
    # ---- E1.2: bulk / cone split of the landing law
    print(f'[{m}] bar {BARS[m]}; landing law split at landing depth n, k-step cone F_k at depth n-k+1:  W = M-weighted cone mass, TV3 all / bulk / cone, eps* (sharp cone bar given the bulk), mean pointwise TV, share of pointwise-bad mass')
    for k in range(1, KM + 1):
        for n in range(k - 1, MAXN + 1):
            mm = n - k + 1
            A = T.agg(T.AA, mm, k); Fv = T.agg(T.AF, mm, k); Bv = [a - f for a, f in zip(A, Fv)]
            Wc = Fr(sum(Fv), sum(A)); e = eps_star(Bv, BARS[m])
            mp = Fr(T.scal(T.SQ, mm, k), 16 * T.scal(T.SM, mm, k)); bad = Fr(T.scal(T.SMB, mm, k), T.scal(T.SM, mm, k))
            rec = dict(W=Wc, tv=tv(A), tv_bulk=tv(Bv), tv_cone=tv(Fv), eps=e, safe=Wc < e, bulk_ok=tv(Bv) < BARS[m], meanpt=mp, badshare=bad)
            O['split'].setdefault(k, {})[n] = {a: str(b) for a, b in rec.items()}
            if n >= 10 and (n % 3 == 1 or n >= 26):
                print(f'  k={k} n={n:2d}: W {float(Wc):.5f} (unif-equiv {float(Wc * 4 ** k):6.3f}x4^-k)  TV3 {float(rec["tv"]):.4f} bulk {float(rec["tv_bulk"]):.4f} cone {(float(rec["tv_cone"]) if rec["tv_cone"] is not None else float("nan")):.3f}'
                      f'  eps* {float(e):.5f} {"W<eps*" if rec["safe"] else "W>=eps*"}  meanpt {float(mp):.3f} bad {float(bad):.4f}')
json.dump(OUT, open('/mnt/project-files/key3ghost412/raw/E2.json', 'w'), indent=0, default=str)
