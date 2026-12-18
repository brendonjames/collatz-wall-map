#!/usr/bin/env python3
"""cs427.py -- E1: grouped pairing CS_r along GROWING bundles j = floor(k/4), floor(k/3), floor((k-1)/2), k up to 13.
Same quantities as 406 (lib406: V_t(B0), low/top groupings, D = sum_t K(t,t)^2, Tr K_g^2, CS_r = sum_A0 2^r sqrt(Tr)/12^k),
but computed in t-chunks so k = 12, 13 fit in memory: W rows are grouped on the fly and the 2^r x 2^r Gram W^H W is accumulated.
Reads 406's engine definitions (lib406.Dset); phases exact in integers, exponentials in float64.
usage: cs427.py k alpha OUTJSONL"""
import sys, os, json, time, numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, '/mnt/project-files/groupgram406/scripts')
from lib406 import Dset
k = int(sys.argv[1]); al0 = int(sys.argv[2]); outp = sys.argv[3]
N = 3**(2 * k - 1); M = 3**(k - 1); h = pow(2, -1, M); T = 3**(k - 1); al = al0 % N
B0 = Dset(k - 1); b0sq = (B0 * B0) % M; nB = len(B0)
js = sorted({k // 4, k // 3, (k - 1) // 2} | {0})
idx = np.arange(nB)
maps = {}
for j in js:
    r = k - 1 - j
    maps[('low', j)] = idx & ((1 << r) - 1)
    if j > 0: maps[('top', j)] = idx >> j
t0 = time.time(); acc = {}
for A0 in (1, 2):
    K = {key: np.zeros((1 << (k - 1 - key[1]),) * 2, dtype=complex) for key in maps}
    Dd = {key: 0.0 for key in maps}
    CH = max(1, (1 << 22) // nB)
    for c0 in range(0, T, CH):
        ts = np.arange(c0, min(T, c0 + CH))
        a = np.array([pow(int(A0 + 3 * t), -1, N) for t in ts], dtype=object)
        u = np.array([int(al * x % N) for x in a], dtype=np.int64)
        wq = np.array([int(al * h * x * x % M) for x in a], dtype=np.int64)
        ph = np.exp(2j * np.pi * (((u[:, None] * B0[None, :]) % N) / N - ((wq[:, None] * b0sq[None, :]) % M) / M))
        uk = u % 3**k; G = np.ones(len(ts), dtype=complex)
        for i in range(k - 1): G *= 1 + np.exp(2j * np.pi * ((uk * 3**i) % 3**k) / 3**k)
        V = ph * G[:, None]
        for key, g in maps.items():
            ng = 1 << (k - 1 - key[1]); W = np.zeros((len(ts), ng), dtype=complex)
            for col in range(ng): pass
            W = np.add.reduceat(V[:, np.argsort(g, kind='stable')], np.searchsorted(np.sort(g), np.arange(ng)), axis=1)
            K[key] += W.conj().T @ W; Dd[key] += float(((np.abs(W)**2).sum(axis=1)**2).sum())
    for key in maps:
        r = k - 1 - key[1]; tr = float((np.abs(K[key])**2).sum())
        a_ = acc.setdefault(key, dict(CS=0.0, FL=0.0, ratio=[]))
        a_['CS'] += 2**r * tr**0.5 / 12**k; a_['FL'] += 2**r * Dd[key]**0.5 / 12**k; a_['ratio'].append(tr / Dd[key])
rec = dict(k=k, alpha=al, sec=round(time.time() - t0, 1),
           rows={f'{kind}{j}': dict(CS=v['CS'], norm=v['CS'] / 2**((k - 1) / 2), FL=v['FL'], ratio=max(v['ratio'])) for (kind, j), v in acc.items()})
open(outp, 'a').write(json.dumps(rec) + '\n'); print(json.dumps(rec), flush=True)
