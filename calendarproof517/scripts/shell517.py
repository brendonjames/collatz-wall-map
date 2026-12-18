# Build 517 E1/E2: shell-stratified rho^4 shot bound.
#   477's bound:     shot <= 2 maxdev sqrt(Z_d(rho^4)) / Z_m(rho^2)
#   stratified:      shot <= 2 sqrt( sum_r Z_d(rho^4; S_r) maxdev_r^2 ) / Z_m(rho^2),   S_r = free-run shell of the depth-d image (capped at j)
#   uniform RMS:     2 rms sqrt(Z_d(rho^4)) / Z_m(rho^2)   (not a bound; the typical-cell scale)
# maxdev_r from cal517 shell mode (raw/E1_shell_rho0.5.txt); Z_d(rho^4; S_r) exact from the depth-30 tree (occupancylock512/tree512.c in /tmp);
# true shot and 477's bound from rho4shot477/raw/ana.json (read-only).  rho = 1/2.   usage: python3 -I -B scripts/shell517.py [TREEDIR]
import os, sys, json, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
TD = sys.argv[1] if len(sys.argv) > 1 else '/tmp'
MAXD, RC, SM = 30, 40, 96
SH = {}
for ln in open(os.path.join(RAW, 'E1_shell_rho0.5.txt')):
    t = ln.split()
    if t[0] != 'SHELL': continue
    m, j, d = t[1], int(t[3]), int(t[5]); dev = float(t[9]); rms = float(t[11])
    rest = t[12:]; sh = {}
    for i in range(0, len(rest), 3): sh[int(rest[i][1:])] = (int(rest[i+1]), float(rest[i+2]))
    SH[(m, j, d)] = dict(dev=dev, rms=rms, sh=sh)
A = json.load(open(os.path.join(ROOT, 'rho4shot477', 'raw', 'ana.json')))
out = []; rows = []
for m in ('B32', 'B32P'):
    a = np.fromfile(os.path.join(TD, f'tree_{m}.bin'), dtype=np.uint64); n1 = (MAXD + 1)*(RC + 1)*SM
    cnt = a[:n1].reshape(MAXD + 1, RC + 1, SM).astype(np.float64); w4 = (1/16.0) ** np.arange(SM)
    for r in A[f'{m}_1-2']['rows']:
        j, mm, d = r['j'], r['m'], r['d']
        if (m, j, d) not in SH or d > MAXD: continue
        s = SH[(m, j, d)]
        z4 = [float(cnt[d, rr, :] @ w4) for rr in range(RC + 1)]
        Z4 = sum(z4); zsh = {rr: (z4[rr] if rr < j else sum(z4[j:])) for rr in range(j + 1)}
        strat2 = sum(zsh[rr] * s['sh'].get(rr, (0, 0.0))[1]**2 for rr in range(j + 1))
        # 477's bound is 2 dev sqrt(Z4) / Z2_m  -> rescale by the same normalisation
        norm = r['bound'] / (2 * s['dev'] * math.sqrt(Z4)) if s['dev'] > 0 else float('nan')
        strat = 2 * math.sqrt(strat2) * norm; rmsb = 2 * s['rms'] * math.sqrt(Z4) * norm
        ok = abs(r['dev'] - s['dev']) <= 1e-6 * max(1.0, r['dev'])
        rows.append(dict(m=m, j=j, mm=mm, d=d, shot=r['shot'], bound=r['bound'], strat=strat, rms=rmsb, devmatch=bool(ok)))
for m in ('B32', 'B32P'):
    out.append(f'{m} (rho = 1/2): median ratios to the true shot, by age j')
    out.append(f"{'j':>3} {'pts':>4} {'477 max bound':>14} {'stratified':>11} {'uniform rms':>12} {'strat valid':>11} {'dev matches 477':>16}")
    for j in range(1, 7):
        R = [x for x in rows if x['m'] == m and x['j'] == j and x['shot'] > 0]
        if not R: continue
        med = lambda v: float(np.median(v))
        out.append(f"{j:>3} {len(R):>4} {med([x['bound']/x['shot'] for x in R]):>14.2f} {med([x['strat']/x['shot'] for x in R]):>11.2f} {med([x['rms']/x['shot'] for x in R]):>12.2f} "
                   f"{sum(x['strat'] >= x['shot']*(1 - 1e-9) for x in R):>5}/{len(R):<5} {sum(x['devmatch'] for x in R):>8}/{len(R)}")
    out.append('')
open(os.path.join(RAW, 'E1_E2_shell.txt'), 'w').write('\n'.join(out) + '\n'); json.dump(rows, open(os.path.join(RAW, 'E1_E2_shell.json'), 'w'), indent=1)
print('\n'.join(out))
