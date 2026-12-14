"""defect376.py: Build 335's integrality defect D_0 for a tube point known to many digits.
For x_t = (9/8)^t xi/8:  sigma_t = -1 if frac(x_t) <= 4/9, +1 if >= 5/9;  tau_0 = sum_s (8/9)^(s+1) sigma_s / 4;
Z_0 = xi - tau_0;  D_0 = Z_0 - (8 floor(x_0) + 4 + 2 sigma_0).   x_0 is the real shadow of an integer relay start iff D_0 = 0.
The itinerary is certified step by step against the digit error (a step is used only if the error bar cannot flip a side or
an integer part); tau_0 then carries an error 2(8/9)^T.  Also reports min_t dist(D_t, Z) for t <= T - 400.
usage: defect376.py <xi decimal string> <number of trusted digits after the point> [T]"""
import sys, math
from fractions import Fraction as F
def run(xs, nd, T=3000):
    XI = F(xs); ERR = F(1, 10 ** nd)
    sig = []; fl = []; x = XI / 8; e = ERR / 8; r = F(9, 8)
    for t in range(T):
        n = math.floor(x); f = x - n
        if not min(f, 1 - f, abs(f - F(4, 9)), abs(f - F(5, 9))) > e: break
        if F(4, 9) < f < F(5, 9): return 'DIED at t=%d' % t
        sig.append(-1 if f <= F(4, 9) else 1); fl.append(n); x *= r; e *= r
    T = len(sig)
    tau = [F(0)] * (T + 1)
    for t in range(T - 1, -1, -1): tau[t] = F(8, 9) * (F(sig[t], 4) + tau[t + 1])
    D0 = XI - tau[0] - (8 * fl[0] + 4 + 2 * sig[0])
    # D_t along the orbit (tau_t accurate to 2(8/9)^(T-t))
    x = XI / 8; mind = None; tmin = None
    for t in range(max(0, T - 400)):
        D = 8 * x - tau[t] - (8 * fl[t] + 4 + 2 * sig[t]); d = abs(D - round(D))
        if mind is None or d < mind: mind, tmin = d, t
        x *= r
    return T, D0, 2 * F(8, 9) ** T + ERR, mind, tmin, sig.count(-1) / T
if __name__ == '__main__':
    xs, nd = sys.argv[1], int(sys.argv[2]); T = int(sys.argv[3]) if len(sys.argv) > 3 else 3000
    res = run(xs, nd, T)
    if isinstance(res, str): print(res); sys.exit()
    T, D0, err, mind, tmin, Lf = res
    print('xi = %s... (%d trusted digits): itinerary certified for %d steps, L fraction %.4f' % (xs[:40], nd, T, Lf))
    print('D_0 = %+.15f  (error < %.1e)  -> %s' % (float(D0), float(err), 'NOT an integer shadow (phantom)' if abs(D0) > err else 'consistent with 0'))
    print('min over t < %d of dist(D_t, integer) = %.3e at t = %d' % (T - 400, float(mind), tmin))
