"""Build 416 analysis: reads raw/spec_*.json (spec416.py) and writes raw/P0.txt, raw/E1.txt, raw/E2.txt, raw/ana.json.
Cross-checks the kernel-x-ancestor nets against key3lca414's exact split table (rho = 1/2)."""
import sys, json, math, os, glob; sys.dont_write_bytecode = True
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import lib416 as L
import numpy as np
sys.path.insert(0, f'{L.PF}/key3lca414/scripts')
RAW = L.RAW; OUT = {}
def load(m, rho, j):
    p = f'{RAW}/spec_{m}_{rho}_j{j}.json'
    return json.load(open(p))['recs'] if os.path.exists(p) else None
# ---- exact 414 table (read-only), rho = 1/2: net(M, j) = N_eff Pi Delta5
def table414(m):
    from fractions import Fraction as Fr
    out = {}; cur = None
    for line in open(f'{L.PF}/key3lca414/raw/lca_{m}.txt'):
        p = line.split()
        if p[0] == 'MACH': cur = {'tot': {}, 'coll': {}}; out[int(p[3])] = cur
        elif p[0] == 'ROOTSUM': cur['root'] = int(p[1], 16)
        elif p[0] == 'DIAG': cur['diag'] = int(p[1], 16)
        elif p[0] == 'J': cur['tot'][int(p[1])] = int(p[2], 16); cur['coll'][int(p[1])] = int(p[3], 16)
    net = {}
    for M, rec in out.items():
        Z = rec['root']; Neff = Fr(Z * Z, rec['diag'])
        for j, t in rec['tot'].items():
            if t: net[(M, j)] = float(Neff * Fr(2 * t, Z * Z) * (Fr(32 * rec['coll'][j], t) - 1))
    return net
f = open(f'{RAW}/P0.txt', 'w')
def pr(*a, fh=None):
    s = ' '.join(str(x) for x in a); print(s); (fh or f).write(s + '\n')
pr('P0  anatomy of D_j = 32 Coll_j - Tot_j on Z/2^(3j), all tree phases d (h = P^d), rho = 1/2 (exact int64 kernels)')
pr('  columns: top-3-bit fiber sums all zero? | top-bit flip invariance (all odd cyclic lanes exactly 0) | median share of non-mean energy in')
pr('  the lane q = 0 mod 8 (= functions of the bottom 3j-3 bits) | uniform-ancestor excess Dbar/Tbar: mean over phases, median |.| |')
pr('  median relative rms of D (std/mean Tot) | median relative rms of Tot')
for rho in ('1-2', '4-7'):
    for m in L.MS:
        for j in range(1, 8):
            r = load(m, rho, j)
            if not r: continue
            key = f'{m}_{rho}_{j}'
            o = {'fibzero': sum(x['fib_zero'] for x in r), 'n': len(r), 'oddzero': sum(bool(x['odd_zero']) for x in r) if rho == '1-2' else None,
                 'lane0': float(np.median([x['lane0'] for x in r])), 'Dbar_mean': float(np.mean([x['Dbar_rel'] for x in r])),
                 'Dbar_medabs': float(np.median([abs(x['Dbar_rel']) for x in r])), 'rmsD': float(np.median([x['rmsD_rel'] for x in r])),
                 'rmsT': float(np.median([x['rmsT_rel'] for x in r])), 'cls': np.median([x['cls'] for x in r], axis=0).tolist(),
                 'resonant_d': [x['d'] for x in r if x['Dbar_rel'] > 0.5]}
            OUT[key] = o
            pr(f'  {m:4s} rho={rho.replace("-", "/")} j={j}: fiber sums zero {o["fibzero"]}/{o["n"]} | odd lanes zero {o["oddzero"]}/{o["n"]} | lane0 {o["lane0"]:.2f}'
               f' | Dbar mean {o["Dbar_mean"]:+.3f}, med|.| {o["Dbar_medabs"]:.3f} | rmsD {o["rmsD"]:.3f} | rmsT {o["rmsT"]:.3f} | phases with Dbar/Tbar > 1/2: {o["resonant_d"]}')
f.close()
# ---- E1: nets vs 414, bounds
f = open(f'{RAW}/E1.txt', 'w')
pr('E1  N_eff(m) Pi_m(j) Delta5(m, j) = 2 Z_(m-j)(rho^2) <pi_(m-j), D_j> / Z_m(rho^2)  (kernel x squared-tilt ancestor law)', fh=f)
for m in L.MS:
    T4 = table414(m); errs = []; cnt = 0
    for j in range(1, 8):
        r = load(m, '1-2', j)
        if not r: continue
        for x in r:
            if (x['m'], j) in T4:
                e = abs(x['net'] - T4[(x['m'], j)]) / max(1.0, abs(T4[(x['m'], j)])); errs.append(e); cnt += 1
    OUT[f'{m}_check414'] = {'n': cnt, 'maxrel': max(errs)}
    pr(f'  {m}: kernel x ancestor nets vs key3lca414 exact table: {cnt} (m, j) points, max relative error {max(errs):.2e}', fh=f)
pr('\n  pairing bounds, per j: median over m of [bound / pair mass]; trivial bound is 31 x pair mass (|Delta5| <= 31)', fh=f)
pr('  b_pair = |Dbar| + ||pi - U||_2 ||D - Dbar||_2 ;  b_lane = |Dbar| + sum over 2-adic classes of class-wise pairing (character energy)', fh=f)
pr('  "cancel" = rms(uniform part) / rms(net): how much the uniform-reference split overstates what actually survives', fh=f)
for rho in ('1-2', '4-7'):
    for m in L.MS:
        for j in range(1, 8):
            r = load(m, rho, j)
            if not r: continue
            bp = np.median([x['b_pair'] / x['pairmass'] for x in r]); bl = np.median([x['b_lane'] / x['pairmass'] for x in r])
            net = np.array([x['net'] for x in r]); u = np.array([x['unif_part'] for x in r])
            C = np.median([x['C3j'] for x in r])
            OUT[f'{m}_{rho}_{j}'].update({'bpair_rel': float(bp), 'blane_rel': float(bl), 'net_rms': float(np.sqrt(np.mean(net ** 2))),
                                         'unif_rms': float(np.sqrt(np.mean(u ** 2))), 'C3j_med': float(C)})
            pr(f'  {m:4s} rho={rho.replace("-", "/")} j={j}: b_pair/pm {bp:8.2f}  b_lane/pm {bl:8.2f}  (trivial 31)  median C_3j(pi) {C:10.3g}'
               f'  rms net {np.sqrt(np.mean(net ** 2)):6.2f}  rms uniform part {np.sqrt(np.mean(u ** 2)):6.2f}', fh=f)
f.close()
# ---- E2: certification counts and resonances
f = open(f'{RAW}/E2.txt', 'w')
pr('E2  how many (m, j) have N_eff Pi |Delta5| certified <= B by the character-energy bound (b_lane), vs the true |net| <= B', fh=f)
for rho in ('1-2', '4-7'):
    for m in L.MS:
        allr = [x for j in range(1, 8) for x in (load(m, rho, j) or [])]
        row = {}
        for B in (1, 2, 4, 8):
            row[B] = (sum(x['b_lane'] <= B for x in allr), sum(min(x['b_lane'], x['b_triv']) <= B for x in allr), sum(abs(x['net']) <= B for x in allr), len(allr))
        OUT[f'{m}_{rho}_cert'] = {str(B): row[B] for B in row}
        pr(f'  {m:4s} rho={rho.replace("-", "/")}: ' + '  '.join(f'B={B}: lane {a}/{n}, min(lane,trivial) {b}/{n}, true {c}/{n}' for B, (a, b, c, n) in row.items()), fh=f)
pr('\n  certified pairs by age (rho = 1/2, B32, B = 4, best of lane and trivial):', fh=f)
for j in range(1, 8):
    r = load('B32', '1-2', j)
    if r: pr(f'    j={j}: {sum(min(x["b_lane"], x["b_triv"]) <= 4 for x in r)}/{len(r)}  (pair mass at m = 28: {r[-1]["pairmass"]:.2f})', fh=f)
pr('\n  resonances: every (m, j) with |net| > 4 (rho = 1/2) and its uniform-ancestor excess Dbar/Tbar at that phase', fh=f)
res = {}
for m in ('B32', 'B52', 'B32P'):
    lst = []
    for j in range(1, 8):
        for x in (load(m, '1-2', j) or []):
            if abs(x['net']) > 4: lst.append((x['m'], j, round(x['net'], 2), round(x['Dbar_rel'], 2)))
    res[m] = lst; pr(f'  {m}: ' + ', '.join(f'(m={a},j={b}: net {c:+}, Dbar {d:+})' for a, b, c, d in lst), fh=f)
    pos = [t for t in lst if t[2] > 4]; agree = sum(t[3] > 0.5 for t in pos)
    pr(f'     positive spikes (net > 4) sitting on a resonant phase (Dbar/Tbar > 1/2): {agree}/{len(pos)}', fh=f)
    OUT[f'{m}_res'] = {'list': lst, 'pos': len(pos), 'pos_on_res': agree}
# shot-noise law: true |net| vs pair mass x rmsD / sqrt(N2(d))
E415 = json.load(open(f'{L.PF}/key3golden415/raw/E1.json'))['E1']
pr('\n  shot-noise test: |net| / (pair mass x rmsD_rel(j) / sqrt(N_eff^(rho^2)(m - j))), rho = 1/2, j = 4..7', fh=f)
for m in L.MS:
    N2 = E415[f'{m}_1/2']['N2']; rat = []
    for j in range(4, 8):
        for x in (load(m, '1-2', j) or []):
            pred = x['pairmass'] * x['rmsD_rel'] / math.sqrt(N2[x['d']]); rat.append(abs(x['net']) / pred)
    rat = np.array(rat); OUT[f'{m}_shot'] = {'median': float(np.median(rat)), 'rms': float(np.sqrt(np.mean(rat ** 2))), 'n': len(rat)}
    pr(f'  {m}: {len(rat)} points, median ratio {np.median(rat):.2f}, rms ratio {np.sqrt(np.mean(rat ** 2)):.2f}, 90th pct {np.quantile(rat, 0.9):.2f}', fh=f)
f.close()
json.dump(OUT, open(f'{RAW}/ana.json', 'w'), indent=0)
