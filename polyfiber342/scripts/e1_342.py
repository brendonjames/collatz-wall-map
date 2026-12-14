"""Build 342 E1: fiber-pair (B2) bound for every m, k = 2..K, at the worst alpha of E_k plus a random unit sample.
Writes raw/E1.jsonl: k, m, alpha, exact (= E_k(alpha), cross-checked vs the 339 FFT arrays), B2 bound, B2/12^k, trivial (m=k) value."""
import sys, os, json, time, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__)); from lib342 import *
K = int(sys.argv[1]); NS = int(sys.argv[2]) if len(sys.argv) > 2 else 6
def job(arg):
    k, m, al = arg; t0 = time.time()
    ex, bd, per = bound(k, m, al)
    return dict(k=k, m=m, alpha=al, exact=ex, B2=bd, B2_12k=bd / 12**k, exact_12k=ex / 12**k, sec=round(time.time() - t0, 1),
                maxfiber_ratio=max(a / s if s > 0 else float('inf') for _, _, s, a in per))
if __name__ == '__main__':
    rng = np.random.default_rng(342)
    tasks = []; alphas = {}
    for k in range(2, K + 1):
        E = np.load(f'/tmp/b339/E_k{k}.npy'); idx = np.arange(len(E)); Eu = np.where(idx % 3 != 0, E, -1)
        aw = int(np.argmax(Eu)); N = 3**(2 * k - 1)
        sam = [aw] + [int(x) for x in rng.choice(idx[idx % 3 != 0][1:], NS, replace=False)]
        alphas[k] = dict(worst=aw, Ework=float(E[aw]), sample=sam, Fft={a: float(E[a]) for a in sam})
        for m in range(1, k + 1):
            for a in sam: tasks.append((k, m, a))
    tasks.sort(key=lambda x: -(3**(x[0] - x[1]) * 4**(2 * x[0] - 1 - x[1])))
    out = open('/mnt/project-files/polyfiber342/raw/E1.jsonl', 'w')
    with Pool(3) as p:
        for r in p.imap_unordered(job, tasks):
            r['fft'] = alphas[r['k']]['Fft'][r['alpha']]; r['worst'] = r['alpha'] == alphas[r['k']]['worst']
            out.write(json.dumps(r) + '\n'); out.flush()
    print('done')
