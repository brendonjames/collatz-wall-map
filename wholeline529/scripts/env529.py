"""Build 529: a whole-period upper envelope for the ridge R_d, glued to 488's certified window function g.
Setting (488): R_0 = 1, R_d(y) = a(y) R_(d-1)(y/3) + b(y) R_(d-1)((y-2)/3), a = |2cos(pi y/3)|, b = |2cos(pi (y-2)/3)|, period 3^d.
Envelope: G on the circle y mod P = 3^k.  For y mod P, the images y/3 and (y-2)/3 are known mod P/3 only: the top trit is unknown,
so the envelope step takes the max over the three translates t * 3^(k-1), t = 0, 1, 2:
   (U G)(y) = a(y) max_t G(y/3 + t 3^(k-1)) + b(y) max_t G((y-2)/3 + t 3^(k-1)).
If U G <= lam G everywhere and R_d1 <= beta G everywhere (G extended periodically), then R_d <= beta lam^(d-d1) G for all d >= d1
(induction: R_d(y) = a R_(d-1)(y/3) + b R_(d-1)((y-2)/3) and y/3 mod P is one of the three translates).
Window [-1, 0] (mod P): G = g there (488's K = 128,000 piecewise-linear eigenvector, L g <= lam_+ g certified).  Off the window:
G is piecewise constant on NOFF cells per unit, built by value iteration G_off <- max(seed, U G / lam_+).
Checks (all cell-rigorous, outward-rounded cos bounds):
  (A) on window cells the translates t = 1, 2 never beat the window image: max over the translate cells of G <= min of g on the image;
      then U G = L g <= lam_+ g on the window (488's certificate);
  (B) on every off-window cell, U G <= lam_+ G;
  (C) seed: R_d1 <= beta G on the whole period, with R_d1 bounded by interval path products on cells.
usage: env529.py k NOFF d1 OUT.txt OUT.json"""
import sys, json, math, time
import numpy as np
k, NOFF, d1 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); P = 3 ** k
out = []; say = lambda s: (print(s, flush=True), out.append(s))
T0 = time.time()
# ---- 488's window eigenvector and its certificate (recomputed, identical recipe)
K = 128000
x = np.linspace(-1, 0, K + 1); A = np.abs(2 * np.cos(np.pi * x / 3)); B = np.abs(2 * np.cos(np.pi * (x - 2) / 3)); g = np.ones_like(x)
for it in range(400):
    Lg = A * np.interp(x / 3, x, g) + B * np.interp((x - 2) / 3, x, g); lam = Lg.max() / g.max(); g2 = Lg / Lg.max()
    if np.abs(g2 - g).max() < 1e-15: g = g2; break
    g = g2
def cint(lo, hi):
    va = np.abs(2 * np.cos(np.pi * lo)); vb = np.abs(2 * np.cos(np.pi * hi))
    mx = np.where(np.floor(hi) > np.floor(lo), 2.0, np.maximum(va, vb))
    mn = np.where(np.floor(hi - 0.5) > np.floor(lo - 0.5), 0.0, np.minimum(va, vb))
    return mn * (1 - 1e-12), mx * (1 + 1e-12) + 1e-15
# range max / min of the knot values over any index range (sparse tables), so gext is exact for intervals of any width
def _sparse(v, fn):
    T = [v]
    while 2 ** len(T) <= len(v):
        h = 2 ** (len(T) - 1); T.append(fn(T[-1][:-h], T[-1][h:]))
    return T
SPmax, SPmin = _sparse(g, np.maximum), _sparse(g, np.minimum)
def _rq(T, fn, i, j):
    """fn of knots i..j inclusive (i <= j)"""
    L = np.maximum(j - i + 1, 1); lv = np.floor(np.log2(L)).astype(np.int64); out_ = np.empty(len(i))
    for l in np.unique(lv):
        sel = lv == l; out_[sel] = fn(T[l][i[sel]], T[l][j[sel] - 2 ** l + 1])
    return out_
def gext(lo, hi, fn):
    """exact max (fn = np.maximum) or min (np.minimum) of the piecewise-linear g over [lo, hi] (inside [-1, 0]):
    the endpoint values and every knot strictly inside"""
    m = fn(np.interp(lo, x, g), np.interp(hi, x, g))
    i = np.searchsorted(x, lo, 'right'); j = np.searchsorted(x, hi, 'left') - 1      # knots with lo < x < hi
    has = j >= i
    if has.any():
        T = SPmax if fn is np.maximum else SPmin
        m = np.where(has, fn(m, _rq(T, fn, np.where(has, i, 0), np.where(has, j, 0))), m)
    return m
a0, b0 = x[:-1], x[1:]
up = (cint(a0 / 3, b0 / 3)[1] * gext(a0 / 3, b0 / 3, np.maximum) + cint((a0 - 2) / 3, (b0 - 2) / 3)[1] * gext((a0 - 2) / 3, (b0 - 2) / 3, np.maximum)) / np.minimum(g[:-1], g[1:])
LAMP = float(up.max()) * (1 + 1e-12)
import os
if os.environ.get('CTRL_LAMP'): LAMP = float(os.environ['CTRL_LAMP'])   # lethal control: an undersized rate must fail
say(f'window: K = {K}, lambda (power) = {lam:.10f}, certified L g <= lam_+ g with lam_+ = {LAMP:.9f}; max g = {g.max():.6f}, min g = {g.min():.6f}')
# ---- off-window mesh: the circle [-1, P - 1) minus the window [-1, 0]  ->  [0, P - 1), NOFF cells per unit
NC = (P - 1) * NOFF; lo = np.arange(NC) / NOFF; hi = lo + 1 / NOFF        # off cells cover [0, P-1); y in [0, P-1) == y mod P off the window
def locate(ylo, yhi):
    """for image intervals [ylo, yhi] (width < 1/NOFF), reduced mod P into [-1, P-1): returns (in_window flag, off cell indices i0, i1)"""
    r = np.mod(ylo + 1, P) - 1; s = r + (yhi - ylo)
    win = (s <= 0) & (r >= -1)
    i0 = np.clip(np.floor(r * NOFF).astype(np.int64), 0, NC - 1); i1 = np.clip(np.floor(s * NOFF).astype(np.int64), 0, NC - 1)
    return r, s, win, i0, i1
def Gmax_interval(Goff, ylo, yhi):
    """rigorous max of G over [ylo, yhi] (mod P); intervals may straddle the window edge or two off cells"""
    r, s, win, i0, i1 = locate(ylo, yhi)
    m = np.maximum(Goff[i0], Goff[i1])
    # parts inside the window
    wl = np.clip(r, -1, 0); wh = np.clip(s, -1, 0); touch = (r < 0) & (s > -1)
    gw = np.where(touch, gext(np.minimum(wl, wh), np.maximum(wl, wh), np.maximum), 0.0)
    offpart = (s > 0) | (r < -1)
    # an interval that wraps below -1 lands at the top of the circle: cells near P-1
    m = np.where(offpart, m, 0.0)
    wrap = r < -1
    if wrap.any():
        jj = np.clip(np.floor((r[wrap] + P) * NOFF).astype(np.int64), 0, NC - 1); m[wrap] = np.maximum(m[wrap], Goff[jj])
    return np.maximum(m, gw)
T3 = 3 ** (k - 1)
def UG(Goff, clo, chi):
    """rigorous upper bound of (U G) on cells [clo, chi]"""
    out_ = 0
    for shift in (0.0, 2.0):
        ilo, ihi = (clo - shift) / 3, (chi - shift) / 3
        wgt = cint(ilo, ihi)[1]
        mt = np.maximum.reduce([Gmax_interval(Goff, ilo + t * T3, ihi + t * T3) for t in range(3)])
        out_ = out_ + wgt * mt
    return out_
# ---- seed from R_d1 (interval path products on off cells), and value iteration
def Rint(l, h, n):
    if n == 0: return np.ones_like(l), np.ones_like(l)
    aa = cint(l / 3, h / 3); bb = cint((l - 2) / 3, (h - 2) / 3)
    Al, Ah = Rint(l / 3 - 1e-13, h / 3 + 1e-13, n - 1); Bl, Bh = Rint((l - 2) / 3 - 1e-13, (h - 2) / 3 + 1e-13, n - 1)
    return aa[0] * Al + bb[0] * Bl, aa[1] * Ah + bb[1] * Bh
# beta from the window: R_d1 <= beta g on [-1, 0]
NW = 8192; wl0 = -1 + np.arange(NW) / NW; wh0 = wl0 + 1 / NW
# R_d1 has period 3^d1, which can exceed P = 3^k: fold every lift y + m P (m < 3^(d1-k)) onto the same residue cell and take the max,
# so the seed bound R_d1(y) <= beta G(y mod P) holds for every real y, not just on one copy of the circle
NL = 3 ** max(d1 - k, 0)
def Rfold(l, h):
    m_ = None
    for m in range(NL):
        r_ = Rint(l + m * P, h + m * P, d1)[1]; m_ = r_ if m_ is None else np.maximum(m_, r_)
    return m_
Rh = Rfold(wl0, wh0); beta = float((Rh / gext(wl0, wh0, np.minimum)).max()) * (1 + 1e-12)
Rhi_off = Rfold(lo, hi)
seed = Rhi_off / beta * (1 + 1e-9)
say(f'seed: d1 = {d1} (folded over {NL} lifts of the circle), beta_d1 = max_window R_d1 / g = {beta:.6f} (beta / lam_+^d1 = {beta / LAMP ** d1:.6f}); off-window R_d1 / beta: max {seed.max():.6f} (window max g {g.max():.6f})')
Goff = seed.copy()
LAMI = LAMP * (1 - 1e-7)   # iterate against a slightly smaller rate so the fixed point has strict slack below lam_+
for it in range(400):
    new = np.maximum(seed, UG(Goff, lo, hi) / LAMI)
    if np.all(new <= Goff * (1 + 1e-13)): Goff = np.maximum(Goff, new); conv = True; break  # leftover overshoot <= 1e-13 relative, far inside the 1e-7 slack
    Goff = np.maximum(Goff, new)
    if Goff.max() > 1e6 * g.max(): conv = False; break
else:
    conv = False
say(f'value iteration: {it + 1} sweeps, converged {conv}; off-window G: max {Goff.max():.6f} at y = {lo[np.argmax(Goff)]:.4f} (= {Goff.max() / g.max():.4f} of max g)')
# ---- checks
ratioB = float((UG(Goff, lo, hi) / Goff).max())
say(f'(B) off-window cells: max (U G) / G = {ratioB:.9f}  vs lam_+ = {LAMP:.9f}: {"PASS" if ratioB <= LAMP else "FAIL"}')
# (A) window: translates of the images must not beat g on the image
NA = 65536; al = -1 + np.arange(NA) / NA; ah = al + 1 / NA; worstA = 0.0
for shift in (0.0, 2.0):
    il, ih = (al - shift) / 3, (ah - shift) / 3
    gimg = gext(il, ih, np.minimum)
    tr = np.maximum(Gmax_interval(Goff, il + T3, ih + T3), Gmax_interval(Goff, il + 2 * T3, ih + 2 * T3))
    worstA = max(worstA, float((tr / gimg).max()))
say(f'(A) window images: max over translates of G / min g on the image = {worstA:.6f}: {"PASS" if worstA <= 1 else "FAIL"}')
# Piece 2 consequence: for the defect F_(d+1)(theta; u) = a R_d(theta/3) + b R_d((theta-2)/3 - u 3^(d-1)), the slid copy sits on one of the
# three translates that U G already maximises over, so F_(d+1)(theta; u) <= beta lam^(d-d1) (U G)(theta mod P) for every d >= d1, every u.
# Cap / lam_+^(d+1) on off-window cells = (beta / lam_+^d1) (U G)(cell) / lam_+.  Reported over all off cells and over cells at distance
# >= 1/4 from the window lattice [-1, 0] + P Z (the margins 488 also sets aside).
UGc = UG(Goff, lo, hi); capc = beta / LAMP ** d1 * UGc / LAMP
far = (lo >= 0.25) & (hi <= P - 1 - 0.25)
capall, capfar = float(capc.max()), float(capc[far].max())
ratioW = float(up.max())   # window: L g / g, rigorous (488 recipe); must sit below the rate used
say(f'(W) window cells: max (L g) / g = {ratioW:.9f}  vs rate {LAMP:.9f}: {"PASS" if ratioW <= LAMP else "FAIL"}')
ok = conv and ratioB <= LAMP and worstA <= 1 and ratioW <= LAMP
say(f'(C) seed holds by construction (G_off >= R_d1 / beta on every off cell; g >= R_d1 / beta on the window)')
say(f'RESULT k = {k}, NOFF = {NOFF}, d1 = {d1}: whole-line envelope {"CERTIFIED" if ok else "NOT certified"}' +
    (f' => for every d >= {d1} and every real y: R_d(y) <= beta_d1 lam_+^(d - d1) G(y mod 3^{k}), so sup_line R_d <= {beta / LAMP ** d1 * max(g.max(), Goff.max()):.6f} * lam_+^d' if ok else ''))
say(f'PIECE 2 cap: for every d >= {d1}, u in (1, 2), and every theta with theta mod 3^{k} off the window: F_(d+1) <= {capall:.6f} lam_+^(d+1); at distance >= 1/4 from the window lattice: <= {capfar:.6f} lam_+^(d+1); open set: theta mod 3^{k} in [-1, 0], density 3^-{k} = {3.0 ** -k:.2e}')
say(f'time {time.time() - T0:.1f} s')
json.dump(dict(k=k, NOFF=NOFF, d1=d1, lamp=LAMP, beta=beta, conv=conv, ratioB=ratioB, worstA=worstA, ratioW=ratioW, capall=capall, capfar=capfar, Goffmax=float(Goff.max()), gmax=float(g.max()), ok=ok), open(sys.argv[5], 'w'), indent=1)
open(sys.argv[4], 'w').write('\n'.join(out) + '\n')
np.save(sys.argv[5].replace('.json', '_Goff.npy'), Goff)
