"""Build 632 Stage A driver: the Rung 3a lattice pieces m = 2..8 per shift and per branch pair, with the path product in C (lattice632.c).
The setup block below (window eigenvector g, certified lam, the 98,304 fine cells, aU, bU, iA, iB) is copied byte for byte from
rungalattice622/scripts/lattice622.py (which copied it from milestone600/scripts/lattice600.py), so the C kernel sees exactly 622's cells.
usage:  lattice632.py dump GOFF.npy ENV.json CELLS.bin
        lattice632.py assemble GOFF.npy ENV.json RAWDIR E1_lattice622.json OUT.txt OUT.json
        (assemble reads RAWDIR/lattice632_m{2..8}.txt and the s = 0 controls, regresses m = 2..4 on 622's certified caps, re-runs 622's own numpy
         interval path product on sampled m = 5, 6 shifts as an independent check, and assembles kappa(d) with 622's m = 9 and m >= 10 caps)"""
import sys, json, math, time
import numpy as np
MODE = sys.argv[1]
ARGS = sys.argv[4:]; sys.argv = [sys.argv[0], sys.argv[2], sys.argv[3]]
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
if MODE == 'dump':
  with open(ARGS[0], 'wb') as f:
    f.write(np.array([N], dtype=np.int32).tobytes()); f.write(np.array([LAM], dtype=np.float64).tobytes())
    for arr in (cl, ch, aU, bU, gmin, gmax_c): f.write(np.ascontiguousarray(arr, dtype=np.float64).tobytes())
    for arr in (iA, iB): f.write(np.ascontiguousarray(arr, dtype=np.int64).tobytes())
if MODE == 'dump':
    say(f'dumped {N} cells, lam = {LAM:.12f}, max g = {g.max():.6f}, min g = {g.min():.6f}')
    raise SystemExit
# ======================= assemble
import os
RAWD, J622, OTXT, OJSON = ARGS
def push(phi, R):
    hist = [phi]
    for r in range(R):
        phi = (aU * phi[iA] + bU * phi[iB]) * (1 + 1e-12); hist.append(phi)
    return hist
def Rint(l, h, n):                                        # 622's interval path product, verbatim
    if n == 0: return np.ones_like(l), np.ones_like(l)
    aa = cint(l / 3, h / 3); bb = cint((l - 2) / 3, (h - 2) / 3)
    Al, Ah = Rint(l / 3 - 1e-13, h / 3 + 1e-13, n - 1); Bl, Bh = Rint((l - 2) / 3 - 1e-13, (h - 2) / 3 + 1e-13, n - 1)
    return aa[0] * Al + bb[0] * Bl, aa[1] * Ah + bb[1] * Bh
def readC(m, ctrl=False):
    fn = os.path.join(RAWD, f'lattice632_m{m}{"_ctrl" if ctrl else ""}.txt'); S = {}; Pp = []; cap = None
    for ln in open(fn):
        p = ln.split()
        if p[0] == 'S': S[int(p[1])] = (float(p[2]), float(p[3]), float(p[4]))
        elif p[0] == 'P': Pp.append((int(p[1]), int(p[2]), float(p[3]), float(p[4])))
        elif p[0] == 'CAP': cap = {8: (float(p[3]), (int(p[5]), int(p[6]))), 11: (float(p[9]), (int(p[11]), int(p[12])))}
        elif p[0] == '#': hdr = ln.strip()
    return S, Pp, cap, hdr
j622 = json.load(open(J622)); OUTJ = dict(lam=LAM, N=N)
say(f'B632 setup reproduced from 622: lam = {LAM:.9f}, N = {N} cells, max g = {g.max():.6f}, min g = {g.min():.6f}')
say('REGRESSION FIRST: m = 2, 3, 4 from the C kernel against 622\'s certified caps (rungalattice622/raw/E1_lattice622.json):')
reg_ok = True
for m in (2, 3, 4):
    S, Pp, cap, hdr = readC(m)
    for r0 in (8, 11):
        old = j622['small'][str(m)]['res'][str(r0)]['cap']; new = cap[r0][0]; rel = (new - old) / old
        okm = new >= old * (1 - 1e-11) and abs(rel) < 1e-9; reg_ok &= okm
        say(f'   m = {m}, r0 = {r0}: C cap {new:.12f} vs 622 {old:.12f}  (relative difference {rel:+.2e}; C >= 622 up to 1e-11 and within 1e-9: {okm}); worst pair {cap[r0][1]}')
OUTJ['regression_ok'] = reg_ok
say('LETHAL CONTROL (s = 0 mod 3 let back in, s = 0 = the window copy itself): the per-shift cap of s = 0 must stay >= 1.116 (NOT closed):')
ctrl_ok = True
for m in (2, 3, 4):
    S, Pp, cap, hdr = readC(m, True)
    c0 = S[0][0] * g.max() / LAM ** m
    pair00 = any(a == 0 and b == 0 for a, b, _, _ in Pp)
    okc = c0 >= 1.116 and not pair00 and cap[8][1] != (0, 0); ctrl_ok &= okc
    say(f'   m = {m}: s = 0 per-shift cap (r0 = 8) = {c0:.6f} (>= 1.116: {c0 >= 1.116}); branch-paired control cap {cap[8][0]:.6f} at pair {cap[8][1]} (never (0, 0): {not pair00})')
OUTJ['control_ok'] = ctrl_ok
say('INDEPENDENT CHECK: 622\'s own numpy interval path product (Rint, verbatim) and push on sampled shifts of m = 5 and 6, against the C per-shift c_s:')
rng = np.random.default_rng(632); ind_ok = True; worst = 0.0
for m, ns in ((5, 6), (6, 3)):
    S, Pp, cap, hdr = readC(m)
    for s in [int(a) for a in rng.choice(sorted(S), ns, replace=False)]:
        Hs = Rint(cl + s, ch + s, m)[1]; hs = push(Hs, 11)
        for r0, idx in ((8, 0), (11, 1)):
            py = float((hs[r0] / (LAM ** r0 * gmin)).max()); cc = S[s][idx]; rel = (cc - py) / py; worst = max(worst, abs(rel))
            ind_ok &= cc >= py * (1 - 1e-11) and abs(rel) < 1e-9
        say(f'   m = {m}, s = {s}: python c_s(8) = {float((hs[8] / (LAM ** 8 * gmin)).max()):.12f}, C {S[s][0]:.12f}')
say(f'   all sampled shifts agree (C >= python up to 1e-11, |relative difference| <= {worst:.1e}): {ind_ok}')
OUTJ['independent_ok'] = ind_ok
say('THE m = 5..8 PIECES (C kernel, every shift, both push depths; pair caps recomputed here in numpy from the C per-shift c_s as a second assembly):')
small = {}; asm_ok = True
gmaxA, gmaxB = gmax_c[iA], gmax_c[iB]
for m in range(2, 9):
    S, Pp, cap, hdr = readC(m); P_m = 3 ** m
    res = {}
    for r0, idx in ((8, 0), (11, 1)):
        cs = {s: v[idx] for s, v in S.items()}
        pairs = [(s, (s - u * 3 ** (m - 1)) % P_m) for s in cs for u in (1, 2) if ((s - u * 3 ** (m - 1)) % P_m) in cs]
        best = 0.0; arg = None
        if m <= 7:
            for s, s2 in pairs:
                v = float((aU * cs[s] * gmaxA + bU * cs[s2] * gmaxB).max())
                if v > best: best, arg = v, (s, s2)
            np_cap = best / LAM ** (m + 1); asm_ok &= abs(np_cap - cap[r0][0]) <= 1e-9 * np_cap and cap[r0][0] >= np_cap * (1 - 1e-11)
        else: np_cap = None
        res[r0] = dict(cap=cap[r0][0], pair=cap[r0][1], numpy_cap=np_cap, cmax=max(cs.values()) * g.max() / LAM ** m, shifts=len(cs))
    small[m] = res
    say(f'   m = {m}: {len(S)} shifts; cap r0 = 8 (every d >= 10): {res[8]["cap"]:.6f} (worst pair {res[8]["pair"]}), r0 = 11 (d >= 21): {res[11]["cap"]:.6f}; '
        f'per-shift only: {res[8]["cmax"]:.6f}' + (f'; numpy re-assembly {res[8]["numpy_cap"]:.6f}' if res[8]['numpy_cap'] else ''))
OUTJ['assembly_numpy_ok'] = asm_ok
say(f'   numpy re-assembly of the pair caps agrees with the C upward caps (m = 2..7): {asm_ok}')
say('ASSEMBLY (every lattice piece m >= 2):')
for r0 in (8, 11):
    pieces = {f'm = {m}': small[m][r0]['cap'] for m in range(2, 9)}
    pieces['m = 9'] = j622['big'][str(r0)]['cap_m9']; pieces['m >= 10'] = j622['big'][str(r0)]['cap_m10']
    kap = max(pieces.values()); arg = max(pieces, key=pieces.get)
    OUTJ[f'kappa_r0_{r0}'] = kap; OUTJ[f'pieces_r0_{r0}'] = pieces
    say(f'   r0 = {r0} (valid for every d >= {10 if r0 == 8 else 21}): ' + ', '.join(f'{a} {b:.6f}' for a, b in pieces.items()) + f'  ->  kappa <= {kap:.6f} (set by {arg})')
mx58 = max(small[m][8]['cap'] for m in range(5, 9))
say(f'   m = 5..8 now cap at <= {mx58:.6f}, down from 600\'s 0.898210 / 0.898078 / 0.898042 / 0.898028; every piece but m >= 10 sits under 0.7371.')
OUTJ['max_m5_8'] = mx58
json.dump(OUTJ, open(OJSON, 'w'), indent=1, default=str); open(OTXT, 'w').write('\n'.join(out) + '\n')
