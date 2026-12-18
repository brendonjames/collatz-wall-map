#!/usr/bin/env python3
"""Build 496 E1 + E2 analysis.  Reads raw/E1_m{98,54,74}_counts.txt and the per-12-digit-prefix tables.
E1: law check on every B, the free tilt y_B, and the prefix-split tilts (2- and 4-digit prefixes) for the three
    mod-4 characters par (+,-,+,-), bit1 (+,+,-,-), prod (+,-,-,+), sorted into mirror-even and mirror-odd channels.
E2: sigma_prefix(B) against ||(p/q)^B|| (exact distance to Z and to the nearest a/k, k <= 4), rank correlation with a
    seeded permutation test.  Writes raw/E1_tilts.txt, raw/E1_hidden.txt, raw/E2_corr.txt, raw/E1_summary.json."""
import sys, os, math, json
sys.dont_write_bytecode = True
import numpy as np
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
F = 12
MACH = {'9/8': (98, 9, 8, (3, 7)), '5/4': (54, 5, 4, (1, 3)), '7/4': (74, 7, 4, (1, 3))}
CH = {'par': np.array([1, -1, 1, -1]), 'bit1': np.array([1, 1, -1, -1]), 'prod': np.array([1, -1, -1, 1])}
def even_char(nm, B):
    # the character left free by the mirror (the one that is even under r -> K - r mod 4, K = p^B + c)
    if nm == '9/8': return 'prod'
    if nm == '5/4': return 'bit1'
    return 'bit1' if B % 2 == 0 else 'prod'
def closed(nm, B, n):
    h = 2 ** (B - 2)
    if nm == '9/8':
        x = n[0] - h - 1; return x, list(n) == [h + x + 1, h - x, h - x, h + x - 1]
    if nm == '5/4' or B % 2 == 0:
        y = n[1] - h; return y, list(n) == [h + y + 1, h + y, h - y, h - y - 1]
    y = n[3] - h; return y, list(n) == [h + y + 1, h - y - 1, h - y, h + y]
def dist(x):  # exact distances of a Fraction to Z and to the nearest a/k, k <= 4
    d1 = abs(x - round(x))
    dk = min(abs(x - Fr(round(x * k), k)) for k in (1, 2, 3, 4))
    return d1, dk
def label(i, k, D):
    return ''.join(str(D[(i >> (k - 1 - t)) & 1]) for t in range(k))
res = {}; T = open(os.path.join(RAW, 'E1_tilts.txt'), 'w'); H = open(os.path.join(RAW, 'E1_hidden.txt'), 'w')
def PT(f, s): print(s, flush=True); f.write(s + '\n')
for nm, (code, p, q, D) in MACH.items():
    rows = {}
    for l in open(os.path.join(RAW, f'E1_m{code}_counts.txt')):
        a = l.split(); rows[int(a[1])] = [int(v) for v in a[2:6]]
    BMAX = max(rows)
    PRE = np.fromfile(os.path.join(RAW, f'E1_m{code}_prefix.bin'), dtype=np.uint64).reshape(1 << F, BMAX + 1, 4).astype(np.int64)
    PT(T, f'=== machine {nm}: B, counts n0..n3, closed form ok, free tilt y_B, y_B/sqrt(2^B), free channel')
    r = res[nm] = {'y': {}, 'law': True, 'sig_even': {}, 'sig_odd': {}, 'H2': {}, 'H4': {}, 'split2': {}, 'q': {}}
    for B in range(2, BMAX + 1):
        n = rows[B]; assert sum(n) == 2 ** B
        y, ok = closed(nm, B, n); r['law'] &= ok; r['y'][B] = y
        PT(T, f'{nm} B={B:2d} {n} {ok} y={y:+d} ({y / math.sqrt(2 ** B):+.3f}) free={even_char(nm, B)}')
        x = Fr(p ** B, q ** B); d1, dk = dist(x); r['q'][B] = (float(x), float(d1), float(dk))
        if B < F + 2: continue
        ev = even_char(nm, B); odd = [c for c in CH if c != ev]
        coin12 = math.sqrt(2 ** (B - F))
        S12 = {c: PRE[:, B, :] @ CH[c] for c in CH}
        r['sig_even'][B] = float(S12[ev].std() / coin12)
        r['sig_odd'][B] = float(math.sqrt(np.mean([S12[c].std() ** 2 for c in odd])) / coin12)
        S2 = {c: S12[c].reshape(4, -1).sum(axis=1) for c in CH}
        S4 = {c: S12[c].reshape(16, -1).sum(axis=1) for c in CH}
        h2 = max((abs(int(v)) / math.sqrt(2 ** (B - 2)), c) for c in CH for v in S2[c])
        h4 = max((abs(int(v)) / math.sqrt(2 ** (B - 4)), c) for c in CH for v in S4[c])
        r['H2'][B] = h2; r['H4'][B] = h4
        r['split2'][B] = {c: [int(v) for v in S2[c]] for c in CH}
        PT(H, f'{nm} B={B:2d} (p/q)^B={float(x):12.4f} ||.||={float(d1):.4f} | sig12 even {r["sig_even"][B]:.3f} odd {r["sig_odd"][B]:.3f} | '
              f'H2 {h2[0]:.2f} ({h2[1]}) H4 {h4[0]:.2f} ({h4[1]}) | 2-digit [{",".join(label(i, 2, D) for i in range(4))}] '
              + ' '.join(f'{c}:' + ','.join(f'{int(v):+d}' for v in S2[c]) for c in CH))
# E2
E = open(os.path.join(RAW, 'E2_corr.txt'), 'w')
def rank(a):
    a = np.asarray(a); o = np.argsort(a, kind='stable'); rk = np.empty(len(a)); rk[o] = np.arange(len(a)); return rk
def spear(a, b):
    ra, rb = rank(a), rank(b); return float(np.corrcoef(ra, rb)[0, 1])
rng = np.random.default_rng(496)
summary = {}
for nm in MACH:
    r = res[nm]; Bs = sorted(r['sig_even'])
    for key in ('sig_even', 'sig_odd', 'H2'):
        sig = [r[key][B] if key != 'H2' else r[key][B][0] for B in Bs]
        for j, dn in ((1, 'dist to Z'), (2, 'dist to a/k, k<=4')):
            d = [r['q'][B][j] for B in Bs]
            rho = spear(sig, d)
            perm = [spear(sig, rng.permutation(d)) for _ in range(20000)]
            pv = float(np.mean([v <= rho for v in perm]))
            PT(E, f'{nm} {key:8s} vs {dn:18s}: B = {Bs[0]}..{Bs[-1]}, Spearman {rho:+.3f}, one-sided permutation p (rho this low) = {pv:.4f}')
            summary[f'{nm}|{key}|{j}'] = (rho, pv)
    top = sorted(Bs, key=lambda B: -r['sig_even'][B])[:4]
    PT(E, f'{nm} loudest boxes (sig_even): ' + '; '.join(f'B={B} sig {r["sig_even"][B]:.2f} (p/q)^B={r["q"][B][0]:.4f} ||.||={r["q"][B][1]:.4f}' for B in top))
    near = sorted(Bs, key=lambda B: r['q'][B][1])[:4]
    PT(E, f'{nm} nearest-integer boxes: ' + '; '.join(f'B={B} ||.||={r["q"][B][1]:.4f} sig {r["sig_even"][B]:.2f} H2 {r["H2"][B][0]:.2f}' for B in near))
# size control: does the loudness simply fall with B?
for nm in MACH:
    r = res[nm]; Bs = sorted(r['sig_even'])
    PT(E, f'{nm} control: Spearman(sig_even, B) = {spear([r["sig_even"][B] for B in Bs], Bs):+.3f}; '
          f'median sig_even B<=24: {np.median([r["sig_even"][B] for B in Bs if B <= 24]):.3f}, B>=25: {np.median([r["sig_even"][B] for B in Bs if B >= 25]):.3f}')
# pooled
allsig, alld = [], []
for nm in MACH:
    r = res[nm]
    for B in sorted(r['sig_even']): allsig.append(r['sig_even'][B]); alld.append(r['q'][B][1])
rho = spear(allsig, alld); perm = [spear(allsig, rng.permutation(alld)) for _ in range(20000)]
PT(E, f'POOLED sig_even vs dist to Z over all three machines ({len(allsig)} boxes): Spearman {rho:+.3f}, p = {np.mean([v <= rho for v in perm]):.4f}')
json.dump({nm: {k: (v if k in ('law',) else {str(b): vv for b, vv in v.items()}) for k, v in res[nm].items()} for nm in res},
          open(os.path.join(RAW, 'E1_summary.json'), 'w'), default=str)
print('laws:', {nm: res[nm]['law'] for nm in res})
