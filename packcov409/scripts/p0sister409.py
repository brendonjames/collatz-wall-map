"""P0.1 (Build 409): exact shared-digit covariance of a freshly split sister pair.
Tube (p, q, a): x -> (p/q) x, gaps (k + a/p, k + (a+1)/p).  A parent cut by the gap at integer m leaves sisters
  L = [m + a/p - lL, m + a/p],  R = [m + (a+1)/p, m + (a+1)/p + lR].
The family's shared digit is m itself: k steps later everything depends on m mod q^k only (the integer part of p^j x / q^j
reads m's low digits), so the exact shared-shift law is m uniform on {0, .., q^k - 1}.  Each sister's descendants are evolved
EXACTLY (Fractions: stretch, cut against the open gaps, keep closed survivors) and S = total surviving width after k steps
(its mean over m is near, not equal to, the width: lattice phases).  Reported: Cov_m(S_L, S_R), Var, correlation, for the heavy atoms and over a grid."""
from fractions import Fraction as F
import itertools, sys
def step(ivs, p, q, a):
    lam = F(p, q); out = []
    for lo, hi in ivs:
        lo, hi = lo * lam, hi * lam
        k = (lo.numerator // lo.denominator) - 1
        cur = lo
        while k <= hi:                                   # remove (k + a/p, k + (a+1)/p)
            g0, g1 = k + F(a, p), k + F(a + 1, p)
            if g1 <= cur or g0 >= hi: k += 1; continue
            if g0 >= cur: out.append((cur, g0))          # closed survivor [cur, g0] (degenerate kept)
            cur = max(cur, g1); k += 1
        if cur <= hi: out.append((cur, hi))
    return out
def width(ivs): return sum(h - l for l, h in ivs)
def pair_stats(p, q, a, lL, lR, k):
    SL, SR = [], []
    for m in range(q ** k):
        L = [(m + F(a, p) - lL, m + F(a, p))]; R = [(m + F(a + 1, p), m + F(a + 1, p) + lR)]
        for _ in range(k): L = step(L, p, q, a); R = step(R, p, q, a)
        SL.append(width(L)); SR.append(width(R))
    n = len(SL); mL = sum(SL) / n; mR = sum(SR) / n
    cov = sum((x - mL) * (y - mR) for x, y in zip(SL, SR)) / n
    vL = sum((x - mL) ** 2 for x in SL) / n; vR = sum((y - mR) ** 2 for y in SR) / n
    return mL, mR, cov, vL, vR
out = []
def say(s): print(s, flush=True); out.append(s)
for name, p, q, a, atoms in [('B32', 9, 8, 4, [F(5, 72), F(7, 36), F(5, 64), F(1, 8), F(1, 4)]), ('B5', 5, 4, 2, [F(3, 20), F(3, 16), F(7, 80), F(2, 5), F(1, 4)])]:
    say(f'== {name} (p, q, a) = ({p}, {q}, {a}); sisters flank a gap of width 1/p; one step later the gap between them is exactly 1/q')
    for k in (1, 2):
        say(f' k = {k} step(s), shared digit = m mod {q}^{k}:')
        for lL, lR in itertools.combinations_with_replacement(atoms, 2):
            mL, mR, cov, vL, vR = pair_stats(p, q, a, lL, lR, k)
            pass  # lattice phases: the mean over m is not exactly the width (fresh-edge dead zone), so no martingale assert here
            corr = float(cov) / (float(vL * vR) ** 0.5) if vL and vR else float('nan')
            say(f'   lL {str(lL):>6} lR {str(lR):>6}: Cov = {str(cov):>22} = {float(cov):+.3e}  corr {corr:+.3f}   (shared/indep variance factor for the pair: {float((vL + vR + 2 * cov) / (vL + vR)) if vL + vR else float("nan"):.3f})')
    # grid: all pairs of lengths j/(2pq) up to (1 - 1/p)/lambda... keep stretched pair inside one period
    for k in (1, 2):
        N = 2 * p * q if k == 1 else p * q // 2
        neg = tot = 0; sc = sv = 0; cmin = None
        lens = [F(j, N) for j in range(1, N) if F(p, q) * F(j, N) <= 1 - F(1, p)]
        for lL in lens:
            for lR in lens:
                if F(p, q) * (lL + lR) + F(1, q) > 1: continue   # the stretched pair plus the inner 1/q gap fits in one period
                mL, mR, cov, vL, vR = pair_stats(p, q, a, lL, lR, k)
                tot += 1; neg += cov < 0; sc += cov; sv += vL + vR
                if cmin is None or cov < cmin: cmin = cov
        say(f' grid k = {k}: {tot} length pairs (lengths j/{N}, stretched pair + inner gap within one period): Cov < 0 in {neg} ({100 * neg / tot:.1f}%), '
            f'min Cov {float(cmin):+.3e}, pooled pair factor (Var_L + Var_R + 2 Cov)/(Var_L + Var_R) = {float((sv + 2 * sc) / sv):.4f}')
open('/mnt/project-files/packcov409/raw/P0_sister_cov.txt', 'w').write('\n'.join(out) + '\n')
