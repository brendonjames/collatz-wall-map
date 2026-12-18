"""Build 459 E2: off-diagonal growth in j.  max over a sample of alpha of Tr K_g^2 / D (406's grouped Gram, low and top groupings),
k = 6..11, j = 1..min(6, k-2); also the normalized diagonal FL/sqrt2^(k-1) (the floor side).  Engine = cs427.py's chunked Gram with a
general j list (406's definitions; lib406.Dset read-only).  k <= 7 rows are cross-checked against 406's full-sweep maxima (j <= 4).
alpha sample per k: the k = 7 sweep's top alphas lifted (mod 3^13 -> mod 3^(2k-1)), 90760 and its lifts, and random units.
usage: e2_459.py OUTJSONL k nrand"""
import sys, json, time, numpy as np, re
sys.dont_write_bytecode = True; sys.path.insert(0, '/mnt/project-files/groupgram406/scripts')
from lib406 import Dset
outp = sys.argv[1]; k = int(sys.argv[2]); nrand = int(sys.argv[3])
N = 3 ** (2 * k - 1); M = 3 ** (k - 1); hh = pow(2, -1, M); T = 3 ** (k - 1)
B0 = Dset(k - 1); b0sq = (B0 * B0) % M; nB = len(B0); idx = np.arange(nB)
js = list(range(1, min(6, k - 2) + 1))
maps = {}
for j in js:
    r = k - 1 - j; maps[('low', j)] = idx & ((1 << r) - 1); maps[('top', j)] = idx >> j
seeds = set([90760])
for line in open('/mnt/project-files/groupgram406/raw/E2_sweep_k7.txt'):
    if 'top8' in line: seeds |= {int(a) for a in re.findall(r' (\d+):[0-9.]+', line.split('top8')[1])[:2]}
rng = np.random.default_rng(4590 + k)
alphas = sorted({(s + 3 ** 13 * int(rng.integers(0, max(1, N // 3 ** 13)))) % N if N > 3 ** 13 else s % N for s in seeds} | {int(x) for x in rng.integers(1, N, nrand)})
alphas = [a for a in alphas if a % 3]
for al in alphas:
    t0 = time.time(); acc = {}
    for A0 in (1, 2):
        K = {key: np.zeros((1 << (k - 1 - key[1]),) * 2, dtype=complex) for key in maps}; Dd = {key: 0.0 for key in maps}
        CH = max(1, (1 << 21) // nB)
        for c0 in range(0, T, CH):
            ts = np.arange(c0, min(T, c0 + CH))
            a = np.array([pow(int(A0 + 3 * t), -1, N) for t in ts], dtype=object)
            u = np.array([int(al * x % N) for x in a], dtype=np.int64)
            wq = np.array([int(al * hh * x * x % M) for x in a], dtype=np.int64)
            ph = np.exp(2j * np.pi * (((u[:, None] * B0[None, :]) % N) / N - ((wq[:, None] * b0sq[None, :]) % M) / M))
            uk = u % 3 ** k; G = np.ones(len(ts), dtype=complex)
            for i in range(k - 1): G *= 1 + np.exp(2j * np.pi * ((uk * 3 ** i) % 3 ** k) / 3 ** k)
            V = ph * G[:, None]
            for key, g in maps.items():
                ng = 1 << (k - 1 - key[1]); order = np.argsort(g, kind='stable')
                W = np.add.reduceat(V[:, order], np.searchsorted(g[order], np.arange(ng)), axis=1)
                K[key] += W.conj().T @ W; Dd[key] += float(((np.abs(W) ** 2).sum(axis=1) ** 2).sum())
        for key in maps:
            r = k - 1 - key[1]; tr = float((np.abs(K[key]) ** 2).sum())
            a_ = acc.setdefault(key, dict(CS=0.0, FL=0.0, ratio=[]))
            a_['CS'] += 2 ** r * tr ** 0.5 / 12 ** k; a_['FL'] += 2 ** r * Dd[key] ** 0.5 / 12 ** k; a_['ratio'].append(tr / Dd[key])
    rec = dict(k=k, alpha=al, sec=round(time.time() - t0, 1), rows={f'{kd}{j}': dict(CS=v['CS'], FLn=v['FL'] / 2 ** ((k - 1) / 2), ratio=max(v['ratio'])) for (kd, j), v in acc.items()})
    open(outp, 'a').write(json.dumps(rec) + '\n'); print(k, al, rec['sec'], flush=True)
