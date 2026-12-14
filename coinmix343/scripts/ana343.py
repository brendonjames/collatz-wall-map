"""Build 343 analysis of the coinmix343.c histograms (exact rational arithmetic; floats only for printing).
usage: ana343.py MACH RHO_NUM RHO_DEN  -> raw/ANA_<mach>_<rho>.json + printed tables"""
import sys, json, collections
from fractions import Fraction as Fr
mach = sys.argv[1]; rn, rd = int(sys.argv[2]), int(sys.argv[3]); rho = Fr(rn, rd)
C = collections.defaultdict(int); T = collections.defaultdict(int); Z5 = collections.defaultdict(int); Z8 = collections.defaultdict(int)
for line in open(f'/mnt/project-files/coinmix343/raw/H_{mach}.txt'):
    p = line.split(); k = p[0]; v = list(map(int, p[1:]))
    if k == 'C': C[tuple(v[:3])] += v[3]
    elif k == 'T': T[tuple(v[:5])] += v[5]
    elif k == 'Z5': Z5[tuple(v[:5])] += v[5]
    else: Z8[tuple(v[:3])] += v[3]
M = max(k[0] for k in C); W = 4 * M + 8
pw = [rn**w * rd**(W - w) for w in range(W + 1)]          # rho^w * rd^W  (integer)
def agg(D, keyf):
    out = collections.defaultdict(lambda: collections.defaultdict(int))
    for k, n in D.items(): out[k[0]][keyf(k)] += n * pw[k[1]]
    return out
Cc = agg(C, lambda k: k[2]); res = {}
Z = {m: Fr(sum(Cc[m].values()), rd**W) for m in Cc}
nc = 8 if mach == 'B53' else (2 if mach == 'B5' else 4)
S2 = lambda c: bin(c).count('1'); hb = {'B5': 1, 'B53': 1}.get(mach, 1)
rows = []
for m in range(1, M + 1):
    tot = sum(Cc[m].values()); p = [Fr(Cc[m].get(c, 0), tot) for c in range(nc)]
    E = sum(p[c] * rho**S2(c) for c in range(nc))
    ratio_pred = (1 + rho) * E
    ratio_true = Z[m + 1] / Z[m] if m + 1 in Z else None
    row = dict(m=m, Z=float(Z[m]), p=[float(x) for x in p], E=float(E), ratio=float(ratio_pred), exact_match=(ratio_true == ratio_pred) if ratio_true is not None else None)
    if nc == 4:
        X = 2 * p[0] - p[3]; row['X_2p0_p3'] = float(X)
        # general-rho threshold form: ratio < 1  <=>  p0 - rho p3 < (1 - rho - rho^2) / ((1 + rho)(1 - rho))
        row['Y_p0_rho_p3'] = float(p[0] - rho * p[3]); row['Y_threshold'] = float((1 - rho - rho**2) / ((1 + rho) * (1 - rho)))
        row['identity_ok'] = (E == rho + (1 - rho) * p[0] - rho * (1 - rho) * p[3])
    rows.append(row)
res['rows'] = rows
# transitions at depth m: P(c_m = c | c_(m-1) = a, s)
Tt = agg(T, lambda k: (k[2], k[3], k[4])); trans = {}
for m in range(2, M + 1):
    d = {}
    for a in range(nc):
        for s in (0, 1):
            tot = sum(v for (aa, ss, c), v in Tt[m].items() if aa == a and ss == s)
            if tot: d[f'{a}{s}'] = [float(Fr(Tt[m].get((a, s, c), 0), tot)) for c in range(nc)]
        tot = sum(v for (aa, ss, c), v in Tt[m].items() if aa == a)
        if tot: d[f'{a}*'] = [float(Fr(sum(Tt[m].get((a, s, c), 0) for s in (0, 1)), tot)) for c in range(nc)]
    trans[m] = d
res['trans'] = trans
# determinism of c_m given (z_(m-1) mod 32, s, m mod 4)
det = collections.defaultdict(set)
for (m, w, zp, s, c), n in Z5.items(): det[(m % 4, zp, s)].add(c)
res['z32_deterministic'] = all(len(v) == 1 for v in det.values()); res['z32_table_size'] = len(det)
# law of z_m mod 2^j, j = 2,4,6,8: TV distance from uniform, and the top residue
Z8a = agg(Z8, lambda k: k[2]); tv = {}
for m in range(1, M + 1):
    tot = sum(Z8a[m].values()); d = {}
    for j in (2, 4, 6, 8):
        q = collections.defaultdict(int)
        for a, v in Z8a[m].items(): q[a % 2**j] += v
        dev = sum(abs(Fr(q.get(a, 0), tot) - Fr(1, 2**j)) for a in range(2**j)) / 2
        top = max(range(2**j), key=lambda a: q.get(a, 0))
        d[j] = dict(tv=float(dev), top=top, top_mass=float(Fr(q[top], tot)))
    tv[m] = d
res['zlaw'] = tv
# law of (z_(m-1) mod 32) weighted at depth m-1 (TV from uniform)
json.dump(res, open(f'/mnt/project-files/coinmix343/raw/ANA_{mach}_{rn}_{rd}.json', 'w'))
print(mach, rho, 'M =', M, 'identity exact all m:', all(r.get('exact_match') in (True, None) for r in rows), ' z32-determinism:', res['z32_deterministic'], res['z32_table_size'])
for r in rows:
    if r['m'] % 4 == 0 or r['m'] >= M - 2:
        x = f" X={r['X_2p0_p3']:.4f} Y={r['Y_p0_rho_p3']:.4f}/{r['Y_threshold']:.4f}" if 'X_2p0_p3' in r else ''
        print(f"  m={r['m']:2d} Z={r['Z']:.4e} ratio={r['ratio']:.4f} p=({', '.join(f'{x:.4f}' for x in r['p'])}){x}  TVmod4/16/64/256=" +
              '/'.join(f"{tv[r['m']][j]['tv']:.4f}" for j in (2, 4, 6, 8)) + f" top256={tv[r['m']][8]['top']}:{tv[r['m']][8]['top_mass']:.4f}")
