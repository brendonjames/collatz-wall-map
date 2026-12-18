"""Build 445 analysis: k-block split certificates, mass-stratified block factors, squared-tilt coin statistics.
Reads raw/tree_<M>.txt (from tree445.c) and, read-only, key3golden415/raw/E1.json for the true N_eff(n)."""
import json, math, sys
from fractions import Fraction as Fr
PF = '/mnt/project-files/'
E415 = json.load(open(PF + 'key3golden415/raw/E1.json'))['E1']
RHO = [Fr(1, 2), Fr(4, 7)]; RN = ['1/2', '4/7']
MAXD, KM = 28, 8
SAFE = 1 + 1e-9   # float-sum safety inflation on every block factor (all terms positive, n <= 2^29 sums)
def load(M):
    D = {'Q': {}, 'W': {}, 'C': {}, 'root': {}}
    for line in open(f'raw/tree_{M}.txt'):
        t = line.split()
        if t[0] == 'ROOT': D['root'][int(t[1])] = (float(t[4]), [float(x) for x in t[6:]])
        elif t[0] == 'W': D['W'][(int(t[1]), int(t[2]))] = (float(t[3]), float(t[4]))
        elif t[0] == 'Q':
            d, k, r = int(t[1]), int(t[2]), int(t[3]); D['Q'][(d, k, r)] = (float(t[4]), float(t[5]), [float(x) for x in t[6:]])
        elif t[0] == 'C':
            d, x, r = int(t[1]), int(t[2]), int(t[3]); v = [float(y) for y in t[4:]]
            D['C'][(d, x, r)] = (v[0::3], v[1::3], v[2::3])
    return D
def best_partition(qmax, r):
    """DP over depths: segment [0,28] into blocks of length 1..8; cost = product of max block factors. Returns min log P bound."""
    INF = float('inf'); best = [INF] * (MAXD + 1); arg = [None] * (MAXD + 1); best[MAXD] = 0.0
    for d in range(MAXD - 1, -1, -1):
        for k in range(1, KM + 1):
            if d + k > MAXD: break
            v = math.log(qmax[(d, k, r)][0] * SAFE) + best[d + k]
            if v < best[d]: best[d] = v; arg[d] = k
    seg = []; d = 0
    while d < MAXD: seg.append(arg[d]); d += arg[d]
    return best[0], seg
def fixed_k(qmax, r, k):
    lp = 0.0; d = 0
    while d < MAXD:
        kk = min(k, MAXD - d); lp += math.log(qmax[(d, kk, r)][0] * SAFE); d += kk
    return lp
out = {}; lines = []
P = lambda *a: lines.append(' '.join(str(x) for x in a))
for M in ['B32', 'B52', 'B32P']:
    D = load(M); out[M] = {}
    for r in range(2):
        key = f'{M}_{RN[r]}'; Ntrue = E415[key]['N1'][-1] if E415[key]['N1'] else None
        Zroot = D['root'][r][0]
        P(f'== {M} rho={RN[r]}  true N_eff(28) = {Ntrue:.1f}  Z_root(28) = {Zroot:.6g}')
        res = {'Ntrue': Ntrue}
        for k in range(1, KM + 1):
            lp = fixed_k(D['Q'], r, k); res[f'k{k}'] = math.exp(-lp)
        lpb, seg = best_partition(D['Q'], r); res['best'] = math.exp(-lpb); res['bestseg'] = seg
        P('  fixed k-block certified N_eff(28) floor:', ' '.join(f'k={k}:{res[f"k{k}"]:.1f}' for k in range(1, KM + 1)))
        P(f'  best segmentation (blocks <= 8): {res["best"]:.1f}  blocks {seg}  share of log N_true {lpb / -math.log(Ntrue):.3f}')
        # per-level rate of k=8 block factor, worst vs weighted mean
        rows = []
        for d in range(0, 21):
            qm, qwm, bins = D['Q'][(d, 8, r)]
            # max Q over nodes with W_v >= 1e-4 : W_v = rho^S Z / Zroot ; bin b = floor(-log2(rho^S Z)); W >= 2^-t  <=> -log2(rho^S Z) <= t - log2 Zroot
            thr = lambda t: max([q for b, q in enumerate(bins) if b + 1 <= t - math.log2(Zroot)] + [0.0])
            W, lop = D['W'][(d, r)]
            rows.append((d, qm, qwm, thr(math.log2(1e4)), thr(math.log2(1e6)), lop / W))
        res['rows8'] = rows
        P('  d | max Q_8 | Z-mean Q_8 | max Q_8 (W>=1e-4) | (W>=1e-6) | mass share in splits >0.95')
        for row in rows: P('  %2d | %.4f (%.3f/lvl) | %.5f (%.3f/lvl) | %.4f | %.4f | %.4f' % (row[0], row[1], row[1] ** (1 / 8), row[2], row[2] ** (1 / 8), row[3], row[4], row[5]))
        # heaviest-node bound: P(root) <= max_u W_u ; need max W at depth d -> smallest bin
        hv = []
        for d in range(0, 21):
            bins = D['Q'][(d, 1, r)][2]; bmin = min(b for b, q in enumerate(bins) if q > 0)
            hv.append((d, 2.0 ** (bmin) * Zroot))  # W_max <= 2^-(bmin) / Zroot  -> N_eff >= Zroot... (lower bound on 1/W_max)
        res['heavy'] = hv
        out[M][RN[r]] = res
    # P0 coin statistics
    for r in range(2):
        rho = float(RHO[r]); s = rho * rho
        P(f'-- {M} rho={RN[r]}  squared-tilt (s = rho^2) coin law conditioned on preceding run of c=0 coins (depths 10..27 pooled)')
        tot = [[0.0] * 4 for _ in range(8)]; tot1 = [[0.0] * 4 for _ in range(8)]
        for d in range(10, 28):
            for x in range(8):
                c1, c2, _c4 = D['C'][(d, x, r)]
                for c in range(4): tot[x][c] += c2[c]; tot1[x][c] += c1[c]
        cond = {}
        for x in range(8):
            S2 = sum(tot[x]); S1 = sum(tot1[x])
            if S2 == 0: continue
            p = [v / S2 for v in tot[x]]; p1 = [v / S1 for v in tot1[x]]
            cond[x] = (p, S2, p1)
            P('   run=%d%s  s-weight share %.4f | P(c=0..3) = %s | rho-weighted %s' % (x, '+' if x == 7 else ' ', S2 / sum(sum(t) for t in tot), ' '.join('%.4f' % v for v in p), ' '.join('%.4f' % v for v in p1)))
        # per-level step factor decomposition (squared tilt): Z_{n+1}(s)/Z_n(s) = (1+s)(p0 + s(p1+p2) + s^2 p3) with s-weighted coin law
        facs = []
        for d in range(14, 28):
            c2 = [sum(D['C'][(d, x, r)][1][c] for x in range(8)) for c in range(4)]; S2 = sum(c2); p = [v / S2 for v in c2]
            facs.append(((1 + s) * (p[0] + s * (p[1] + p[2]) + s * s * p[3]), p))
        facs4 = []
        for d in range(14, 28):
            c4 = [sum(D['C'][(d, x, r)][2][c] for x in range(8)) for c in range(4)]; S4 = sum(c4); p = [v / S4 for v in c4]
            facs4.append(((1 + s * s) * (p[0] + s * s * (p[1] + p[2]) + s ** 4 * p[3]), p))
        g4 = math.exp(sum(math.log(f[0]) for f in facs4) / len(facs4)); mf4 = (1 + s * s) ** 3 / 4
        p4bar = [sum(f[1][c] for f in facs4) / len(facs4) for c in range(4)]
        mf = (1 + s) ** 3 / 4
        gZ = math.exp(sum(math.log(f[0]) for f in facs) / len(facs))
        pbar = [sum(f[1][c] for f in facs) / len(facs) for c in range(4)]
        P(f'   squared-tilt Z step factor (geo mean n=14..27): {gZ:.5f}  vs uniform-coin {mf:.5f}  -> log ratio {math.log(gZ / mf):+.4f}')
        P('   mean s-weighted coin law n=14..27: ' + ' '.join('%.4f' % v for v in pbar))
        P(f'   rho^4 Z step factor: {g4:.5f} vs uniform-coin {mf4:.5f} -> log ratio {math.log(g4 / mf4):+.4f}; rho^4-weighted coin law ' + ' '.join('%.4f' % v for v in p4bar))
        gN = gZ ** 2 / g4; mN = mf ** 2 / mf4
        P(f'   => squared-tilt ball growth N_eff^(s) per level: tree {gN:.4f} vs mean field {mN:.4f}; log surplus {math.log(gN / mN):+.4f} = 2*({math.log(gZ / mf):+.4f}) - ({math.log(g4 / mf4):+.4f})')
        out[M][RN[r]]['p0'] = {'g4': g4, 'mf4': mf4, 'gN2': gN, 'mN2': mN, 'p4bar': p4bar,
                              'cond4': None}
        out[M][RN[r]]['p0'].update({'cond': {x: cond[x][0] for x in cond}, 'gZ2': gZ, 'mf2': mf, 'pbar': pbar})
json.dump(out, open('raw/E1.json', 'w'), indent=1, default=str)
open('raw/E1.txt', 'w').write('\n'.join(lines) + '\n'); print('\n'.join(lines))
