"""E2b: grouped pairing bound CS_r = sum_A0 2^r sqrt(sum_{g,g'} |M_gg'|^2), M = grouped B0-Gram (low or top r trits), and its
t-diagonal floor 2^r sqrt(sum_t K_g(t,t)^2) with K_g(t,t) = sum_g |W_t(g)|^2.  Same alphas as NEST_k2_10.jsonl (worst-E / lifts)."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__)); from nest372 import Vmat, groups
fl = [json.loads(l) for l in open(os.path.join(os.path.dirname(__file__), '../raw/NEST_k2_10.jsonl'))]
res = {}
for x in fl:
    k, al = x['k'], x['alpha']
    if k < 3: continue
    rec = {}
    for A0 in (1, 2):
        V, G = Vmat(k, al, A0, direct=(k <= 6))
        for kind in ('low', 'top'):
            for r in range(k):
                g = groups(k, r, kind); ng = 1 << r
                P = np.zeros((V.shape[1], ng)); P[np.arange(V.shape[1]), g] = 1
                W = V @ P                                   # t x groups
                M = W.conj().T @ W
                cs = ng * np.sqrt((np.abs(M)**2).sum()); dg = ng * np.sqrt(((np.abs(W)**2).sum(axis=1)**2).sum())
                a = rec.setdefault((kind, r), [0.0, 0.0]); a[0] += cs; a[1] += dg
    for key, (cs, dg) in rec.items():
        res.setdefault((k, key), []).append((cs / 12**k, dg / 12**k))
L = []
for kind in ('low', 'top'):
    for j in (0, 1, 2, 3):
        row = []
        for k in range(3, 11):
            r = k - 1 - j
            if r < 0 or (k, (kind, r)) not in res: row.append(None); continue
            row.append(max(v[0] for v in res[(k, (kind, r))]))
        vals = [v for v in row if v]
        ks = [k for k, v in zip(range(3, 11), row) if v]
        lam = [12 * vals[i + 1] / vals[i] for i in range(len(vals) - 1)]
        tail = [l for kk, l in zip(ks[1:], lam) if kk >= 6]
        L.append(f'CS_{kind} j={j} (bundled trits): ' + ' '.join(f'{v:.4f}' if v else '-' for v in row) +
                 f'   Lambda k>=6 mean {np.mean(tail):.3f} per trit {(np.mean(tail)/32)**(1/6):.4f}')
open(os.path.join(os.path.dirname(__file__), '../raw/E2b_csgroup.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
