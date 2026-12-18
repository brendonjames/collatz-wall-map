# Build 470 E1: a snapshot-free neighbour chain for the window tubes, pushed through 432's closed-form kernel.
# The model (no real orbit is ever read):
#   a family is a line of pieces  [len_0] space_0 [len_1] space_1 ...  ; each space is either SMALL (< 1, kept exactly)
#   or BIG (>= 1, kept as its fractional part plus a flag).
#   one step:  stretch every length and space by lam = p/q.  A BIG space's integer part I is unknown, and
#              lam*I = I + I/q (p = q + 1) shifts the phase by the digit d = I mod q / q: drawn fresh uniform (the age-lattice coin).
#              The first piece's phase is frac(lam*y + d/q) with its own fresh digit.
#   cut:       remove the open gaps (k + a/p, k + (a+1)/p); closed survivors stay; zero-length crumbs are dropped.
#              a piece split by a gap makes a sister pair with space exactly 1/p (= 1/q after the next stretch);
#              a piece fully swallowed makes its neighbours re-pair across it (spaces add, BIG if any part was BIG).
#   size:      the line is kept between NMIN and NMAX pieces by keeping a random contiguous half / gluing a copy behind a BIG space.
# Measurement (every step, on the stretched pre-cut line, exactly as 432's pc432.py does on real dumps):
#   KV = sum 2 G(len), KC = sum over neighbours 2 kc(A, S mod 1, B), family factor = 1 + KC / KV; band split bite / seesaw / resonance.
# usage: chain470.py NAME p q a T BURN NMIN NMAX SEED OUT
import sys, math, random, collections
sys.dont_write_bytecode = True
import numpy as np
NAME = sys.argv[1]; p, q, a = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
T, BURN, NMIN, NMAX, SEED = (int(x) for x in sys.argv[5:10]); OUT = sys.argv[10]
lam = p / q; g0, g1 = a / p, (a + 1) / p
rng = random.Random(SEED)
import os
CAPV = 2.0 ** int(os.environ.get('CAP', '40'))
MODE = os.environ.get('MODE', 'coin')   # coin: fresh digit for BIG spaces; carry: keep BIG spaces' real size (float) up to 2^40, coin beyond
out = []
def say(s): out.append(s); print(s, flush=True)
# ---- kernel tables (identical construction to pairchain432/scripts/pc432.py) ----
NG = 1 << 20; z = np.arange(NG + 1) / NG
dd = np.minimum(z, 1 - z); f = np.maximum(0, 1 / p - dd) - 1 / p ** 2
H = np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2) / NG]); I = H[-1]
G = np.concatenate([[0], np.cumsum((H[1:] + H[:-1]) / 2) / NG]); IH = G[-1]
def Gfull(x):
    n = np.floor(x); r = x - n; idx = r * NG; i0 = np.minimum(idx.astype(np.int64), NG - 1); w = idx - i0
    return n * IH + G[i0] * (1 - w) + G[i0 + 1] * w
# ---- the line ----
# start: one long piece of length 1 at phase 0 (a fresh family), as the tube's first cell would be
L = [float(os.environ.get('L0', '1.0'))]; Sf = []; Big = []; y0 = 0.0
acc = collections.Counter(); PER = []; hist_len = collections.Counter(); spaceS = np.zeros(100)
def step(t):
    global L, Sf, Big, y0
    n = len(L)
    Ls = [lam * l for l in L]
    Ss = []
    for i in range(n - 1):
        if Big[i] and (MODE == 'coin' or Sf[i] < 1.0): Ss.append((lam * (Sf[i] % 1.0) + rng.randrange(q) / q) % 1.0)
        else: Ss.append(lam * Sf[i])
    u = (lam * y0 + rng.randrange(q) / q) % 1.0
    if t >= BURN and n >= 2:
        A = np.array(Ls[:-1]); B = np.array(Ls[1:]); S = np.array(Ss) % 1.0
        kc = Gfull(A + S + B) - Gfull(A + S) - Gfull(S + B) + Gfull(S)
        kv = 2 * Gfull(np.array(Ls))
        r = S; nr = np.minimum(r, 1 - r); bite = nr < 1 / p - 1 / p ** 2; reso = (~bite) & (r > 0.5); see = (~bite) & (r <= 0.5)
        acc['KV'] += kv.sum(); acc['KC'] += 2 * kc.sum(); PER.append((t, n, 1 + 2 * kc.sum() / kv.sum() if kv.sum() > 0 else float('nan')))
        acc['KC_bite'] += 2 * kc[bite].sum(); acc['KC_see'] += 2 * kc[see].sum(); acc['KC_reso'] += 2 * kc[reso].sum()
        acc['n_bite'] += int(bite.sum()); acc['n_see'] += int(see.sum()); acc['n_reso'] += int(reso.sum())
        acc['pairs'] += n - 1; acc['pieces'] += n; acc['snaps'] += 1
        np.add.at(spaceS, (S * 100).astype(int) % 100, 1)
    # walk the line in absolute coordinates (BIG spaces folded: only the fractional part matters, +1 keeps order)
    x = u; surv = []   # (start, end, bigbefore)
    pend_big = False; first = True
    for i in range(n):
        s, e = x, x + Ls[i]
        k0 = math.floor(s) - 1; k1 = math.floor(e) + 1
        cur = s
        pieces = []
        for k in range(k0, k1 + 1):
            lo, hi = k + g0, k + g1
            if hi <= cur or lo >= e: continue
            if lo > cur: pieces.append((cur, lo))
            cur = max(cur, hi)
        if cur < e: pieces.append((cur, e))
        for (ps, pe) in pieces:
            if pe - ps > 1e-13:
                surv.append((ps, pe, pend_big)); pend_big = False
        if i < n - 1:
            if Big[i] and (MODE == 'coin' or Sf[i] < 1.0):
                pend_big = True; x = math.floor(e) + 1 + ((e % 1.0) + Ss[i]) % 1.0
                if x <= e: x += 1
            else:
                x = e + Ss[i]
    if not surv: return False
    nl = []; nS = []; nB = []
    for j, (ps, pe, bb) in enumerate(surv):
        nl.append(pe - ps)
        if j:
            sp = ps - surv[j - 1][1]; big = bb or sp >= 1.0
            if MODE == 'carry' and big and sp < CAPV and not bb: nS.append(sp)          # exact size kept
            else: nS.append(sp % 1.0 if big else sp)
            nB.append(big)
    y0 = surv[0][0] % 1.0
    L, Sf, Big = nl, nS, nB
    for l in nl[:50]: hist_len[round(l, 6)] += 1
    # size control
    if len(L) > NMAX:
        h = NMAX // 2; st = rng.randrange(len(L) - h + 1)
        L = L[st:st + h]; Sf = Sf[st:st + h - 1]; Big = Big[st:st + h - 1]
    while len(L) < NMIN:
        Sf = Sf + [rng.random()] + Sf; Big = Big + [True] + Big; L = L + L
    return True
for t in range(T):
    if not step(t): say(f'{NAME}: line went extinct at step {t}'); break
fac = 1 + acc['KC'] / acc['KV']
say(f'{NAME} [mode {MODE}, cap 2^{int(math.log2(CAPV))}] (p, q, a) = ({p}, {q}, {a}), lam = {p}/{q}: steps {T} (burn {BURN}), line size {NMIN}..{NMAX}, seed {SEED}')
say(f'   snapshots {acc["snaps"]}, mean pieces {acc["pieces"] / max(1, acc["snaps"]):.0f}, neighbour pairs {acc["pairs"]}')
say(f'   FAMILY FACTOR (kernel, model geometry) = {fac:.4f}')
say(f'   band shares of (factor - 1): bite {acc["KC_bite"] / acc["KV"]:+.4f} ({acc["n_bite"]} pairs), seesaw {acc["KC_see"] / acc["KV"]:+.4f} ({acc["n_see"]}), resonance {acc["KC_reso"] / acc["KV"]:+.4f} ({acc["n_reso"]})')
say('   per-step factor (first 12 measured steps): ' + ', '.join(f'{t}:{v:.4f}(n={n})' for t, n, v in PER[:12]))
top = ', '.join(f'{l}:{c}' for l, c in hist_len.most_common(8))
say(f'   commonest piece lengths (post-cut, first 50 per step): {top}')
open(OUT, 'w').write('\n'.join(out) + '\n')
