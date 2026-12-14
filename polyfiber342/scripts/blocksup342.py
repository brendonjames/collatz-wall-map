"""Build 342 E1c: the B0-block bound at m = 1 (and m = 2), streamed over t so it reaches k = 9.
For k <= 8: worst alpha of E_k plus 8 random unit alphas (sup reported).  k = 9: 6 random unit alphas + 3 lifts of the k = 8 worst alpha."""
import sys, os, json, numpy as np, time
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__)); from lib342 import *
def blk(arg):
    k, m, al = arg; t0 = time.time()
    N, inv2, b, b0 = setup(k, m); c = 3**k * inv2 % N; T = 3**(k - m); n0 = 2**(k - 1); b0sq = b0 * b0 % N
    bl = 0.0; ex = 0.0
    for A0 in range(1, 3**m):
        if A0 % 3 == 0: continue
        S = np.zeros((n0, n0), dtype=complex)
        for t0_ in range(0, T, 64):
            ts = range(t0_, min(T, t0_ + 64)); V = np.empty((len(ts), n0), dtype=complex)
            for r, t in enumerate(ts):
                ai = pow(A0 + 3**m * t, -1, N); c2 = c * ai % N * ai % N
                ph = (al * (((ai * b) % N - (c2 * b0sq) % N) % N)) % N
                V[r] = np.exp(2j * np.pi * ph / N).reshape(-1, n0).sum(axis=0)
            S += V.conj().T @ V
        F2 = abs(frozen(k, m, al, A0))**2; bl += F2 * np.abs(S).sum(); ex += F2 * S.sum().real
    return dict(k=k, m=m, alpha=al, BLK_12k=bl / 12**k, exact_12k=ex / 12**k, sec=round(time.time() - t0, 1))
if __name__ == '__main__':
    rng = np.random.default_rng(3421); tasks = []; worst = {}
    for k in range(2, 10):
        N = 3**(2 * k - 1)
        if k <= 8:
            E = np.load(f'/tmp/b339/E_k{k}.npy'); ix = np.arange(len(E)); w = int(np.argmax(np.where(ix % 3 != 0, E, -1))); worst[k] = w
            al = [w] + [int(x) for x in rng.integers(1, N, 8) if x % 3]
        else:
            w8 = worst[8]; al = [w8 + j * 3**15 for j in (0, 1, 2)] + [int(x) for x in rng.integers(1, N, 8) if x % 3][:6]
        for m in ((1, 2) if k <= 8 else (1,)):
            if m <= k: tasks += [(k, m, a) for a in al]
    tasks.sort(key=lambda x: -x[0])
    o = open('/mnt/project-files/polyfiber342/raw/BLOCKSUP.jsonl', 'w')
    with Pool(3) as p:
        for r in p.imap_unordered(blk, tasks):
            r['worstE'] = worst.get(r['k']) == r['alpha']; o.write(json.dumps(r) + '\n'); o.flush()
    print('done')
