"""Build 432 snapshot processor (streams windowtube375 DUMPT dumps; parsing as packcov409/realcov409.py).
Per snapshot (pieces already stretched to x_{t+1}; shared shift j/q, j = 0..q-1, exactly as 375/409):
  discrete:  Var_i, total shared Var(sum S), neighbour 2 Cov(i,i+1), far = total - sum Var - neighbour (O(N q), exact identity)
  kernel:    continuous-phase (shift u uniform on [0,1)) closed form
     Cov(L=[0,A], R=[A+S,A+S+B]) = sum +-(Gh(r)) over z in {A+S+B, A+S, S+B, S},  Var(A) = 2 G(A)
     with f(d) = max(0, 1/p - ||d||) - 1/p^2 (gap-indicator autocovariance), G'' = f, Gh = G - I*z (period-1 part).
  bands: neighbour kernel covariance split by the stretched space S mod 1: bite (||S|| < 1/p - 1/p^2, one gap can straddle
     both), seesaw (otherwise, before the resonance), resonance (S mod 1 > 1 - 1/p + 1/p^2).
  fresh-daughter law: lengths of pieces carrying an age-1 edge.
usage: pc432.py p s outprefix < dump"""
import sys, numpy as np, collections, json
p, s = int(sys.argv[1]), int(sys.argv[2]); q = 1 << s; a = q // 2 if p != 3 else 1; OUT = sys.argv[3]
gl, gr = a / p, (a + 1) / p
# kernel tables
NG = 1 << 20; z = (np.arange(NG + 1) / NG)
dd = np.minimum(z, 1 - z); f = np.maximum(0, 1 / p - dd) - 1 / p ** 2
H = np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2) / NG])            # H(z) = int_0^z f
I = H[-1]                                                                  # = 0 up to rounding (f has zero mean)
G = np.concatenate([[0], np.cumsum((H[1:] + H[:-1]) / 2) / NG])            # G(z) = int_0^z H on [0,1]
IH = G[-1]                                                                 # int_0^1 H
def Gfull(x):                                                              # G(n + r) = n*IH + G(r)   (H periodic since I = 0)
    n = np.floor(x); r = x - n; idx = r * NG; i0 = np.minimum(idx.astype(np.int64), NG - 1); w = idx - i0
    return n * IH + G[i0] * (1 - w) + G[i0 + 1] * w
def surv(u, L):
    e = u + L; tot = np.zeros_like(u)
    for k in (-1, 0, 1, 2):
        lo = np.maximum(u, k + gr); hi = np.minimum(e, k + 1 + gl); tot += np.clip(hi - lo, 0, None)
    return tot
acc = collections.Counter(); snaps = []; fresh = collections.Counter(); spaceh = np.zeros(200)
def process(t, P):
    P.sort(key=lambda r: (r[0], r[1]))
    ip = [r[0] for r in P]; u0 = np.array([r[1] for r in P]); L = np.array([r[2] for r in P]); aL = np.array([r[3] for r in P]); aR = np.array([r[4] for r in P])
    N = len(P)
    S = np.stack([surv((u0 + j / q) % 1.0, L) for j in range(q)], axis=1); Sc = S - S.mean(1, keepdims=True)
    var = (Sc ** 2).mean(1); V = var.sum(); tot = (Sc.sum(0) ** 2).mean()
    nb = 2 * (Sc[1:] * Sc[:-1]).mean(1).sum(); far = tot - V - nb
    # kernel (continuous phase)
    dip = [ip[i + 1] - ip[i] for i in range(N - 1)]
    gapw = (u0[1:] - u0[:-1] - L[:-1]) % 1.0          # the kernel is period-1 in the space S, so S mod 1 is exact enough
    absS = np.array([min(d, 3) for d in dip], dtype=float) + u0[1:] - u0[:-1] - L[:-1]   # absolute space, capped (histogram only)
    A, B, Sp = L[:-1], L[1:], gapw
    kc = Gfull(A + Sp + B) - Gfull(A + Sp) - Gfull(Sp + B) + Gfull(Sp)
    kv = 2 * Gfull(L)
    r = Sp % 1.0; nr = np.minimum(r, 1 - r)
    bite = nr < 1 / p - 1 / p ** 2; reso = (~bite) & (r > 0.5)
    seesaw = (~bite) & (r <= 0.5)
    acc['V'] += V; acc['tot'] += tot; acc['nb'] += nb; acc['far'] += far; acc['KV'] += kv.sum(); acc['KC'] += 2 * kc.sum()
    acc['KC_bite'] += 2 * kc[bite].sum(); acc['KC_see'] += 2 * kc[seesaw].sum(); acc['KC_reso'] += 2 * kc[reso].sum()
    acc['n_bite'] += bite.sum(); acc['n_see'] += seesaw.sum(); acc['n_reso'] += reso.sum(); acc['npairs'] += N - 1; acc['snaps'] += 1; acc['pieces'] += N
    for i in np.nonzero((aL == 1) | (aR == 1))[0]: fresh[round(L[i], 6)] += 1
    np.add.at(spaceh, np.minimum((np.clip(absS, 0, 1.999) * 100).astype(int), 199), 1)
    snaps.append((t, N, V, nb, far, tot))
cur_t = None; P = []
for ln in sys.stdin:
    fld = ln.split()
    if not fld or fld[0] != 'D': continue
    t = int(fld[1])
    if cur_t is not None and t != cur_t: process(cur_t, P); P = []
    cur_t = t; e1, e2 = int(fld[2]), int(fld[3]); Hh = int(fld[4], 16); ML, aLv, MR, aRv = int(fld[5], 16), int(fld[6]), int(fld[7], 16), int(fld[8])
    den = 1 << (s * aLv); ipv = p ** e1 * q ** e2 * Hh + (ML >> (s * aLv)); u = (ML & (den - 1)) / den
    e = max(aLv, aRv); lnum = (MR << (s * (e - aRv))) - (ML << (s * (e - aLv)))
    Lst = lnum / float(1 << (s * e)) if s * e < 1000 else float(lnum >> (s * e - 200)) / 2.0 ** 200
    P.append((ipv, u, Lst, aLv, aRv))
    if len(snaps) and len(snaps) % 50 == 0 and not P[1:]: open(OUT + '.prog', 'w').write(f'{len(snaps)} {cur_t}\n')
if P: process(cur_t, P)
np.save(OUT + '_snaps.npy', np.array(snaps, dtype=float))
json.dump({'acc': {k: float(v) for k, v in acc.items()}, 'fresh_top': fresh.most_common(40), 'fresh_n': sum(fresh.values()), 'spaceh': spaceh.tolist(), 'kernel_I': float(I), 'kernel_IH': float(IH)}, open(OUT + '.json', 'w'))
print('done', acc['snaps'])
