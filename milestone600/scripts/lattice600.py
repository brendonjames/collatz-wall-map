"""Build 600: lattice545.py (rung3aclose545, read-only) with ONE addition, marked B600 at the end: the small-m pieces are pushed R = 12 steps
instead of 9, and the cap is re-assembled depth by depth, kappa(d) = max over lattice shifts r = 9..d-1 of the (r, m = d + 1 - r) cap,
using c_r for the r actually available (c_r is non-increasing in r by the push lemma, so c_min(r, 12) is a valid cap).
Everything above the marker is 545's code byte for byte apart from this docstring head.
Original docstring follows.
Build 545 E1: Piece 2 on the lattice sliver  theta in [-1, 0] + 3^k Z  (k = 9), for every d >= 10.

Setting (488/529): R_0 = 1, R_d(y) = a(y) R_(d-1)(y/3) + b(y) R_(d-1)((y-2)/3), a = |2cos(pi y/3)|, b = |2cos(pi(y-2)/3)|.
Defect fiber F_(d+1)(theta; u) = a(theta) R_d(theta/3) + b(theta) R_d((theta-2)/3 - u 3^(d-1)), u in {1, 2}; period 3^(d+1) in theta.

Lattice points not already handled: theta = w + s 3^r, w in [-1, 0], 3 does not divide s, k <= r <= d - 1
(r = d is 488's translates, theta in the window mod 3^(d+1) is 488's window, theta mod 3^k off the window is 529's cap).

Unrolling identity (P0): for y in the window and rho >= 0, 3 not dividing s,
    R_d(y + s 3^rho) = sum_{|sigma| = rho} W_sigma(y) R_(d-rho)(y_sigma + s),
with W_sigma(y) the window path weights and y_sigma in the window (the shift s 3^(rho - t) is a multiple of 3 at every step t < rho,
and |2cos(pi(x + 3m)/3)| = |2cos(pi x/3)|).  Both copies of F: w/3 + s 3^(r-1) and (w-2)/3 + (s - u 3^(d-r)) 3^(r-1), and
s - u 3^(d-r) = s mod 3 since d - r >= 1.  So with m = d + 1 - r >= 2 and
    H_m(z) := sup over integers s, 3 not dividing s, of R_m(z + s)     (z in the window),
    F_(d+1)(theta; u) <= (L^r H_m)(w),   L = the window operator  (L phi)(y) = a(y) phi(y/3) + b(y) phi((y-2)/3).
Push: if L^r0 H <= c lam^r0 g on the window, then L^r H <= c lam^r g for every r >= r0 (L g <= lam g, L positive).
Bounds on H_m:  m >= d1 = 9: H_m <= beta lam^(m - d1) Ghat,  Ghat(z) = max over s mod 3^k, 3 not dividing s, of G((z + s) mod 3^k)
                (529's certified envelope);   2 <= m <= 8: H_m computed directly by interval path products over all s mod 3^m.
Then for every d >= 10, every u, every lattice theta:   F_(d+1) / lam^(d+1) <= kappa_lat :=
    max( (beta/lam^d1) * c(Ghat),  max_{m=2..8} c(H_m) * max g / lam^m ),   c(.) = max over window cells of L^9(.) / (lam^9 g).
usage: lattice545.py GOFF.npy ENV.json OUT.txt OUT.json  [CTRL]"""
import sys, json, math, time
import numpy as np
T0 = time.time(); out = []
say = lambda s: (print(s, flush=True), out.append(s))
CTRL = sys.argv[5] if len(sys.argv) > 5 else ''
env = json.load(open(sys.argv[2])); k, d1, NOFF = env['k'], env['d1'], env['NOFF']; P = 3 ** k
Goff = np.load(sys.argv[1]); assert len(Goff) == (P - 1) * NOFF
# ---- 488/529 window eigenvector, same recipe (K = 128,000), certificate re-proved
K = 128000
x = np.linspace(-1, 0, K + 1); A = np.abs(2 * np.cos(np.pi * x / 3)); B = np.abs(2 * np.cos(np.pi * (x - 2) / 3)); g = np.ones_like(x)
for it in range(400):
    Lg = A * np.interp(x / 3, x, g) + B * np.interp((x - 2) / 3, x, g); g2 = Lg / Lg.max()
    if np.abs(g2 - g).max() < 1e-15: g = g2; break
    g = g2
def cint(lo, hi):
    va = np.abs(2 * np.cos(np.pi * lo)); vb = np.abs(2 * np.cos(np.pi * hi))
    mx = np.where(np.floor(hi) > np.floor(lo), 2.0, np.maximum(va, vb))
    mn = np.where(np.floor(hi - 0.5) > np.floor(lo - 0.5), 0.0, np.minimum(va, vb))
    return mn * (1 - 1e-12), mx * (1 + 1e-12) + 1e-15
def _sparse(v, fn):
    T = [v]
    while 2 ** len(T) <= len(v):
        h = 2 ** (len(T) - 1); T.append(fn(T[-1][:-h], T[-1][h:]))
    return T
SPmax, SPmin = _sparse(g, np.maximum), _sparse(g, np.minimum)
def _rq(T, fn, i, j):
    L = np.maximum(j - i + 1, 1); lv = np.floor(np.log2(L)).astype(np.int64); o = np.empty(len(i))
    for l in np.unique(lv):
        sel = lv == l; o[sel] = fn(T[l][i[sel]], T[l][j[sel] - 2 ** l + 1])
    return o
def gext(lo, hi, fn):
    m = fn(np.interp(lo, x, g), np.interp(hi, x, g))
    i = np.searchsorted(x, lo, 'right'); j = np.searchsorted(x, hi, 'left') - 1
    has = j >= i
    if has.any():
        T = SPmax if fn is np.maximum else SPmin
        m = np.where(has, fn(m, _rq(T, fn, np.where(has, i, 0), np.where(has, j, 0))), m)
    return m
a0, b0 = x[:-1], x[1:]
up = (cint(a0 / 3, b0 / 3)[1] * gext(a0 / 3, b0 / 3, np.maximum) + cint((a0 - 2) / 3, (b0 - 2) / 3)[1] * gext((a0 - 2) / 3, (b0 - 2) / 3, np.maximum)) / np.minimum(g[:-1], g[1:])
LAM = float(up.max()) * (1 + 1e-12)
assert abs(LAM - env['lamp']) < 1e-9 * LAM, (LAM, env['lamp'])
beta = env['beta']; bnorm = beta / LAM ** d1
say(f'window: certified L g <= lam g, lam = {LAM:.9f} (matches 529 env); max g = {g.max():.6f}; min g = {g.min():.6f}; 529 envelope k = {k}, d1 = {d1}, beta/lam^d1 = {bnorm:.6f}')
# ---- fine window cells, N divisible by 3 so every image of a cell lies inside ONE cell
N = 3 * 2 ** 15
cl = -1 + np.arange(N) / N; ch = cl + 1 / N
gmin = gext(cl, ch, np.minimum); gmax_c = gext(cl, ch, np.maximum)
aU = cint(cl / 3, ch / 3)[1]; bU = cint((cl - 2) / 3, (ch - 2) / 3)[1]
iA = (2 * N + np.arange(N)) // 3; iB = np.arange(N) // 3
assert np.all(cl / 3 >= cl[iA] - 1e-15) and np.all(ch / 3 <= ch[iA] + 1e-15) and np.all((cl - 2) / 3 >= cl[iB] - 1e-15) and np.all((ch - 2) / 3 <= ch[iB] + 1e-15)
def push(phi, R):
    """phi_r = cell upper bounds of L^r phi, r = 0..R"""
    hist = [phi]
    for r in range(R):
        phi = (aU * phi[iA] + bU * phi[iB]) * (1 + 1e-12); hist.append(phi)
    return hist
# ---- Ghat on window cells: max over s mod P, 3 not dividing s, of G((z + s) mod P)
# off cell index of y in [0, P - 1): floor(y * NOFF).  For z in [cl, ch] and shift s >= 1: y in [cl + s, ch + s].
svals = np.array([s for s in range(1, P) if s % 3], dtype=np.int64)
if CTRL == 'all_s':   # lethal control: let s = 0 mod 3 in (this includes the window itself, i.e. the ridge): must NOT close
    svals = np.arange(1, P, dtype=np.int64)
Gext = np.concatenate([Goff, [g[0]]])    # index (P-1)*NOFF = the point P - 1 == -1 (window edge), value g(-1)
j0 = np.floor((cl + 1) * NOFF).astype(np.int64); j1 = np.floor((ch + 1) * NOFF).astype(np.int64)   # positions inside unit s-1 (may be NOFF)
pos = np.arange(NOFF + 1)
Mpos = np.full(NOFF + 1, 0.0)
for p in pos:
    idx = (svals - 1) * NOFF + p; idx = idx[idx <= (P - 1) * NOFF]; Mpos[p] = Gext[idx].max()
Ghat = np.maximum(Mpos[j0], Mpos[j1])
# window touch: z = -1 with s = 1 lands on 0 (window edge), z = 0 with s = P - 1 lands on -1: G there is g(0), g(-1)
Ghat[0] = max(Ghat[0], g[-1]); Ghat[-1] = max(Ghat[-1], g[0])
if CTRL == 'all_s': Ghat = np.maximum(Ghat, gmax_c)   # s = 0 itself: the window copy
say(f'Ghat (max over {len(svals)} shifts s, 3 not dividing s): max {Ghat.max():.6f}, at z = {cl[np.argmax(Ghat)]:.5f}; Ghat/g at the edges z = -1: {Ghat[0]/gmin[0]:.6f}, z = 0: {Ghat[-1]/gmin[-1]:.6f}; window-mid z = -1/2: {Ghat[N//2]:.6f} vs g {gmin[N//2]:.6f}')
R = 12
hist = push(Ghat, R)
cG = [float((hist[r] / (LAM ** r * gmin)).max()) for r in range(R + 1)]
sG = [float(hist[r].max() / LAM ** r) for r in range(R + 1)]
say('c_r(Ghat) = max_cells L^r Ghat / (lam^r g), and sup L^r Ghat / lam^r:')
for r in range(R + 1): say(f'   r = {r:2d}:  c_r = {cG[r]:.6f}   sup = {sG[r]:.6f}   -> cap (beta/lam^d1) * c_r * max g = {bnorm * cG[r] * g.max():.6f}')
mono = all(cG[r + 1] <= cG[r] * (1 + 1e-9) for r in range(R))
say(f'monotone c_(r+1) <= c_r (push lemma, sanity): {mono}')
kap_big = bnorm * cG[k] * g.max()
say(f'm >= {d1} (r = d + 1 - m >= {k}):  F/lam^(d+1) <= (beta/lam^d1) c_{k}(Ghat) max g = {kap_big:.6f}')
# ---- small m = 2..8: H_m directly (interval path products over every s mod 3^m with 3 not dividing s)
def Rint(l, h, n):
    if n == 0: return np.ones_like(l), np.ones_like(l)
    aa = cint(l / 3, h / 3); bb = cint((l - 2) / 3, (h - 2) / 3)
    Al, Ah = Rint(l / 3 - 1e-13, h / 3 + 1e-13, n - 1); Bl, Bh = Rint((l - 2) / 3 - 1e-13, (h - 2) / 3 + 1e-13, n - 1)
    return aa[0] * Al + bb[0] * Bl, aa[1] * Ah + bb[1] * Bh
NH = 3 * 2 ** 9; fine_per = N // NH
hl = -1 + np.arange(NH) / NH; hh = hl + 1 / NH
kap_small = {}
for m in range(2, d1):
    ss = np.array([s for s in range(1, 3 ** m) if s % 3], dtype=np.int64)
    if CTRL == 'all_s': ss = np.arange(0, 3 ** m, dtype=np.int64)
    Hc = np.zeros(NH)
    for chunk in np.array_split(ss, max(1, len(ss) * NH // 400000)):
        L_ = (hl[None, :] + chunk[:, None]).ravel(); H_ = (hh[None, :] + chunk[:, None]).ravel()
        Hc = np.maximum(Hc, Rint(L_, H_, m)[1].reshape(len(chunk), NH).max(axis=0))
    Hf = np.repeat(Hc, fine_per)
    hs = push(Hf, k)
    c9 = float((hs[k] / (LAM ** k * gmin)).max())
    kap_small[m] = c9 * g.max() / LAM ** m
    # direct (no push) sanity: R_m on the window vs H_m
    say(f'm = {m}: {len(ss)} shifts; max H_m = {Hc.max():.4f} (= {Hc.max()/LAM**m:.4f} lam^m);  c_{k}(H_m) = {c9:.4f};  cap c * max g / lam^m = {kap_small[m]:.6f}')
kap = max(kap_big, max(kap_small.values()))
# ---- B600: depth-by-depth re-assembly with pushes to R = 12 (outward-rounded cells exactly as above)
RB = 12
cSm = {}
for m in range(2, d1):
    ss = np.array([s for s in range(1, 3 ** m) if s % 3], dtype=np.int64)
    Hc = np.zeros(NH)
    for chunk in np.array_split(ss, max(1, len(ss) * NH // 400000)):
        L_ = (hl[None, :] + chunk[:, None]).ravel(); H_ = (hh[None, :] + chunk[:, None]).ravel()
        Hc = np.maximum(Hc, Rint(L_, H_, m)[1].reshape(len(chunk), NH).max(axis=0))
    hs = push(np.repeat(Hc, fine_per), RB)
    cSm[m] = {r: float((hs[r] / (LAM ** r * gmin)).max()) * g.max() / LAM ** m for r in range(k, RB + 1)}
capB = {r: bnorm * cG[r] * g.max() for r in range(k, RB + 1)}
def cap(r, m):
    rr = min(r, RB)
    return capB[rr] if m >= d1 else cSm[m][rr]
kd = {}
for d in range(10, 41):
    kd[d] = max(cap(r, d + 1 - r) for r in range(k, d))
say('B600 small-m caps after r = 9..12 pushes:  ' + ';  '.join(f'm = {m}: ' + ', '.join(f'{cSm[m][r]:.6f}' for r in range(k, RB + 1)) for m in range(2, d1)))
say('B600 big-m caps beta/lam^d1 * c_r(Ghat) * max g, r = 9..12: ' + ', '.join(f'{capB[r]:.6f}' for r in range(k, RB + 1)))
say('B600 kappa(d) = max over lattice shifts r = 9..d-1 of cap(r, d + 1 - r):')
for d in range(10, 41): say(f'   d = {d:2d}: kappa = {kd[d]:.6f}')
mono_small = all(cSm[m][r + 1] <= cSm[m][r] * (1 + 1e-9) for m in cSm for r in range(k, RB))
unif = max(kd[d] for d in range(10 + RB - k + 7, 41))
_u = max(capB[k], max(cSm[m][RB] for m in cSm)); _w = 'the r = 9 big-m piece' if capB[k] >= max(cSm[m][RB] for m in cSm) else f'the m = {max(cSm, key=lambda m: cSm[m][RB])} piece at r = {RB}'
say(f'B600 small-m caps non-increasing in r: {mono_small}; for every d >= {10 + RB - k + 7} every small-m lattice piece has r >= {RB}, so kappa(d) <= {_u:.6f} '
    f'(set by {_w}); 545 had 0.909686 for every d >= 10')
say(f'RESULT: for every d >= 10, u in (1, 2), every theta in [-1, 0] + 3^{k} Z outside window + 3^d Z:  F_(d+1)(theta; u) <= {kap:.6f} lam^(d+1)  ->  {"CLOSED (< 1)" if kap < 1 else "NOT closed"}')
say(f'time {time.time() - T0:.1f} s')
json.dump(dict(B600=dict(cSm={str(m): {str(r): v for r, v in d_.items()} for m, d_ in cSm.items()}, capB={str(r): v for r, v in capB.items()}, kd={str(d): v for d, v in kd.items()}, mono_small=mono_small,
               uniform=max(capB[k], max(cSm[m][RB] for m in cSm))), k=k, d1=d1, lam=LAM, bnorm=bnorm, N=N, NH=NH, cG=cG, sG=sG, kap_big=kap_big, kap_small={str(a): b for a, b in kap_small.items()}, kap=kap, mono=mono, ctrl=CTRL,
               Ghat_edge=[float(Ghat[0] / gmin[0]), float(Ghat[-1] / gmin[-1])]), open(sys.argv[4], 'w'), indent=1)
open(sys.argv[3], 'w').write('\n'.join(out) + '\n')
