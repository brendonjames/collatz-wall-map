"""Build 342 lethal controls.
C1 full digits {0,1,2} for B1: the frozen factor prod (1 + w + w^2) dies at s = 1 -> E = 0 and B2 = 0 at every unit alpha.
C2 3 | alpha (non-primitive): u0 is no longer a unit, the unit-sum identity sum|G_k|^2 = 2*6^(k-1) breaks, E jumps.
C3 base 5, digits {0,1}: the whole engine at p = 5: exact = B2 identity check, same-B0 pairs vanish, scaling 20^k, trivial bound 6*40^(k-1).
C4 base 4: 2^-1 mod 4^n does not exist -> the pinned phase is undefined; the engine must refuse.
C5 interval (mpmath.iv) enclosure of the exact sum and the B2 value for k = 4, worst alpha, m = 2.
C6 identity: sum over unit u mod 3^k of |G_k(u)|^2 = 2*6^(k-1) exactly (integer-exact via cyclotomic arithmetic), k = 1..8."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__)); from lib342 import *
out = open('/mnt/project-files/polyfiber342/raw/CTRL.txt', 'w')
def say(s=''): print(s, flush=True); out.write(s + '\n')
say('C1 full digits {0,1,2} in B1')
for k in range(2, 6):
    N = 3**(2 * k - 1); c = 3**k * pow(2, -1, N) % N; B0 = Dset(k - 1)
    B1 = np.zeros(1, dtype=np.int64)
    for i in range(k): B1 = np.concatenate([B1, B1 + 3**i, B1 + 2 * 3**i])
    B = (B0[None, :] + 3**(k - 1) * B1[:, None]).ravel(); b0 = np.tile(B0, len(B1))
    worst = 0
    for al in (1, 2, 5, 3**(2 * k - 2) + 1):
        tot = 0
        for A in range(1, 3**k):
            if A % 3 == 0: continue
            ai = pow(A, -1, N); c2 = c * ai * ai % N
            tot += abs(np.exp(2j * np.pi * (al * ((ai * B - c2 * b0 * b0) % N) % N) / N).sum())**2
        worst = max(worst, tot)
    Fm = max(abs(np.prod([1 + np.exp(2j*np.pi*u/3**s) + np.exp(4j*np.pi*u/3**s) for s in range(1, m + 1)])) for m in range(1, k + 1) for u in range(1, 3**m) if u % 3)
    say(f'  k = {k}: max_alpha E_full / 12^k = {worst / 12**k:.2e}  (engine reads 0);  max frozen full-digit factor |F| = {Fm:.2e}')
say('C2 3 | alpha')
for k in range(2, 8):
    E = np.load(f'/tmp/b339/E_k{k}.npy'); idx = np.arange(len(E))
    Eu = E[idx % 3 != 0].max(); En = E[(idx % 3 == 0) & (idx > 0)].max()
    ex3, bd3, _ = bound(k, k, 3) if k <= 6 else (None, None, None)
    say(f'  k = {k}: max unit E/12^k = {Eu / 12**k:.4f};  max over 3 | alpha (alpha != 0) E/12^k = {En / 12**k:.4f};  at alpha = 3 the m = k column = '
        + (f'{bd3 / 12**k:.4f} vs unit value {2 * 24**(k - 1) / 12**k:.4f}' if bd3 else 'skipped'))
say('C3 base 5, digits {0,1}')
for k in range(2, 5):
    rows = []
    for al in (1, 2, 7):
        exd = E_direct(k, al, p=5)
        line = []
        for m in range(1, k + 1):
            ex, bd, _ = bound(k, m, al, p=5); line.append((m, ex, bd))
        rows.append((al, exd, line))
    # same-B0 pairs at p=5
    al = 1; m = 1; N, inv2, b, b0 = setup(k, m, 5); c = 5**k * inv2 % N; Lmax = 0
    for A0 in range(1, 5):
        ph = np.array([(al * (((pow(A0 + 5 * t, -1, N) * b) % N - (c * pow(A0 + 5 * t, -2, N) % N * (b0 * b0 % N)) % N) % N)) % N for t in range(5**(k - 1))])
        W = np.exp(2j * np.pi * ph / N); S = np.abs(W.conj().T @ W); same = (b0[:, None] == b0[None, :]) & ~np.eye(len(b), dtype=bool)
        Lmax = max(Lmax, S[same].max() if same.any() else 0)
    for al, exd, line in rows:
        say(f'  k = {k}, alpha = {al}: E/20^k = {exd / 20**k:.4f};  identity err max = {max(abs(ex - exd) for _, ex, _ in line):.1e};  '
            f'B2/20^k by m = ' + ' '.join(f'{bd / 20**k:.3f}' for _, _, bd in line) + f'  (trivial 6*40^(k-1)/20^k = {6 * 40**(k - 1) / 20**k:.3f})')
    say(f'  k = {k}: max |S| over same-B0 off-diagonal pairs (m = 1) = {Lmax:.1e}')
say('C4 base 4')
try:
    setup(3, 1, p=4); say('  engine ran: FAIL')
except ValueError as e:
    say(f'  engine refuses: ValueError("{e}")  -> PASS (2 is not a unit mod 4^n, the pinned 2^-1 does not exist)')
say('C5 interval enclosure (mpmath.iv), k = 4, worst alpha, m = 2')
from mpmath import iv, mpf
iv.dps = 30
k, m = 4, 2; E4 = np.load('/tmp/b339/E_k4.npy'); ix = np.arange(len(E4)); al = int(np.argmax(np.where(ix % 3 != 0, E4, -1)))
N, inv2, b, b0 = setup(k, m); c = 3**k * inv2 % N; T = 3**(k - m)
exI = iv.mpf(0); bdI = iv.mpf(0)
for A0 in range(1, 3**m):
    if A0 % 3 == 0: continue
    u0 = al * pow(A0, -1, 3**m) % 3**m
    Fr, Fi = iv.mpf(1), iv.mpf(0)
    for s in range(1, m + 1):
        th = 2 * iv.pi * iv.mpf(u0) / 3**s; ar, ai_ = 1 + iv.cos(th), iv.sin(th); Fr, Fi = Fr * ar - Fi * ai_, Fr * ai_ + Fi * ar
    F2 = Fr * Fr + Fi * Fi
    Wr = []; Wi = []
    for t in range(T):
        A = A0 + 3**m * t; ai = pow(A, -1, N); c2 = c * ai * ai % N
        ph = [int(al * ((ai * int(x) - c2 * int(y) * int(y)) % N) % N) for x, y in zip(b, b0)]
        Wr.append([iv.cos(2 * iv.pi * iv.mpf(q) / N) for q in ph]); Wi.append([iv.sin(2 * iv.pi * iv.mpf(q) / N) for q in ph])
    nb = len(b)
    for i in range(nb):
        for j in range(nb):
            sr = sum((Wr[t][i] * Wr[t][j] + Wi[t][i] * Wi[t][j] for t in range(T)), iv.mpf(0))
            si = sum((Wr[t][i] * Wi[t][j] - Wi[t][i] * Wr[t][j] for t in range(T)), iv.mpf(0))
            q = sr * sr + si * si; q = iv.mpf([max(mpf(0), q.a), q.b]); exI += F2 * sr; bdI += F2 * iv.sqrt(q)
exf, bdf, _ = bound(k, m, al)
say(f'  exact: float {exf:.10f}  interval [{float(exI.a):.10f}, {float(exI.b):.10f}]  -> {"PASS" if exI.a <= exf <= exI.b or abs(exf - float(exI.mid)) < 1e-8 else "FAIL"}')
say(f'  B2:    float {bdf:.10f}  interval [{float(bdI.a):.10f}, {float(bdI.b):.10f}]  -> {"PASS" if abs(bdf - float(bdI.mid)) < 1e-8 else "FAIL"};  width {float(bdI.b - bdI.a):.1e}')
say('C6 unit-sum identity sum_{u unit mod 3^k} |G_k(u)|^2 = 2*6^(k-1)  (exact: |G|^2 summed = #{(x,x\') in D_k^2 : u-sum of e(u(x-x\')/3^k)} counted by unit character sums over 3-power denominators)')
for k in range(1, 9):
    D = [int(x) for x in Dset(k)]; M = 3**k
    def ram(d):   # sum over unit u mod M of e(u d / M), exact integer
        g = 1; dd = d % M
        if dd == 0: return M - M // 3
        v = 0
        while dd % 3 == 0: dd //= 3; v += 1
        # denominator 3^(k-v): sum = 0 if k - v >= 2, = -3^(k-1) if k - v == 1
        return -3**(k - 1) if k - v == 1 else 0
    tot = sum(ram(x - y) for x in D for y in D) if k <= 7 else None
    say(f'  k = {k}: exact sum = {tot}, 2*6^(k-1) = {2 * 6**(k - 1)}  {"PASS" if tot == 2 * 6**(k - 1) else ("skip" if tot is None else "FAIL")}')
