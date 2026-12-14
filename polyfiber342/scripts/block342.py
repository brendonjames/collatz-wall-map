"""Build 342 E1b: the B0-block pair bound.  Inside each fiber first sum the B1low digits coherently: V_t(B0) = sum_{B1low} W[t, B0 + 3^(k-1) B1low]
(= the unfrozen part of G times the B0 phase), then pay |.| only on B0-pairs:  BLK = sum_A0 |F|^2 sum_{B0,B0'} |sum_t V_t(B0) conj V_t(B0')|.
Same B0-blocks are exact (the same-B0 zero lemma makes the diagonal block = T 2^(k-m) per B0).  Worst alpha, k = 2..7, every m."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__)); from lib342 import *
o = open('/mnt/project-files/polyfiber342/raw/BLOCK.jsonl', 'w')
for k in range(2, 8):
    E = np.load(f'/tmp/b339/E_k{k}.npy'); ix = np.arange(len(E)); al = int(np.argmax(np.where(ix % 3 != 0, E, -1)))
    row = {}
    for m in range(1, k + 1):
        N, inv2, b, b0 = setup(k, m); c = 3**k * inv2 % N; T = 3**(k - m); n0 = 2**(k - 1)
        blk = 0.0; ex = 0.0
        for A0 in range(1, 3**m):
            if A0 % 3: pass
            else: continue
            ph = np.empty((T, len(b)), dtype=np.int64)
            for t in range(T):
                ai = pow(A0 + 3**m * t, -1, N); c2 = c * ai % N * ai % N
                ph[t] = (al * (((ai * b) % N - (c2 * (b0 * b0 % N)) % N) % N)) % N
            W = np.exp(2j * np.pi * ph / N)
            V = W.reshape(T, -1, n0).sum(axis=1)          # b ordered as B1low-major, B0-minor
            S = V.conj().T @ V; F2 = abs(frozen(k, m, al, A0))**2
            blk += F2 * np.abs(S).sum(); ex += F2 * S.sum().real
        row[m] = blk / 12**k
        o.write(json.dumps(dict(k=k, m=m, alpha=al, BLK_12k=blk / 12**k, exact_12k=ex / 12**k)) + '\n'); o.flush()
    print(k, 'E/12^k=%.4f' % (E[al] / 12**k), ' '.join('m%d:%.3f' % (m, v) for m, v in row.items()), flush=True)
