# Build 477 P0 + E1: the rho^4 shot-noise bound (raw/bound_*.txt, this build) against the exact shot term and the ancestor-pair
# cross terms of ballcov446 (read-only raw/cov_*.txt), and the root-trunk split.  Writes raw/P0.txt, raw/E1.txt, raw/ana.json.
import os, math, json
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
ARCH = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ARCH, 'ballcov446')): ARCH = '/mnt/project-files'
C446 = os.path.join(ARCH, 'ballcov446', 'raw')
def load446(f):
    Z, C = {}, {}
    for l in open(f):
        t = l.split()
        if t[0] == 'Z2': Z[int(t[1])] = float(t[2])
        else:
            j, d, m = int(t[1]), int(t[2]), int(t[3]); v = [float(x) for x in t[4:]]
            C[(j, m)] = dict(d=d, Tb=v[0], Db=v[1], diagf=v[5], crossf=v[7::2])
    return Z, C
def loadb(f):
    Z2, Z4, B = {}, {}, {}
    for l in open(f):
        t = l.split()
        if t[0] == 'Z': Z2[int(t[1])] = float(t[2]); Z4[int(t[1])] = float(t[3])
        else: B[(int(t[1]), int(t[3]))] = dict(d=int(t[2]), Tb=float(t[4]), Db=float(t[5]), dev=float(t[6]))
    return Z2, Z4, B
out = {}; P0 = []; E1 = []
def p(L, s): L.append(s); print(s)
p(P0, 'Build 477 P0: shot(m,j)^2 = (2/Z_m(rho^2))^2 sum_v w_v^4 (D - Dbar)^2  <=  4 max_u|D - Dbar|^2 Z_d(rho^4) / Z_m(rho^2)^2,  d = m - j')
p(P0, 'equivalently  shot <= 2 (maxdev / g_j) / sqrt(N_d),  N_d = Z_d(rho^2)^2 / Z_d(rho^4) (squared-tilt ball count),  g_j = Z_m(rho^2)/Z_d(rho^2)')
for M in ('B32', 'B52', 'B32P'):
    for rn in ('1-2', '4-7'):
        key = f'{M}_{rn}'
        Z, C = load446(os.path.join(C446, f'cov_{M}_{rn}.txt')); Z2, Z4, B = loadb(os.path.join(RAW, f'bound_{key}.txt'))
        zok = all(abs(Z2[n] - Z[n]) <= 1e-12 * Z[n] for n in Z)
        dok = all(abs(B[k]['Db'] - C[k]['Db']) <= 1e-9 * max(1, abs(C[k]['Db'])) for k in C)
        rows = []; viol = 0
        for (j, m), c in sorted(C.items()):
            d = c['d']; shot = 2 * math.sqrt(c['diagf']) / Z[m]; bnd = 2 * B[(j, m)]['dev'] * math.sqrt(Z4[d]) / Z2[m]
            viol += shot > bnd * (1 + 1e-12)
            rows.append(dict(j=j, m=m, d=d, shot=shot, bound=bnd, Nd=Z2[d]**2 / Z4[d], dev=B[(j, m)]['dev'], g=Z2[m] / Z2[d]))
        out[key] = dict(rows=rows, viol=viol, zok=zok, dok=dok)
        # per-level rates over d = 10..20
        r4 = (Z4[20] / Z4[10]) ** 0.1; r2 = (Z2[20] / Z2[10]) ** 0.1; nrate = (Z2[20]**2 / Z4[20] / (Z2[10]**2 / Z4[10])) ** 0.1
        out[key].update(r4=r4, r2=r2, nrate=nrate)
        p(P0, f'\n== {M} rho={rn.replace("-", "/")}: Z2 agrees with 446: {zok}; Dbar agrees: {dok}; bound violations: {viol}/{len(rows)}')
        p(P0, f'   per-level rates d = 10..20: Z(rho^2) x{r2:.4f}, Z(rho^4) x{r4:.4f}, ball count N_d x{nrate:.4f}  -> bound decays x{nrate**-0.5:.4f}/level at fixed j')
        p(P0, '   j | maxdev/g_j | bound at m = 12, 16, 20, 24 | exact shot at m = 12, 16, 20, 24')
        for j in range(1, 7):
            rr = {r['m']: r for r in rows if r['j'] == j}
            ms = [m for m in (12, 16, 20, 24) if m in rr]
            p(P0, f'   {j} | {rr[ms[-1]]["dev"]/rr[ms[-1]]["g"]:9.3f} | ' + ' '.join(f'{rr[m]["bound"]:8.3f}' for m in ms) + ' | ' + ' '.join(f'{rr[m]["shot"]:7.3f}' for m in ms))
# E1: root-trunk split of the cross terms (446 data)
p(E1, 'Build 477 E1: split sum_a cross_a by the depth of the common ancestor x of the ancestor pair: trunk (x at depth <= r0) vs deep bulk')
p(E1, 'pooled over the m >= 16 points (j <= 6), in units of the pooled shot term; trunk part also given signed (it is a finite exact sum)')
for M in ('B32', 'B52', 'B32P'):
    for rn in ('1-2', '4-7'):
        key = f'{M}_{rn}'; Z, C = load446(os.path.join(C446, f'cov_{M}_{rn}.txt'))
        sel = [(j, m, c) for (j, m), c in C.items() if m >= 16]
        den = sum((2 / Z[m])**2 * c['diagf'] for j, m, c in sel)
        res = {}
        allabs = sum(sum(abs(x) for x in c['crossf']) * (2 / Z[m])**2 for j, m, c in sel) / den
        allsig = sum(sum(c['crossf']) * (2 / Z[m])**2 for j, m, c in sel) / den
        for r0 in (0, 2, 4, 6, 8):
            deep_abs = deep_sig = tr_abs = tr_sig = 0.0; worst = 0.0
            for j, m, c in sel:
                d = c['d']; k2 = (2 / Z[m])**2; sh = k2 * c['diagf']
                da = sa = 0.0
                for a, x in enumerate(c['crossf'], 1):
                    if d - a <= r0: tr_abs += abs(x) * k2; tr_sig += x * k2
                    else: deep_abs += abs(x) * k2; deep_sig += x * k2; da += abs(x) * k2
                worst = max(worst, da / sh)
            res[r0] = dict(deep_abs=deep_abs / den, deep_sig=deep_sig / den, trunk_abs=tr_abs / den, trunk_sig=tr_sig / den, worst_point=worst)
        out[key]['trunk'] = res; out[key]['cross_all_abs'] = allabs; out[key]['cross_all_sig'] = allsig
        p(E1, f'\n== {key}: all ages: sum|cross|/shot^2 = {allabs:.3f}, signed {allsig:+.3f}')
        for r0, v in res.items():
            p(E1, f'   r0 = {r0}: deep bulk sum|cross| = {v["deep_abs"]:.3f} (signed {v["deep_sig"]:+.3f}); trunk exact signed {v["trunk_sig"]:+.3f} (|.| {v["trunk_abs"]:.3f}); worst single point deep sum|cross|/shot^2 = {v["worst_point"]:.3f}')
open(os.path.join(RAW, 'P0.txt'), 'w').write('\n'.join(P0) + '\n'); open(os.path.join(RAW, 'E1.txt'), 'w').write('\n'.join(E1) + '\n')
json.dump(out, open(os.path.join(RAW, 'ana.json'), 'w'))
