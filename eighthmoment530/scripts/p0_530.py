#!/usr/bin/env python3
"""Build 530 P0/E1: the t-resolved diagonal.  459's diagonal side, per A0 and grouping (low/top, j):
   D = sum_t ( sum_g |W_tg|^2 )^2,   W_tg = G_t * S_g(t),   S_g(t) = sum_(b in g) e(phase_tb),   FL = 2^r sqrt(D) / 12^k, r = k-1-j,
   FLn = (FL summed over A0 = 1, 2) / sqrt(2^(k-1))   (459's normalisation; engine = 459's e2 code, 406's Dset read-only).
Factorisation used here:  D = Gamma * 4^(k-1) * kappa^2  with
   Gamma = sum_t |G_t|^4   (alpha enters only through the class of alpha*A0^-1 mod 3: u = alpha a_t mod 3^k runs over one unit class),
   kappa^2 = |G|^4-weighted mean over t of (Q_t / 2^(k-1))^2,   Q_t = sum_g |S_g(t)|^2   (2^r groups of 2^j terms: random phases give Q ~ 2^(k-1)).
   So per A0:  FL / sqrt(2^(k-1)) = (sqrt(gamma) / 12) * kappa * 2^(-j),  gamma = Gamma / (3^(k-1) 6^(k-1)).
   Squaring step over the groups (mean^2 <= mean of squares): kappa^2 <= M4 := weighted mean over t and g of |S_g|^4 / 4^j;  the multiset-diagonal of |S_g|^4 alone gives 2 - 2^-j.
   Also the unweighted mean of (Q_t/2^(k-1))^2 (to see whether the |G|^4 weight correlates with Q).
usage: p0_530.py k OUT.jsonl alpha [alpha ...]"""
import sys, json, time
import numpy as np
sys.dont_write_bytecode = True; sys.path.insert(0, '/mnt/project-files/groupgram406/scripts')
from lib406 import Dset
k = int(sys.argv[1]); outp = sys.argv[2]; alphas = [int(a) for a in sys.argv[3:]]
N = 3 ** (2 * k - 1); M = 3 ** (k - 1); hh = pow(2, -1, M); T = 3 ** (k - 1)
B0 = Dset(k - 1); b0sq = (B0 * B0) % M; nB = len(B0); idx = np.arange(nB)
js = list(range(1, min(6, k - 2) + 1)); maps = {}
for j in js:
    r = k - 1 - j; maps[('low', j)] = idx & ((1 << r) - 1); maps[('top', j)] = idx >> j
prep = {}
for key, g in maps.items():
    ng = 1 << (k - 1 - key[1]); order = np.argsort(g, kind='stable'); prep[key] = (order, np.searchsorted(g[order], np.arange(ng)))
for al in alphas:
    t0 = time.time(); rec = dict(k=k, alpha=al, rows={})
    FLsum = {key: 0.0 for key in maps}; per = {}
    for A0 in (1, 2):
        Gam = 0.0; acc = {key: dict(D=0.0, kw=0.0, m4=0.0, ku=0.0) for key in maps}
        CH = max(1, (1 << 21) // nB)
        for c0 in range(0, T, CH):
            ts = np.arange(c0, min(T, c0 + CH))
            a = np.array([pow(int(A0 + 3 * t), -1, N) for t in ts], dtype=object)
            u = np.array([int(al * x % N) for x in a], dtype=np.int64)
            wq = np.array([int(al * hh * x * x % M) for x in a], dtype=np.int64)
            ph = np.exp(2j * np.pi * (((u[:, None] * B0[None, :]) % N) / N - ((wq[:, None] * b0sq[None, :]) % M) / M))
            uk = u % 3 ** k; G = np.ones(len(ts), dtype=complex)
            for i in range(k - 1): G *= 1 + np.exp(2j * np.pi * ((uk * 3 ** i) % 3 ** k) / 3 ** k)
            G2 = np.abs(G) ** 2; G4 = G2 ** 2; Gam += float(G4.sum())
            for key, (order, cut) in prep.items():
                S = np.add.reduceat(ph[:, order], cut, axis=1); aS2 = np.abs(S) ** 2
                Q = aS2.sum(axis=1); qn = Q / 2 ** (k - 1)
                acc[key]['D'] += float((G4 * Q ** 2).sum()); acc[key]['kw'] += float((G4 * qn ** 2).sum())
                acc[key]['m4'] += float((G4 * (aS2 ** 2).mean(axis=1)).sum()) / 4 ** key[1]; acc[key]['ku'] += float((qn ** 2).sum())
        gam = Gam / (3 ** (k - 1) * 6 ** (k - 1))
        for key, v in acc.items():
            r = k - 1 - key[1]; FL = 2 ** r * v['D'] ** 0.5 / 12 ** k; FLsum[key] += FL
            per.setdefault(f'{key[0]}{key[1]}', {})[A0] = dict(FLn_A0=FL / 2 ** ((k - 1) / 2), gamma=gam, kappa=(v['kw'] / Gam) ** 0.5, M4=v['m4'] / Gam,
                                                         kappa_unw=(v['ku'] / T) ** 0.5,
                                                         recon=(gam ** 0.5 / 12) * (v['kw'] / Gam) ** 0.5 * 2.0 ** (-key[1]))
    for key in maps:
        nm = f'{key[0]}{key[1]}'; rec['rows'][nm] = dict(FLn=FLsum[key] / 2 ** ((k - 1) / 2), A0={str(a): v for a, v in per[nm].items()})
    rec['sec'] = round(time.time() - t0, 1)
    open(outp, 'a').write(json.dumps(rec) + '\n')
    print(k, al, rec['sec'], ' '.join(f"{nm}:{v['FLn']:.5f}/k{v['A0']['1']['kappa']:.3f}" for nm, v in rec['rows'].items() if nm.startswith('low')), flush=True)
