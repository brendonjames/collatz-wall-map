"""Build 283 E1: low-term {2,3} equations of large height (greedy two-base cascades), the counting heuristic,
and the conditional weight-floor table."""
import sys, os, math, time
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
out = []
def log(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)
L3 = math.log2(3)

def nearest23(R, forbid_pure3=None):
    """the {2,3}-integer 2^u 3^v closest to R > 0 (exact), optionally forbidding u = 0 (used on the first step)"""
    best = None; bl = R.bit_length()
    for u in range(0, bl + 2):
        if forbid_pure3 is not None and u == 0: continue
        rest = R >> u if u else R
        if rest == 0: v0 = 0
        else: v0 = max(0, int((R.bit_length() - u) / L3) - 1)
        for v in range(max(0, v0 - 1), v0 + 4):
            t = (1 << u) * 3**v
            dd = abs(R - t)
            if best is None or dd < best[0]: best = (dd, u, v, t)
    return best

def cascade(N, maxterms=2000):
    """greedy signed cascade for X = 3^N: X = sum s_i 2^(u_i) 3^(v_i); first term may not be 3^N itself"""
    X = 3**N; R = X; terms = []
    first = True
    while R != 0 and len(terms) < maxterms:
        sgn = 1 if R > 0 else -1
        dd, u, v, t = nearest23(abs(R), forbid_pure3=True if first else None)
        first = False
        terms.append((sgn, u, v)); R -= sgn * t
    assert R == 0
    # exact identity
    assert sum(s * (1 << u) * 3**v for s, u, v in terms) == X
    vals = [(1 << u) * 3**v for s, u, v in terms]
    # super-increasing (each term exceeds the sum of all later ones) => no vanishing signed subsum
    sup = all(vals[i] > sum(vals[i+1:]) for i in range(len(vals)))
    g = 3**N
    for x in vals: g = gcd(g, x)
    H = max(max(u, v) for s, u, v in terms + [(1, 0, N)])
    return len(terms), sup, g, H, terms

log('# E1.0 low-term two-base identities of large height: 3^N = sum of w signed terms 2^u 3^v (greedy cascade)')
log('  Each term is the {2,3}-integer nearest the current remainder; the first may not be 3^N itself.')
log('  If the terms are super-increasing (each beats the sum of all later ones), no signed subsum vanishes,')
log('  and the (w+1)-term equation 3^N - sum = 0 is non-degenerate (same 4-line argument as P0.2).')
rows = []
for N in [20, 50, 100, 200, 400, 800, 1600, 3200]:  # 3200 takes ~20 s
    t = time.time()
    w, sup, g, H, terms = cascade(N)
    g3 = 0; gg = g
    while gg % 3 == 0: gg //= 3; g3 += 1
    rows.append((N, w, sup, g, H))
    log(f'  N={N:5d}: w = {w:4d} terms, super-increasing {sup}, common factor 3^{g3}*2^0, height {H} (after removing it: {H - g3}), N/w = {N/w:.2f}, N/(w log2 w) = {N/(w*math.log2(w)):.3f}   [{time.time()-t:.1f}s]')
w, sup, g, H, terms = cascade(20)
log(f'  example N=20: 3^20 = ' + ' '.join(('+' if s > 0 else '-') + f'2^{u}3^{v}' for s, u, v in terms))
log('  -> heights grow faster than linearly in the number of terms (N/w climbs with N). Each identity is exact (COMPUTER-ASSISTED).')
log('  Any oracle bound "height <= Phi(w)" for general non-degenerate {2,3} equations must satisfy Phi(w) >= N at each of these w.')
for (N, w_, sup, g, H) in rows:
    log(f'    w = {w_+1:4d} terms total: Phi(w) >= {N}  (= {N/(w_+1):.2f} w)')

log('# E1.1 counting heuristic for the true height scale (HEURISTIC)')
log('  (w+1)-term signed equations with exponents <= n: about (2 n^2)^w choices; the total is an integer of size ~6^n,')
log('  so a "random" choice vanishes with chance ~6^-n. Expected solutions at height n: (2n^2)^w 6^-n -> heights up to n ~ 2 w log2 n / log2 6.')
for w_ in [10, 100, 1000, 10**4]:
    n = 10.0
    for _ in range(100): n = (w_ * math.log2(2 * n * n)) / math.log2(6)
    log(f'    w={w_:6d}: heuristic height scale n* ~ {n:,.0f}  ({n/w_:.1f} w)')
log('  So heuristic and greedy both say: heights ~ w log w. Not exponential, not linear.')

log('# E1.2 conditional weight floors from an oracle ES(Phi): wt3(2^n) >= least even w with Phi(w) >= n')
def inv(phi_log2, log2n):
    """least w (returned as log2 w, a float) with log2 Phi(w) >= log2 n; bisection on x = log2 w"""
    lo, hi = 1.0, 1.0
    while phi_log2(2.0**hi if hi < 1000 else hi, hi) < log2n: hi *= 2
    for _ in range(200):
        m = (lo + hi) / 2
        if phi_log2(None, m) >= log2n: hi = m
        else: lo = m
    return hi
W = lambda x: 2.0**x if x < 1000 else float('inf')
cases = {'S1 double-exp 2^(2^(2w))': lambda w, x: 2.0**(2*W(x)) if x < 9 else float('inf'),
         'S2a 2^(w^2)': lambda w, x: W(x)**2, 'S2b 2^w': lambda w, x: W(x),
         'S3 polynomial w^3': lambda w, x: 3*x, 'w log2 w (heuristic truth)': lambda w, x: x + math.log2(max(x, 1e-9)),
         'linear 1.585 w (what #406 needs)': lambda w, x: math.log2(1.585) + x}
for nm, f in cases.items():
    vals = []
    for log2n in [6*math.log2(10), 100*math.log2(10), 1e6*math.log2(10)]:
        vals.append(inv(f, log2n))
    fmt = lambda x: f'{math.ceil(2**x):,}' if x < 40 else f'~10^{x*math.log10(2):.1f}'
    log(f'  {nm:34s}: floor at n = 10^6: {fmt(vals[0]):>12}   n = 10^100: {fmt(vals[1]):>12}   n = 10^(10^6): {fmt(vals[2])}')
log('  #406 needs the floor to pass 0.6309 n + 1 (every possible weight). Only a Phi below ~1.585 w does that,')
log('  and the cascades above show Phi(w) >= N with N/w already > 1.585 at every tested size: no general oracle can supply it.')
open(os.path.join(os.path.dirname(__file__), '..', 'raw', 'E1.txt'), 'w').write('\n'.join(out) + '\n')
