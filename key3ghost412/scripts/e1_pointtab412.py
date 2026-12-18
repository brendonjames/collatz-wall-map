"""Build 412 E1: tabulate the exhaustive pointwise scan (e1_point412.c output, raw/E1_point_raw.txt) in exact fractions.
Lambda_k(B) = max_S (max - min of 8 s.a_u over the bulk) / (16 m(U)); pointwise TV g_u = Q_u / (16 M_u); worst over the depth phases scanned."""
import sys, json
from fractions import Fraction as Fr
R = {}
cur = None
for line in open('/mnt/project-files/key3ghost412/raw/E1_point_raw.txt'):
    t = line.split()
    if not t or t[0] == 'DONE': continue
    if t[0] == 'MACH':
        d = dict(zip(t[0::2], t[1::2])); cur = (d['MACH'], int(d['k']), int(d['depth'])); R[cur] = {'sumM': int(d['sumM']), 'K': int(d['K'])}
    else:
        d = dict(zip(t[2::2], t[3::2])); R[cur][t[1]] = {a: int(b) for a, b in d.items()}
OUT = {}
for m in ('B32', 'B32P', 'B52'):
    print(f'[{m}]  worst over scanned phases (depths 0, 5, 13, 20, 28; k = 8 depth 0 only)')
    print('   k  |  Lambda all / not-ghost / not-free / not-(M>=2mU) / not-(M>=1.5mU)  |  max M/m(U) all / not-free  |  dens(M>=2mU)  |  share pointwise TV>=1/18 (all, not-free) | mean pointwise TV unif / M-wtd | max pointwise TV not-free')
    for k in range(1, 9):
        keys = [key for key in R if key[0] == m and key[1] == k]
        if not keys: continue
        agg = {}
        for key in keys:
            r = R[key]; mU = Fr(r['sumM'], 1 << r['K'])
            for s in ('all', 'not_ghost', 'not_free', 'not_Mge2', 'not_Mge1.5'):
                x = r[s]; lam = Fr(x['lamnum'], 16) / mU
                agg.setdefault(('lam', s), []).append(lam)
                agg.setdefault(('Mmax', s), []).append(Fr(x['Mmax']) / mU)
                agg.setdefault(('bad', s), []).append(Fr(x['bad18'], x['cnt']))
                agg.setdefault(('g', s), []).append(Fr(x['gq'], 16 * x['gm']))
                agg.setdefault(('meanM', s), []).append(Fr(x['sQ'], 16 * x['sM']))
            agg.setdefault('dens2', []).append(1 - Fr(r['not_Mge2']['cnt'], 1 << r['K']))
            # uniform-weight mean of g needs per-u ratios: not stored; M-weighted mean is exact
        row = {('%s|%s' % kk if isinstance(kk, tuple) else kk): str(max(v)) for kk, v in agg.items()}
        OUT.setdefault(m, {})[k] = row
        f = lambda a, s: float(max(agg[(a, s)]))
        print(f'   {k}  |  {f("lam","all"):6.3f} {f("lam","not_ghost"):6.3f} {f("lam","not_free"):6.3f} {f("lam","not_Mge2"):6.3f} {f("lam","not_Mge1.5"):6.3f}  |  {f("Mmax","all"):6.3f} {f("Mmax","not_free"):6.3f}  |  {float(max(agg["dens2"])):.4f}'
              f'  |  {f("bad","all"):.5f} {f("bad","not_free"):.5f}  |  M-wtd {float(min(agg[("meanM","all")])):.4f}..{f("meanM","all"):.4f}  |  {f("g","not_free"):.4f}')
json.dump(OUT, open('/mnt/project-files/key3ghost412/raw/E1_point.json', 'w'), indent=0)
