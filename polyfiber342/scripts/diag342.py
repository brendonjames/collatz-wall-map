"""Build 342 E1 diagnosis: where the fiber-pair mass sits.  For (k, m) at the worst alpha, split sum_A0 |F|^2 sum_{b,b'} |S(b,b')| by
 class D (b = b'), class L (same B0, different B1low: the t-sum is a pure full-period linear sum when 2m >= k -> exactly 0),
 class X_j (B0 != B0', j = v3(B0 - B0')).  Reports mass/12^k, pair count, mean |S|/T and mean |S|/sqrt(T)."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__)); from lib342 import *
def v3(x):
    x = abs(int(x)); j = 0
    while x and x % 3 == 0: x //= 3; j += 1
    return j
def run(k, m, al):
    N, inv2, b, b0 = setup(k, m); c = 3**k * inv2 % N; T = 3**(k - m)
    nb = len(b); cls = np.empty((nb, nb), dtype=np.int64)
    for i in range(nb):
        for j in range(nb):
            cls[i, j] = -2 if i == j else (-1 if b0[i] == b0[j] else v3(b0[i] - b0[j]))
    keys = sorted(set(cls.ravel().tolist())); mass = {q: 0.0 for q in keys}; cnt = {q: 0 for q in keys}; sabs = {q: 0.0 for q in keys}
    for A0 in range(1, 3**m):
        if A0 % 3 == 0: continue
        ph = np.empty((T, nb), dtype=np.int64)
        for t in range(T):
            ai = pow(A0 + 3**m * t, -1, N); c2 = c * ai % N * ai % N
            ph[t] = (al * (((ai * b) % N - (c2 * (b0 * b0 % N)) % N) % N)) % N
        W = np.exp(2j * np.pi * ph / N); S = np.abs(W.conj().T @ W); F2 = abs(frozen(k, m, al, A0))**2
        for q in keys:
            sel = cls == q; mass[q] += F2 * S[sel].sum(); cnt[q] += int(sel.sum()); sabs[q] += S[sel].sum()
    name = lambda q: 'D(b=b)' if q == -2 else ('L(sameB0)' if q == -1 else f'X_{q}')
    tot = sum(mass.values())
    return {name(q): dict(mass_12k=mass[q] / 12**k, share=mass[q] / tot, pairs=cnt[q], mean_S_over_T=sabs[q] / cnt[q] / T,
                          mean_S_over_sqrtT=sabs[q] / cnt[q] / T**0.5) for q in keys}, tot / 12**k
if __name__ == '__main__':
    o = open('/mnt/project-files/polyfiber342/raw/DIAG.txt', 'w')
    for k, m in [(5, 3), (6, 4), (6, 3), (7, 5), (7, 4)]:
        E = np.load(f'/tmp/b339/E_k{k}.npy'); idx = np.arange(len(E)); al = int(np.argmax(np.where(idx % 3 != 0, E, -1)))
        r, tot = run(k, m, al)
        s = f'k={k} m={m} alpha={al} B2/12^k={tot:.4f}\n' + '\n'.join(f'   {n:10s} mass/12^k={v["mass_12k"]:.4f} share={v["share"]:.3f} pairs={v["pairs"]} <|S|>/T={v["mean_S_over_T"]:.4f} <|S|>/sqrtT={v["mean_S_over_sqrtT"]:.3f}' for n, v in r.items())
        print(s, flush=True); o.write(s + '\n')
