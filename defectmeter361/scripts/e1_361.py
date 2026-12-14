#!/usr/bin/env python3
"""Build 361 E1: defect profiles of deep phantoms.
(1) the integer records of Build 319 (B32 K = 44..49, B5 K = 26): relay length m, the real tube run from the depth-m shadow
    for H more steps, then a deep survivor point (exact rational), its D_t from t = 0 to the certified horizon;
(2) known record points xi***, xi**, xi_B5* from their published digits (sides certified against the digit error).
usage: e1_361.py H MARGIN"""
import sys, math
from fractions import Fraction as F
sys.path.insert(0, '/mnt/project-files/defectmeter361/scripts')
from lib361 import SYSD, y_relay, relay, Tube, tau_interval

def orbit(name, P, Q, T, err=F(0)):
    """exact orbit of xi = P/Q for t < T: returns sides, fracs (float), floor values mod q; stops when err can flip a side"""
    S = SYSD[name]; p, q = S['p'], S['q']; ga = S['ga']
    num, den = P, Q * q; e = err / q                      # x_0 = xi / q
    sides, fr = [], []
    for t in range(T):
        n, rem = divmod(num, den); f = F(rem, den)
        if e > 0:
            dist = min(f, 1 - f, abs(f - F(ga, p)), abs(f - F(ga + 1, p)))
            if dist <= e: break
        if F(ga, p) < f < F(ga + 1, p): sides.append(0); fr.append(float(f)); break   # died
        sides.append(-1 if f <= F(ga, p) else 1); fr.append(float(f))
        num *= p; den *= q; e = e * p / q
    return sides, fr

def defects(name, sides, fr, margin):
    S = SYSD[name]; r, h, q = float(S['r']), float(S['h']), S['q']
    T = len(sides); tau = [0.0] * (T + 1)
    for t in range(T - 1, -1, -1):
        tau[t] = r * (sides[t] * h + tau[t + 1])
    return [q * fr[t] - S['c'][sides[t]] - tau[t] for t in range(max(0, T - margin))]

def summarize(tag, name, D, m, out):
    S = SYSD[name]; W = float(S['W']); r = float(S['r'])
    nb = 8; bins = [0] * nb
    for d in D[m:]:
        k = int((d + W) / (2 * W) * nb); bins[min(max(k, 0), nb - 1)] += 1
    post = D[m + 1:] if len(D) > m + 1 else []
    near = min((abs(d - round(d)) for d in post), default=None)
    minabs = min((abs(d) for d in post), default=None)
    print(f"{tag}: certified D_t for t < {len(D)}; relay length m = {m}", file=out)
    if m > 0:
        ratio = [D[t] / D[0] / (1 / r) ** t for t in (0, m // 2, m - 1)] if D[0] != 0 else []
        print(f"   D_0 = {D[0]:+.6e}  (r^m = {r ** m:.3e}; D_0 / r^m = {D[0] / r ** m:+.6f});  D_t/((1/r)^t D_0) at t = 0, m/2, m-1: {[round(x, 9) for x in ratio]}", file=out)
        print(f"   D_(m-1) = {D[m - 1]:+.6f}, D_m = {D[m]:+.6f}, D_(m+1) = {D[m + 1]:+.6f}", file=out)
    else:
        print(f"   D_0 = {D[0]:+.6f}", file=out)
    print(f"   after the stop: min |D_t| = {minabs:.3e}, min distance of D_t to an integer = {near:.3e} over {len(post)} steps", file=out)
    print(f"   D histogram on (-W, W), 8 bins, t >= m: {bins}", file=out)
    return bins

def champions(H, margin, out):
    res = {}
    base = '/mnt/project-files/pingpongtree319/raw/'
    jobs = [(f'B32 K={K}', 'B32', base + f'tree_K{K}.txt', 8) for K in (44, 45, 46, 47, 48, 49)] + [('B5 K=26', 'B5', base + 'B5_K26.txt', 4)]
    for tag, name, path, b in jobs:
        S = SYSD[name]; q = S['q']; M = S['M']
        d = None
        for line in open(path):
            if line.startswith('deep w'): d = list(map(int, line.split()[4:]))
        X = sum(x * b ** i for i, x in enumerate(d))
        sig, zm = y_relay(name, X); m = len(sig)
        Tb = Tube(name, F(zm - M, q), F(zm + M, q)); ext = Tb.run(H)
        print(f"{tag}: X has {X.bit_length()} bits, relays m = {m} steps, stops at z_m = {zm % q} mod {q}; real tube from the depth-m shadow:"
              f" {'EXTINCT after ' + str(ext) + ' more steps' if ext is not None else 'ALIVE at +' + str(H) + ' with ' + str(len(Tb.P)) + ' pieces'}", file=out)
        if not Tb.P:
            Tb = Tube(name, F(zm - M, q), F(zm + M, q)); Tb.run(ext)      # the last survivors, one step before extinction
            print(f"   (using the last survivors at +{ext}: {len(Tb.P)} pieces)", file=out)
        picks = sorted(set([0, len(Tb.P) // 2, len(Tb.P) - 1]))
        for i in picks:
            a, bb, it, ln = Tb.P[i]
            xm = F(a + bb, 2 * Tb.den) * S['r'] ** Tb.t
            xi = q * xm * S['r'] ** m
            sides, fr = orbit(name, xi.numerator, xi.denominator, m + Tb.t + 1)
            mg = min(margin, max(40, Tb.t // 2))
            D = defects(name, sides, fr, mg)
            print(f'   (tail error on D_t at most {2 * float(M) * float(S["r"]) ** mg:.1e})', file=out)
            assert sides[:m] == sig
            res[(tag, i)] = summarize(f"  {tag} survivor piece {i}", name, D, m, out)
    return res

def records(margin, out, digits3=1200):
    res = {}
    s3 = open('/mnt/project-files/windowtube330/raw/E1_xi3_digits.txt').read().split('\n')[1].strip()[:digits3]
    pts = [('xi*** [122224,122225]', 'B32', s3),
           ('xi** [4171,4172]', 'B32', '4171.538312721420161872916201869507990457'),
           ('xi_B5* [108252,108253]', 'B5', '108252.642333682934135227927238155186822053825321102429383616707194')]
    for tag, name, s in pts:
        ip, fp = s.split('.'); k = len(fp); P = int(ip + fp); Q = 10 ** k
        sides, fr = orbit(name, P, Q, 10 ** 6, err=F(1, Q))
        D = defects(name, sides, fr, margin)
        res[tag] = summarize(f"{tag} ({k} decimals)", name, D, 0, out)
        res[tag + ' D'] = D
    return res

if __name__ == '__main__':
    H, margin = int(sys.argv[1]), int(sys.argv[2])
    out = sys.stdout
    champions(H, margin, out); records(margin, out)
