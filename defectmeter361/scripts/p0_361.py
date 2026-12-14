#!/usr/bin/env python3
"""Build 361 P0.1: the defect at the step where an integer relay stops.
(a) exact envelope of D_m for each stopping residue rho = z_m mod q and each real side s_m (interval algebra);
(b) census over every relaying integer y0 < YMAX: run the real tube from the depth-m shadow (at step m) for H more cuts;
    per surviving piece, exact intervals for D_m and Delta = Z_m - z_m (so D_0 = r^m Delta, D_t = r^(m-t) Delta for t < m);
(c) direct check of D_t = r^(m-t) Delta on sample points, computed from scratch from the point's own orbit.
usage: p0_361.py NAME YMAX H NCHECK"""
import sys, math
from fractions import Fraction as F
sys.path.insert(0, '/mnt/project-files/defectmeter361/scripts')
from lib361 import SYSD, y_relay, relay, Tube, bits_to_sig, tau_interval, tau_series

name, YMAX, H, NCHECK = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
S = SYSD[name]; p, q, M, W, r = S['p'], S['q'], S['M'], S['W'], S['r']
stops = [x for x in range(q) if x not in S['inv']]
print(f"== {name}: p/q = {p}/{q}, |tau| <= {M}, |D| < {W}, letters {S['c']}, stopping residues {stops}")

# (a) envelope.  At step m: q x_m = z_m + u, u in [-M, M]; side s: q*frac in [0, W] (s=-1) or [q-W, q] (s=+1);
#     tau_m in T_s = r*(s h + [-M, M]); D_m = q frac - c_s - tau_m;  Delta = u - tau_m;  r_int = q n_m + c_s - z_m.
print("(a) exact envelope of D_m and Delta at the stopping step, by residue and side")
for rho in stops:
    for s in (-1, 1):
        Tlo, Thi = r * (s * S['h'] - M), r * (s * S['h'] + M)
        side = (F(0), W) if s < 0 else (q - W, F(q))
        # u range: rho + u (mod q) must hit the side; scan the two candidate unit offsets
        pieces = []
        for k in (-1, 0, 1):
            lo, hi = max(F(rho) - M, side[0] + k * q), min(F(rho) + M, side[1] + k * q)
            if lo <= hi: pieces.append((lo - k * q, hi - k * q, k))   # q frac range, and unit offset k
        for flo, fhi, k in pieces:
            Dlo, Dhi = flo - S['c'][s] - Thi, fhi - S['c'][s] - Tlo
            rint = S['c'][s] - rho + k * q          # Z_m = z_m + Delta, legal integer z' = q n_m + c_s = z_m + rint
            ulo, uhi = flo + k * q - rho, fhi + k * q - rho
            print(f"  rho {rho} side {s:+d}: q*frac in [{float(flo):.4f}, {float(fhi):.4f}], D_m in [{float(Dlo):+.4f}, {float(Dhi):+.4f}]"
                  f" (0 inside: {Dlo <= 0 <= Dhi}), legal integer z' = z_m {rint:+d}, Delta in [{float(ulo - Thi):+.4f}, {float(uhi - Tlo):+.4f}]"
                  f" (0 inside: {ulo - Thi <= 0 <= uhi - Tlo})")

# (b) census
agg = {}; nint = 0; maxm = 0
for y in range(1, YMAX):
    sig, zm = y_relay(name, y)
    m = len(sig)
    if m == 0: continue
    nint += 1; maxm = max(maxm, m)
    rho = zm % q
    T = Tube(name, F(zm - M, q), F(zm + M, q))
    T.run(H)
    A = agg.setdefault(rho, dict(n=0, alive=0, pieces=0, Dlo=None, Dhi=None, zeroD=0, minabsD=None, zeroDelta=0, minabsDelta=None, ints_zeroD=0, rset=set()))
    A['n'] += 1
    if not T.P: continue
    A['alive'] += 1; hadz = False
    fac = r ** (T.t)
    for a, b, it, ln in T.P:
        xs_lo, xs_hi = F(a, T.den) * fac, F(b, T.den) * fac          # x_m interval of this piece
        sg = bits_to_sig(it, ln); s0 = sg[0]
        tlo, thi = tau_interval(name, sg)
        n = math.floor(xs_lo) if s0 < 0 else math.ceil(xs_hi) - 1   # a point at an integer belongs to both neighbouring cells
        Dlo = q * (xs_lo - n) - S['c'][s0] - thi; Dhi = q * (xs_hi - n) - S['c'][s0] - tlo
        Elo = q * xs_lo - zm - thi; Ehi = q * xs_hi - zm - tlo
        A['pieces'] += 1
        A['Dlo'] = Dlo if A['Dlo'] is None else min(A['Dlo'], Dlo); A['Dhi'] = Dhi if A['Dhi'] is None else max(A['Dhi'], Dhi)
        A['rset'].add(q * n + S['c'][s0] - zm)
        dD = F(0) if Dlo <= 0 <= Dhi else min(abs(Dlo), abs(Dhi))
        dE = F(0) if Elo <= 0 <= Ehi else min(abs(Elo), abs(Ehi))
        if dD == 0: A['zeroD'] += 1; hadz = True
        if dE == 0: A['zeroDelta'] += 1
        A['minabsD'] = dD if A['minabsD'] is None else min(A['minabsD'], dD)
        A['minabsDelta'] = dE if A['minabsDelta'] is None else min(A['minabsDelta'], dE)
    if hadz: A['ints_zeroD'] += 1
print(f"(b) census: {nint} relaying integers y0 < {YMAX} (max relay length {maxm}); real tube run H = {H} cuts from the stopping step")
for rho in sorted(agg):
    A = agg[rho]
    print(f"  rho {rho}: integers {A['n']}, alive after H {A['alive']}, pieces {A['pieces']}; D_m range [{float(A['Dlo'] or 0):+.4f}, {float(A['Dhi'] or 0):+.4f}];"
          f" pieces with 0 in D_m-interval {A['zeroD']} (integers with a handoff piece {A['ints_zeroD']}); min|D_m| {float(A['minabsD'] or 0):.3e};"
          f" pieces with 0 in Delta-interval {A['zeroDelta']}, min|Delta| {float(A['minabsDelta'] or 0):.3e}; legal offsets z'-z_m seen {sorted(A['rset'])}")

# (c) direct check of D_t = r^(m-t) Delta on sample survivors, from scratch
print(f"(c) direct check on {NCHECK} sample survivors (point = midpoint of a surviving piece, sides from its own exact orbit)")
bad = 0; done = 0; y = 1
while done < NCHECK and y < YMAX:
    sig, zm = y_relay(name, y); m = len(sig); z0 = y + S['mid']; y += 1
    if m < 2: continue
    lo, hi = tau_interval(name, sig)
    T = Tube(name, (z0 + lo) / q, (z0 + hi) / q)
    if T.run(m + 30) is not None or not T.P: continue
    a, b, it, ln = T.P[0]; xT = F(a + b, 2 * T.den)
    x0 = xT * r ** T.t; xs = [x0 * (1 / r) ** t for t in range(T.t + 1)]
    sides = []
    for x in xs:
        f = x - math.floor(x)
        sides.append(-1 if f <= S['ga'] * F(1, p) else 1)
    tau = tau_series(name, sides)
    Ds = [q * xs[t] - tau[t] - (q * math.floor(xs[t]) + S['c'][sides[t]]) for t in range(m + 1)]
    Delta = q * xs[m] - tau[m] - (relay(name, z0, m)[1])
    err = r ** (T.t + 1 - m) * M * 2
    ok = sides[:m] == sig and all(abs(Ds[t] - r ** (m - t) * Delta) <= err for t in range(m)) and abs(Ds[m] - Delta + (q * math.floor(xs[m]) + S['c'][sides[m]] - relay(name, z0, m)[1])) <= err
    bad += (not ok); done += 1
print(f"  checked {done} points: identity D_t = r^(m-t) Delta (t < m) and D_m = Delta - (z' - z_m) failed on {bad}")
