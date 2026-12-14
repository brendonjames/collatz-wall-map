"""Build 407 P0.2 + E1: the 32 x 256 tilted pushforward, its frequency-selection law, block norms, multi-step norms, and the mode decay on the tree.
pi_{n+1} mod 2^K = T_h^{(K)} pi_n mod 2^(K+3), T(v, u) = sum_{children t of u} rho^S(t) 1[step(u + t h) = v mod 2^K], h = P^n mod 2^(K+3).
Cyclic coordinates: hat f(q) = sum_u f(u) e(q u / 2^K).  Selection law (PROVED): hat pi_{n+1}(q) = sum_{r<8} a_{q,r}(h) hat pi_n(P q + 2^K r),
a_{q,r} = (1/8) sum_{w<8} phi_q(w) e(-r w/8),  phi_q(w) = sum_t rho^S(t) e(q (P t h + e)/2^(K+3)),  (t, e) fixed by w = u mod 8."""
import sys, os, json, numpy as np
from fractions import Fraction as F
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib407 import MACH, coin, S2, phases
from treeio407 import pit
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../raw/')
L = []; JS = {}
def say(s): print(s, flush=True); L.append(s)
def Tmat(m, h, K):
    P, step = MACH[m]; N = 1 << K; T = np.zeros((N, 8 * N))
    Tx = [[F(0)] * (8 * N) for _ in range(N)]
    for u in range(8 * N):
        c = coin(u, h)
        for q in (0, 1):
            t = c + 4 * q; v = step(u + t * h) % N; Tx[v][u] += F(1, 2**S2(t)); T[v, u] += 2.0**-S2(t)
    return T, Tx
EPS = 1e-9
for m in ('B32', 'B32P', 'B52'):
    P = MACH[m][0]; JS[m] = {}
    say(f'=== {m} (P = {P})')
    # 1. exact transfer on the tree, K = 5 (from mod 256) and K = 8 (from mod 2048)
    bad = 0; tot = 0
    for K in (5, 8):
        for n in range(0, 28):
            h = pow(P, n, 1 << (K + 3)); _, Tx = Tmat(m, h, K) if (K == 5 or n % 1 == 0) else (None, None)
            src = pit(m, n, K + 3); dst = pit(m, n + 1, K)
            img = [sum(Tx[v][u] * src[u] for u in range(len(src)) if Tx[v][u]) for v in range(1 << K)]
            tot += 1; bad += any(img[v] != dst[v] for v in range(1 << K))
    say(f'  exact transfer pi_(n+1) mod 2^K = T pi_n mod 2^(K+3), K = 5 and 8, n = 0..27: {tot} exact vector identities, {bad} failures')
    # 2. selection law and block norms, K = 5, all 32 phases mod 256
    ph = phases(m, 8); viol = 0; l1 = np.zeros((len(ph), 32)); l2 = np.zeros((len(ph), 32)); a00 = set()
    for i, h in enumerate(ph):
        T, _ = Tmat(m, h, 5)
        That = np.exp(2j * np.pi * np.outer(np.arange(32), np.arange(32)) / 32) @ T @ np.exp(-2j * np.pi * np.outer(np.arange(256), np.arange(256)) / 256) / 256
        # That[q, q'] = coefficient of hat pi_n(q') in hat pi_{n+1}(q)
        for q in range(32):
            for qq in range(256):
                if abs(That[q, qq]) > EPS and (qq - P * q) % 32: viol += 1
            blk = np.array([That[q, (P * q + 32 * r) % 256] for r in range(8)])
            l1[i, q] = np.abs(blk).sum(); l2[i, q] = np.sqrt((np.abs(blk)**2).sum())
        a00.add(round(That[0, 0].real, 12))
    say(f'  selection law: entries off q\' = {P}q mod 32 with |.| > 1e-9, all 32 x 256 entries, {len(ph)} phases: {viol}')
    say(f'  uniform mode a_(0,0) = {sorted(a00)} (27/32 = {27/32})')
    say('  per-frequency block norms (max over phases), in units of 27/32:')
    say('    q : ' + ' '.join(f'{q:5d}' for q in range(32)))
    say('    l1: ' + ' '.join(f'{l1[:, q].max() / (27/32):5.3f}' for q in range(32)))
    say('    l2: ' + ' '.join(f'{l2[:, q].max() / (27/32):5.3f}' for q in range(32)))
    say(f'  max over q != 0: l1 {l1[:, 1:].max() / (27/32):.4f}, l2 {l2[:, 1:].max() / (27/32):.4f};  min over q != 0 of the phase-max: l1 {l1[:, 1:].max(0).min() / (27/32):.4f}, l2 {l2[:, 1:].max(0).min() / (27/32):.4f}')
    JS[m]['l1'] = (l1.max(0) / (27 / 32)).tolist(); JS[m]['l2'] = (l2.max(0) / (27 / 32)).tolist()
    # 3. multi-step k = 1, 2, 3: coefficients of hat pi_{n+1}^(5)(q) on hat pi_{n+1-k}^(5+3k)(Q): l1 norm vs (27/32)^k; ghost value
    P_, step = MACH[m]
    for k in (1, 2, 3):
        Kb = 5 + 3 * k; N = 1 << Kb; u = np.arange(N, dtype=np.int64); worst = 0.0; best = 9.0; gh = {}
        phs = phases(m, Kb); sel = phs if len(phs) <= 256 else phs[::len(phs) // 256]
        for h in sel:
            # vectorized paths: arrays of (image, weight) per path
            ys = [(u.copy(), np.ones(N))]; hh = h
            for j in range(k):
                new = []
                for y, w in ys:
                    c = (3 - y - 0) % 4   # P^j h = 1 mod 4: least t with y + t h = 3 mod 4 is (3 - y) mod 4
                    for qd in (0, 1):
                        t = c + 4 * qd; yy = y + t * hh; e = np.where(yy % 8 == 3, 5, (9 if m == 'B32' else (-7 if m == 'B32P' else 1)))
                        st = (P_ * yy + e) >> 3
                        pop = np.array([S2(int(x)) for x in range(8)])[t]
                        new.append((st % (1 << (Kb - 3 * (j + 1))), w * 0.5**pop))
                ys = new; hh = hh * P_ % N
            for q in range(1, 32):
                f = np.zeros(N, dtype=complex)
                for y, w in ys: f += w * np.exp(2j * np.pi * q * (y % 32) / 32)
                A = np.fft.fft(f) / N; v = np.abs(A).sum() / (27 / 32)**k
                worst = max(worst, v); best = min(best, v)
        say(f'  k = {k}: l1 norm of the k-step coefficient vector / (27/32)^k over q = 1..31, {len(sel)} phases: max {worst:.4f}, min {best:.4f}')
        JS[m][f'k{k}'] = (worst, best)
    # 4. mode decay on the tree
    rows = []
    for n in range(1, 29):
        p = np.array([float(x) for x in pit(m, n, 5)]); ph5 = np.fft.fft(p) / p.sum()
        rows.append((n, float(np.abs(ph5[1:]).max()), float(np.abs(ph5[[q for q in range(1, 32) if q % 4]]).max()), float(np.abs(ph5[[8, 16, 24]]).max())))
    say('  mode decay on the tree: n, max_{q != 0} |hat pi_n(q)|, max over q not = 0 mod 4 (the modes D sees), max over q in {8,16,24} (the modes M sees)')
    for n, a, b, c in rows:
        if n % 2 == 0 or n in (17, 27): say(f'    n={n:2d}  {a:.5f}  {b:.5f}  {c:.5f}')
    JS[m]['modes'] = rows
json.dump(JS, open(R + 'E1_operator.json', 'w'), indent=1); open(R + 'E1_operator.txt', 'w').write('\n'.join(L) + '\n')
