"""Build 622: the lattice pieces of Rung 3a re-bounded SHIFT BY SHIFT and BRANCH BY BRANCH.
545/600 bounded each lattice piece through H_m(z) = max over ALL shifts s (3 not dividing s) of R_m(z + s), pushed L^r as one function.
Two things are thrown away there, and this build takes them back:
 (1) the shift is fixed along the whole unrolled path: R_d(w/3 + s 3^(r-1)) = (L^(r-1) [R_m(. + s)])(w/3) for ONE s, so each shift can be
     pushed on its own:  L^(r0) [R_m(. + s)] <= c_s lam^(r0) g  on the window  =>  the same with r0 -> any r >= r0 (push lemma, L positive, L g <= lam g);
 (2) the two copies inside F carry DIFFERENT shifts:  F_(d+1)(w; u) = a(w) R_d(w/3 + s 3^(r-1)) + b(w) R_d((w-2)/3 + s' 3^(r-1)),
     s' = s - u 3^(m-1) (m = d + 1 - r), so s' = s mod 3^(m-1) but s' != s mod 3^m.  R_m has period 3^m, so only (s mod 3^m, u) matters.
Hence, for every d >= 10, u in {1, 2} and lattice point with shift index r >= r0 + 1:
     F_(d+1) / lam^(d+1) <= max over (s, u) of  max_w [ a(w) c_s g(w/3) + b(w) c_s' g((w-2)/3) ] / lam^(m+1)          (small m: exact R_m)
     F_(d+1) / lam^(d+1) <= (beta/lam^(d1+1)) max over (s, s') of max_w [ a(w) C_s g(w/3) + b(w) C_s' g((w-2)/3) ]    (m >= d1: 529's envelope,
                                         per shift G_s(z) = G((z + s) mod 3^k); s' = s mod 3^(m-1), so s' = s mod 3^k unless m = d1 = 9)
All cell bounds are outward-rounded exactly as in 545 (same window eigenvector g, same certified lam, same fine cells N = 3 * 2^15).
The 545/600 setup blocks below (eigenvector, cells, push, Ghat and its pushes, the interval path product Rint) are copied byte for byte from milestone600/scripts/lattice600.py.
usage: lattice622.py GOFF.npy ENV.json OUT.txt OUT.json [CTRL]     CTRL = all_s: let s = 0 mod 3 in (the window copy): must NOT close"""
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
def Rint(l, h, n):
    if n == 0: return np.ones_like(l), np.ones_like(l)
    aa = cint(l / 3, h / 3); bb = cint((l - 2) / 3, (h - 2) / 3)
    Al, Ah = Rint(l / 3 - 1e-13, h / 3 + 1e-13, n - 1); Bl, Bh = Rint((l - 2) / 3 - 1e-13, (h - 2) / 3 + 1e-13, n - 1)
    return aa[0] * Al + bb[0] * Bl, aa[1] * Ah + bb[1] * Bh
# ================= Build 622 =================
CT = CTRL == 'all_s'
gmaxA, gmaxB = gmax_c[iA], gmax_c[iB]                      # sup of g over the image cells of w/3 and (w-2)/3
def pair_cap(cs, pairs):
    """max over listed (s, s') and window cells of a(w) cs[s] g(w/3) + b(w) cs[s'] g((w-2)/3)  (upper bounds per cell)"""
    best = 0.0; arg = None
    for s, s2 in pairs:
        v = float((aU * cs[s] * gmaxA + bU * cs[s2] * gmaxB).max())
        if v > best: best, arg = v, (s, s2)
    return best, arg
def Rint_fine(lo, hi, n):                                   # the 545 interval path product, on fine cells
    return Rint(lo, hi, n)[1]
say(f'B622 setup reproduced: lam = {LAM:.9f}, N = {N} fine cells, max g = {g.max():.6f}, min g = {g.min():.6f}')
# ---- small m: R_m(. + s) on the FINE cells, one shift at a time
R0S = (8, 11)                                               # push depths: r0 = 8 covers r >= 9 (every d >= 10), r0 = 11 covers r >= 12
small = {}
for m in (2, 3, 4):
    P_m = 3 ** m; ss = [s for s in range(P_m) if (s % 3 or CT) and (s or CT)]
    cs = {r0: {} for r0 in R0S}; hmax = 0.0
    for s in ss:
        Hs = Rint_fine(cl + s, ch + s, m); hmax = max(hmax, float(Hs.max()))
        hs = push(Hs, max(R0S))
        for r0 in R0S: cs[r0][s] = float((hs[r0] / (LAM ** r0 * gmin)).max())
    pairs = [(s, (s - u * 3 ** (m - 1)) % P_m) for s in ss for u in (1, 2) if ((s - u * 3 ** (m - 1)) % P_m) in cs[R0S[0]]]
    res = {}
    for r0 in R0S:
        v, arg = pair_cap(cs[r0], pairs); res[r0] = dict(cap=v / LAM ** (m + 1), arg=arg, cmax=max(cs[r0].values()) * g.max() / LAM ** m)
    small[m] = dict(shifts=len(ss), hmax=hmax, res=res)
    say(f'm = {m}: {len(ss)} shifts on {N} fine cells; max R_m(. + s) = {hmax:.4f};  per-shift push only (max_s c_s max g / lam^m): r0 = 8: {res[8]["cmax"]:.6f}, r0 = 11: {res[11]["cmax"]:.6f};  '
        f'with the branch pairing: r0 = 8: {res[8]["cap"]:.6f} (worst pair {res[8]["arg"]}), r0 = 11: {res[11]["cap"]:.6f}')
# ---- big m: 529's envelope shift by shift
import os
if os.environ.get('QUICK'):
    say('QUICK: stop before big m')
    open(sys.argv[3], 'w').write('\n'.join(out) + '\n')
    json.dump(dict(lam=LAM, N=N, ctrl=CTRL, quick=True, small={str(m): dict(shifts=v['shifts'], hmax=v['hmax'], res={str(r): dict(cap=x['cap'], cmax=x['cmax'], arg=x['arg']) for r, x in v['res'].items()}) for m, v in small.items()}), open(sys.argv[4], 'w'), indent=1)
    raise SystemExit
svals = [s for s in range(1, P) if s % 3 or CT]
Gext = np.concatenate([Goff, [g[0]]])
j0 = np.floor((cl + 1) * NOFF).astype(np.int64); j1 = np.floor((ch + 1) * NOFF).astype(np.int64)
CB = {r0: np.zeros(P) for r0 in R0S}; BATCH = 192; t1 = time.time()
for b0 in range(0, len(svals), BATCH):
    sb = np.array(svals[b0:b0 + BATCH], dtype=np.int64)
    i0 = (sb[:, None] - 1) * NOFF + j0[None, :]; i1 = (sb[:, None] - 1) * NOFF + j1[None, :]
    lim = (P - 1) * NOFF
    Gs = np.maximum(Gext[np.minimum(i0, lim)], np.where(i1 <= lim, Gext[np.minimum(i1, lim)], 0.0))
    Gs[sb == 1, 0] = np.maximum(Gs[sb == 1, 0], g[-1]); Gs[sb == P - 1, -1] = np.maximum(Gs[sb == P - 1, -1], g[0])
    if CT: Gs[sb % 3 == 0] = np.maximum(Gs[sb % 3 == 0], gmax_c[None, :])
    phi = Gs
    for r in range(1, max(R0S) + 1):
        phi = (aU[None, :] * phi[:, iA] + bU[None, :] * phi[:, iB]) * (1 + 1e-12)
        if r in R0S: CB[r][sb] = (phi / (LAM ** r * gmin[None, :])).max(axis=1)
say(f'big m: {len(svals)} shifts pushed one by one ({time.time() - t1:.0f} s)')
big = {}
for r0 in R0S:
    cs = CB[r0]; top = np.argsort(-cs)[:5]
    same = float(cs.max()) * float(((aU * gmaxA + bU * gmaxB) / LAM).max())      # m >= 10: s' = s mod 3^9, both branches see the same shift
    pr = [(s, (s - u * 3 ** (d1 - 1)) % P) for s in svals for u in (1, 2) if ((s - u * 3 ** (d1 - 1)) % P) % 3 or CT]
    # vectorised pair cap for m = d1: only shifts near the top can matter; exact max over all pairs via the bound below
    order = sorted(range(len(pr)), key=lambda i: -max(cs[pr[i][0]], cs[pr[i][1]]))
    best = 0.0; arg = None
    for i in order:
        s, s2 = pr[i]
        if max(cs[s], cs[s2]) * float(((aU * gmaxA + bU * gmaxB)).max()) <= best: break       # no later pair can beat the current best
        v = float((aU * cs[s] * gmaxA + bU * cs[s2] * gmaxB).max())
        if v > best: best, arg = v, (s, s2)
    m9 = best / LAM
    big[r0] = dict(cmax=float(cs.max()), top=[(int(s), float(cs[s])) for s in top], cap_m10=bnorm * same, cap_m9=bnorm * m9, arg9=arg, old=bnorm * cG[r0 + 1] * g.max())
    say(f'big m, r0 = {r0}: max_s C_s = {cs.max():.6f} (old c_(r0+1)(Ghat) = {cG[r0 + 1]:.6f});  cap m >= 10: {bnorm * same:.6f};  cap m = 9 (branch pairs): {bnorm * m9:.6f} (worst pair {arg});  '
        f'old big-m cap at r = {r0 + 1}: {bnorm * cG[r0 + 1] * g.max():.6f}')
# ---- assembly: kappa for every d >= 10 (r >= 9, r0 = 8) and from d >= 21 on (every piece with r >= 12, r0 = 11)
old_small = {m: None for m in range(5, d1)}
def assemble(r0):
    pieces = {f'm = {m}': small[m]['res'][r0]['cap'] for m in small}
    pieces['m = 9'] = big[r0]['cap_m9']; pieces['m >= 10'] = big[r0]['cap_m10']
    return pieces
outj = dict(lam=LAM, N=N, ctrl=CTRL, small={str(m): dict(shifts=v['shifts'], hmax=v['hmax'], res={str(r): dict(cap=x['cap'], cmax=x['cmax'], arg=x['arg']) for r, x in v['res'].items()}) for m, v in small.items()},
            big={str(r): v for r, v in big.items()})
say('B622 caps per piece (m = 5..8 are bounded by 545/600 at <= 0.898732 already and are not redone):')
for r0 in R0S:
    pc = assemble(r0); kap = max(pc.values()); outj[f'kappa_r0_{r0}'] = kap; outj[f'pieces_r0_{r0}'] = pc
    say(f'   r0 = {r0} (valid for every lattice shift r >= {r0 + 1}): ' + ', '.join(f'{k} {v:.6f}' for k, v in pc.items()) + f'  ->  max {kap:.6f}')
say(f'time {time.time() - T0:.1f} s')
json.dump(outj, open(sys.argv[4], 'w'), indent=1)
open(sys.argv[3], 'w').write('\n'.join(out) + '\n')
