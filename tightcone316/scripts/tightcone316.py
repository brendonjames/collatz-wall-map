"""Build 316 companion: P0 slope / gap checks and the E1.2 saddle.
usage: python3 -I tightcone316.py P0|SADDLE|GROWTH file"""
import sys
from fractions import Fraction as F
import mpmath as mp
mp.mp.dps = 60
L3 = mp.log(3, 2)

def p0():
    Y0 = 2**32
    rat = {'H': F(1, 2), 'S': F(3*Y0+1, 4*Y0), 'L': F(9*Y0+5, 8*Y0), "L'": F(9*Y0+9, 8*Y0)}
    pure = {'H': F(1, 2), 'S': F(3, 4), 'L': F(9, 8), "L'": F(9, 8)}
    print('P0.1 exact worst-case ratios at y >= Y0 = 2^32 (each ratio (p y + c)/(2^k y) decreases in y, so y = Y0 is the max)')
    dmax = 0
    for k, r in rat.items():
        s = mp.log(mp.mpf(r.numerator)/r.denominator, 2)
        d = s - mp.log(mp.mpf(pure[k].numerator)/pure[k].denominator, 2)
        dmax = max(dmax, d)
        for sc in (44, 48):
            v = s * 2**sc
            fl = int(mp.floor(v)); frac = v - fl
            print(f'  {k:2s} ratio {r}  slope {mp.nstr(s, 16)}  scale 2^{sc}: floor {fl} ceil {fl+1} (fractional part {mp.nstr(frac, 6)}, so no rounding tie)')
        print(f'      excess over pure slope: {mp.nstr(d, 6)}')
    print(f'  max per-step excess delta = {mp.nstr(dmax, 8)}')
    # P0.2: pure cone gap. A node with K bits and U threes: pure sum = U log2 3 - K.
    # E_{2^32} \ E_inf needs some prefix with pure sum in [-K*delta, 0)  (K >= depth since each letter eats >= 1 bit).
    print('P0.2 one-sided gap  g(K) = K - floor(K / log2 3) log2 3  (how close 3^U can come to 2^K from below)')
    best = mp.inf; first_fail = None; rec = []
    for K in range(1, 30001):
        U = int(mp.floor(K / L3)) if K < 2000 else int(K / float(L3))
        while (U + 1) * L3 < K: U += 1
        while U * L3 >= K: U -= 1
        g = K - U * L3
        if g < best:
            best = g; rec.append((K, U, g))
        if first_fail is None and g <= K * dmax:
            first_fail = (K, U, g)
    for K, U, g in rec:
        print(f'  record K={K:6d} U={U:6d}  g={mp.nstr(g, 8)}  1-3^U/2^K={mp.nstr(1-mp.mpf(2)**(-g), 8)}  K*delta={mp.nstr(K*dmax, 4)}  margin x{mp.nstr(g/(K*dmax), 4)}')
    print('  first K <= 30000 with g(K) <= K*delta:', first_fail)
    print('  => for every node with at most', (first_fail[0]-1) if first_fail else 30000, 'consumed bits the 2^32 cone and the pure cone 3^U >= 2^K agree (every prefix).')

def Psi(x, th):
    return (1+x)/2*mp.power(2, -th) + (1+x)**2/4*mp.power(mp.mpf(3)/4, th) + (1+x)**3/4*mp.power(mp.mpf(9)/8, th)

def G(x):
    th = mp.findroot(lambda t: mp.diff(lambda u: Psi(x, u), t), 3.0)
    return Psi(x, th), th

def saddle():
    xs = mp.findroot(lambda x: G(x)[0] - 1, 0.29)
    g, th = G(xs)
    print('E1.2 saddle: min_theta Psi(x*, theta) = 1')
    print(f'  x*       = {mp.nstr(xs, 15)}')
    print(f'  theta*   = {mp.nstr(th, 15)}')
    print(f'  gamma*=1/x* = {mp.nstr(1/xs, 15)}   (tree growth per unit weight)')
    # tilted drift at the saddle must be ~0 and the depth-per-weight of the dominant nodes:
    def logG(x): return mp.log(G(x)[0])
    # dominant depth per weight for |E_<=K|: nodes of weight ~K concentrate at depth m ~ K / (x d log G/dx)^{-1}...
    dl = mp.diff(logG, xs)
    print(f'  d log G/dx at x* = {mp.nstr(dl, 12)};  typical weight per step of the counted nodes c_typ = x* G\'/G = {mp.nstr(xs*dl, 12)}  -> typical depth/weight {mp.nstr(1/(xs*dl), 10)}')
    # c_e*: minimal weight per step at depth m (first moment): f(c) = min_x [log G(x) - c log x] = 0
    def eq(x):
        return logG(x) - x*mp.diff(logG, x)*mp.log(x)
    xe = mp.findroot(eq, 0.05)
    ce = xe*mp.diff(logG, xe)
    print(f'  c_e* (first-moment min weight per step): x_e = {mp.nstr(xe, 12)}, theta_e = {mp.nstr(G(xe)[1], 12)}, c_e* = {mp.nstr(ce, 12)}  -> Emax(K) ~ K / c_e* = {mp.nstr(1/ce, 10)} K')
    # x = 1 check against 4*phi
    print('  x = 1 sanity: Psi(1, theta) = 2^-theta + (3/4)^theta + 2 (9/8)^theta;  min =', mp.nstr(G(mp.mpf(1))[0], 12), 'at theta', mp.nstr(G(mp.mpf(1))[1], 10))
    # same saddle at Y0 = 64 slopes (Build 303) for comparison
    s64 = [mp.mpf(-1), mp.log((64*3+1)/mp.mpf(256), 2), mp.log((64*9+5)/mp.mpf(512), 2), mp.log((64*9+9)/mp.mpf(512), 2)]
    def P64(x, t): return (1+x)/2*mp.power(2, t*s64[0]) + (1+x)**2/4*mp.power(2, t*s64[1]) + (1+x)**3/8*(mp.power(2, t*s64[2]) + mp.power(2, t*s64[3]))
    def G64(x):
        t = mp.findroot(lambda u: mp.diff(lambda v: P64(x, v), u), 3.0); return P64(x, t), t
    x64 = mp.findroot(lambda x: G64(x)[0] - 1, 0.28)
    print(f'  same saddle with Build 303 Y0 = 64 slopes: x* = {mp.nstr(x64, 12)}, 1/x* = {mp.nstr(1/x64, 12)}, theta* = {mp.nstr(G64(x64)[1], 10)}')
    lg = lambda x: mp.log(G64(x)[0])
    xe64 = mp.findroot(lambda x: lg(x) - x*mp.diff(lg, x)*mp.log(x), 0.05)
    print(f'  Y0 = 64: c_e* = {mp.nstr(xe64*mp.diff(lg, xe64), 12)}')

def growth(fn):
    W = [l.split() for l in open(fn) if l.startswith('W ')]
    cum = [int(w[3]) for w in W]; em = [int(w[4]) for w in W]
    for k in range(1, len(cum)):
        print(f'  K={k:2d}  |E<=K|={cum[k]:>14d}  ratio {cum[k]/cum[k-1]:.5f}  Emax={em[k]:3d}  K/Emax={k/em[k] if em[k] else 0:.4f}')

if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'P0': p0()
    elif m == 'SADDLE': saddle()
    elif m == 'GROWTH': growth(sys.argv[2])
