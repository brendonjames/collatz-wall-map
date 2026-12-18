"""Build 446 E1/E2: resonance-subtracted net and its exact ball-to-ball second moment split by ancestor split age.
Reads raw/cov_<M>_<rho>.txt (cov446 cov).  For each (m, j):  net = 2 S / Z2(m)  [ball units, = 416's net];
res = 2 Dbar Z2(d) / Z2(m) (mean-resonance term); fl = net - res = 2 S' / Z2(m).
fl^2 (ball units^2) = diag + sum_a cross[a] exactly, a = split age of the ancestor pair (LCA a levels above the ancestors).
Writes raw/E1.txt, raw/E1.json."""
import json, math
out = {}; L = []; P = lambda *a: L.append(' '.join(str(x) for x in a))
def load(f):
    Z, C = {}, {}
    for l in open(f):
        t = l.split()
        if t[0] == 'Z2': Z[int(t[1])] = float(t[2])
        else:
            j, d, m = int(t[1]), int(t[2]), int(t[3]); v = [float(x) for x in t[4:]]
            C[(j, m)] = {'d': d, 'Tb': v[0], 'Db': v[1], 'S': v[2], 'Sf': v[3], 'diag': v[4], 'diagf': v[5],
                         'cross': v[6::2], 'crossf': v[7::2]}
    return Z, C
for M in ['B32', 'B52', 'B32P']:
    for rn in ['1-2', '4-7']:
        Z, C = load(f'raw/cov_{M}_{rn}.txt'); key = f'{M}_{rn}'; out[key] = []
        P(f'== {M} rho={rn.replace("-", "/")}: per (m, j), ball units. fl = resonance-subtracted net; shot = sqrt(diagonal); '
          f'cross split by ancestor split age a; "old" = a >= 4')
        P('   j  m |    net    res      fl |  shot  | fl^2/shot^2 | young(a<=3)/shot^2  old(a>=4)/shot^2 | max|cross_a|/shot^2 (a)')
        for (j, m), c in sorted(C.items()):
            d = c['d']; k = 2 / Z[m]
            net = k * c['S']; res = k * c['Db'] * Z[d]; fl = k * c['Sf']
            sh2 = k * k * c['diagf']; cr = [k * k * x for x in c['crossf']]
            young = sum(cr[:3]); old = sum(cr[3:]); fl2 = fl * fl
            assert abs(sh2 + young + old - fl2) <= 1e-6 * max(1.0, fl2, sh2, sum(abs(x) for x in cr)), (M, j, m)
            amax = max(range(len(cr)), key=lambda a: abs(cr[a])) + 1 if cr else 0
            rec = {'j': j, 'm': m, 'd': d, 'net': net, 'res': res, 'fl': fl, 'shot': math.sqrt(sh2), 'young': young, 'old': old,
                   'cross': cr, 'Dbar_rel': c['Db'] / c['Tb']}
            out[key].append(rec)
            if m >= 12 or j >= 5:
                P('  %2d %2d | %+7.3f %+7.3f %+7.3f | %6.3f | %8.3f | %+8.3f  %+8.3f | %.3f (a=%d)' % (j, m, net, res, fl, math.sqrt(sh2), fl2 / sh2 if sh2 else 0,
                    young / sh2 if sh2 else 0, old / sh2 if sh2 else 0, abs(cr[amax - 1]) / sh2 if cr and sh2 else 0, amax))
        # summaries at large m
        sel = [r for r in out[key] if r['m'] >= 16]
        for j in range(1, 7):
            s = [r for r in sel if r['j'] == j]
            if not s: continue
            P(f'   summary j={j} (m>=16, {len(s)} pts): max|net| {max(abs(r["net"]) for r in s):.3f}; max|res| {max(abs(r["res"]) for r in s):.3f}; '
              f'max|fl| {max(abs(r["fl"]) for r in s):.3f}; max shot {max(r["shot"] for r in s):.3f}; '
              f'median fl^2/shot^2 {sorted(r["fl"]**2/r["shot"]**2 for r in s)[len(s)//2]:.3f}; max {max(r["fl"]**2/r["shot"]**2 for r in s):.3f}; '
              f'max |old|/shot^2 {max(abs(r["old"])/r["shot"]**2 for r in s):.3f}')
json.dump(out, open('raw/E1.json', 'w'))
open('raw/E1.txt', 'w').write('\n'.join(L) + '\n')
print('\n'.join(l for l in L if 'summary' in l or '==' in l))
# pooled age profile: sum over points (m >= 16) of cross_a / sum of shot^2, and of |cross_a| (j <= 6)
L2 = []
for key, recs in out.items():
    sel = [r for r in recs if r['m'] >= 16]; den = sum(r['shot'] ** 2 for r in sel)
    prof = []; aprof = []
    for a in range(1, 21):
        prof.append(sum(r['cross'][a - 1] for r in sel if len(r['cross']) >= a) / den)
        aprof.append(sum(abs(r['cross'][a - 1]) for r in sel if len(r['cross']) >= a) / den)
    L2.append(f'{key}: signed cross_a / shot^2, a = 1..20: ' + ' '.join('%+.3f' % x for x in prof))
    L2.append(f'{key}: |cross_a| / shot^2,      a = 1..20: ' + ' '.join('%.3f' % x for x in aprof))
    L2.append(f'{key}: total signed cross / shot^2 = {sum(prof):+.3f}; ages 1-3 {sum(prof[:3]):+.3f}; ages 4-20 {sum(prof[3:]):+.3f}; '
              f'net-to-resonance share: median |res|/|net| = {sorted(abs(r["res"])/max(abs(r["net"]),1e-12) for r in sel)[len(sel)//2]:.3f}')
open('raw/E2_ageprofile.txt', 'w').write('\n'.join(L2) + '\n'); print('\n'.join(L2))
