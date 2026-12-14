"""ana375.py: tabulate the age-lattice model runs (agemc375 POP) against the real tubes of Build 346.
usage: ana375.py <dir with E1_POP_*.txt>"""
import sys, re, glob, numpy as np
D = sys.argv[1]
REAL = {9: dict(WN=0.10135, sliver=0.365, deficit=0.0029, hist='/mnt/project-files/tuberenewal346/raw/E2_hist_B32_454000.txt'),
        5: dict(WN=0.17607, sliver=0.146, deficit=0.02009, hist='/mnt/project-files/tuberenewal346/raw/E2_hist_B5_108252.txt'),
        3: dict(WN=1/3, sliver=0.0, deficit=1/6, hist=None)}
def real_hist(fn):
    snaps = []; cur = None
    for ln in open(fn):
        m = re.search(r't = (\d+), pieces (\d+)', ln)
        if m: cur = [int(m.group(2)), []]; snaps.append(cur); continue
        m = re.match(r'\s+\[([\d.]+), ([\d.]+)\)\s+tube ([\d.]+)', ln)
        if m and cur: cur[1].append((float(m.group(1)), float(m.group(2)), float(m.group(3))))
        m = re.match(r'\s+tail >= ([\d.]+)\s+tube ([\d.]+)', ln)
        if m and cur: cur[1].append((float(m.group(1)), 9.0, float(m.group(2))))
    W = sum(s[0] for s in snaps); bins = [(a, b) for a, b, _ in snaps[0][1]]
    avg = [sum(s[0] * s[1][j][2] for s in snaps) / W for j in range(len(bins))]
    return bins, avg, len(snaps), W
def load(fn):
    d = {}
    for ln in open(fn):
        f = ln.split()
        if not f: continue
        if f[0] in ('rho', 'mean_l', 'death_rate', 'split_rate', 'fresh_edge_share', 'count_law_ratio'): d[f[0]] = float(f[1])
        if f[0] == 'moments':
            for k, v in re.findall(r'<([^>]+)> (-?[\d.]+)', ln): d['mom_' + k] = float(v)
        if f[0] == 'HIST': d['hist'] = np.array([float(x) for x in f[2:]]); d['NB'] = int(f[1])
    return d
out = []
for p, q, name in ((9, 8, 'B32 (9,8)'), (5, 4, 'B5 (5,4)'), (3, 2, 'C2 (3,2)')):
    g = 1 / p; lam = p / q; sl = g / 2
    out.append('=== %s   uniform-phase mean q/p^2 = %.6f ; real W/N = %.5f ; real sliver share [0, g/2) = %.3f ; real count deficit (law minus actual, per piece per step) = %.4f' % (name, q / p**2, REAL[p]['WN'], REAL[p]['sliver'], REAL[p]['deficit']))
    out.append('  A    W/N (mean l)   rho        law-rho/step   sliver [0,g/2)  death/step  split/step  fresh-edge share  sigma*^2=<Var S>/<l>   C=2(1/p)/sigma*^2')
    runs = {}
    for A in (0, 1, 2, 3, 4, 8, 16, 32, 99):
        fn = '%s/E1_POP_%d_A%d.txt' % (D, p, A)
        try: d = load(fn)
        except FileNotFoundError: continue
        if 'NB' not in d: continue
        runs[A] = d; NB = d['NB']; h = d['hist']
        sliv = h[:int(round(sl * NB))].sum()
        s2 = d['mom_Var S'] / d['mom_l']
        out.append('  %-3s  %.6f      %.6f   %+.5f       %.4f          %.5f     %.5f     %.4f            %.7f            %.2f' % ('inf' if A == 99 else A, d['mean_l'], d['rho'], d['rho'] / d['count_law_ratio'] - d['rho'], sliv, d['death_rate'], d['split_rate'], d['fresh_edge_share'], s2, (2 / p / s2) if s2 > 0 else float('inf')))
    if REAL[p]['hist'] and runs:
        bins, avg, ns, W = real_hist(REAL[p]['hist'])
        out.append('  histogram (post-cut length), real tube = piece-weighted average of %d snapshots (%d pieces) from Build 346:' % (ns, W))
        hdr = '    bin              real    ' + '  '.join('A=%-5s' % ('inf' if A == 99 else A) for A in sorted(runs))
        out.append(hdr)
        for (a, b), r in zip(bins, avg):
            row = '    [%.3f, %.3f)  %.4f  ' % (a, min(b, 1.0), r)
            for A in sorted(runs):
                h = runs[A]['hist']; NB = runs[A]['NB']; i0 = int(round(a * NB)); i1 = int(round(min(b, 1.0) * NB)) if b < 9 else NB + 1
                row += '  %.4f ' % h[i0:i1].sum()
            out.append(row)
print('\n'.join(out))
