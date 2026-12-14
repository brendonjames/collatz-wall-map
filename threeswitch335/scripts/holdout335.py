#!/usr/bin/env python3
"""Build 335 P0.2: can the holdout point xi*** of the (4/9,5/9) tube be the real shadow of an integer relay?
Exact rational arithmetic on the 50-digit value of xi*** (Build 317, surviving mass width < 1e-85).

Defect coordinates for ANY real tube point x (x_t = (9/8)^t xi / 8):
  sigma_t = -1 if frac(x_t) in [0,4/9], +1 if in [5/9,1];  tau_t = sum_{s>=t} (8/9)^(s-t+1) sigma_s / 4;
  Z_t = 8 x_t - tau_t  (then Z_{t+1} = (9 Z_t + 2 sigma_t)/8 exactly, for every real x);
  D_t = Z_t - (8 floor(x_t) + 4 + 2 sigma_t).
x_t is the shadow of an integer relay start z_t = y_t + 7  <=>  D_t = 0  (and then D_s = 0 for all s >= t iff the relay never stops)."""
import sys, math
from fractions import Fraction as F
sys.path.insert(0, '/mnt/project-files/xray322'); sys.path.insert(0, '/mnt/project-files/threeswitch335/scripts')
import universal_seam as U
from bridge335 import shadow_interval, relay_z

XI3 = F('122224.9734776953839586361108610549969476968323289238')   # 52 significant digits, 317 E1_locate_t320k
ERR = F(1, 10 ** 46)                                               # |XI3 - xi***| < 1e-46 (317: span 4.8e-86 around these digits)

def itinerary(xi, err, T):
    """sides of xi for t < T, stopping when the error bar could flip a side or an integer part"""
    sig = []; fl = []; x = xi / 8; e = err / 8; r = F(9, 8)
    for t in range(T):
        n = math.floor(x); f = x - n
        safe = min(f, 1 - f, abs(f - F(4, 9)), abs(f - F(5, 9))) > e
        if not safe: break
        if F(4, 9) < f < F(5, 9): return sig, fl, 'DIED'
        sig.append(-1 if f <= F(4, 9) else 1); fl.append(n)
        x *= r; e *= r
    return sig, fl, 'ok'

def main():
    out = []; P = out.append
    sig, fl, st = itinerary(XI3, ERR, 3000)
    T = len(sig)
    P(f"xi*** = {XI3} (+- 1e-46): itinerary certified for the first {T} steps ({st})")
    P(f"  first 60 letters: {''.join('L' if s < 0 else 'l' for s in sig[:60])}")
    P(f"  L fraction over {T} steps: {sig.count(-1) / T:.4f}")
    # tau_0 to error 2 (8/9)^T
    tau0 = sum(F(8, 9) ** (s + 1) * sig[s] for s in range(T)) / 4
    terr = 2 * F(8, 9) ** T
    Z0 = XI3 - tau0
    D0 = Z0 - (8 * math.floor(XI3 / 8) + 4 + 2 * sig[0])
    P(f"  tau_0 = {float(tau0):.15f} (+- {float(terr):.1e});  Z_0 = xi - tau_0 = {float(Z0):.15f};  D_0 = {float(D0):+.15f}")
    P(f"  => xi*** is the shadow of an integer relay start z_0 iff D_0 = 0.  |D_0| = {float(abs(D0)):.6f} >> error {float(terr + ERR):.1e}: NOT a shadow at t = 0.")
    # the only integer candidates: y0 + 5 < xi < y0 + 9 and y0 = 3, 7 mod 8
    cands = [y for y in range(math.floor(XI3) - 9, math.floor(XI3) - 3) if XI3 - 9 < y < XI3 - 5]
    P(f"  integers y0 with xi*** in (y0+5, y0+9): {cands}; letter-legal (y0 = 3, 7 mod 8): {[y for y in cands if y % 8 in (3, 7)]}")
    for y in cands:
        n, w = U.relay32(y)
        if n == 0: P(f"    y0 = {y}: y0 mod 8 = {y % 8}: no relay step at all"); continue
        s2, _ = relay_z('B32', y + 7, 100)
        lo, hi = shadow_interval('B32', y + 7, s2)
        agree = 0
        while agree < min(len(s2), T) and s2[agree] == sig[agree]: agree += 1
        P(f"    y0 = {y}: relay {n} steps, word {w}; depth-{n} shadow interval [{float(lo):.6f}, {float(hi):.6f}] contains xi***: {lo <= XI3 <= hi}; words agree for {agree} steps")
    # the defect trajectory D_t for t <= T - 400 (tau_t known to 2(8/9)^400 ~ 7e-21)
    Ts = T - 400; Ds = []
    tau = [F(0)] * (T + 1)
    for t in range(T - 1, -1, -1): tau[t] = F(8, 9) * (F(sig[t], 4) + tau[t + 1])
    x = XI3 / 8
    for t in range(Ts):
        Z = 8 * x - tau[t]; D = Z - (8 * fl[t] + 4 + 2 * sig[t]); Ds.append(D)
        x *= F(9, 8)
    # exact recursion check D_{t+1} - (9/8) D_t in Z
    kicks = [Ds[t + 1] - F(9, 8) * Ds[t] for t in range(Ts - 1)]
    kint = all(abs(k - round(k)) < F(1, 10 ** 15) for k in kicks)
    kv = sorted(set(int(round(k)) for k in kicks))
    nearint = min(abs(D - round(D)) for D in Ds)
    P(f"\n  defect trajectory D_t, t < {Ts}: range [{float(min(Ds)):+.4f}, {float(max(Ds)):+.4f}] (bound +-32/9 = 3.5556)")
    P(f"  D_(t+1) - (9/8) D_t is an integer at every step: {kint}; kicks used: {kv}")
    P(f"  closest approach of D_t to an integer: {float(nearint):.3e}  (0 would mean x_t is an integer-relay shadow)")
    hist = [0] * 8
    for D in Ds: hist[min(7, int((D + F(32, 9)) / F(64, 9) * 8))] += 1
    P(f"  D_t histogram over 8 equal bins of [-32/9, 32/9]: {hist}")
    # 319's 227-bit champion
    X = 111209884854704220039493423012636946298849383006247334200693383927547
    n, w = U.relay32(X)
    s2, _ = relay_z('B32', X + 7, 200)
    lo, hi = shadow_interval('B32', X + 7, s2)
    P(f"\n319 champion X (227 bits): relay {n} steps; depth-{n} shadow interval width {float(hi - lo):.3e} in xi")
    print("\n".join(out))
    return lo, hi, n

if __name__ == '__main__':
    main()
