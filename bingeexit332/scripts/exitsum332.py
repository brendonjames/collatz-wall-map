# Summarise E2_1_exit_*.txt: per K, total terminals, fraction dw<=0, global min dw, max binge depth, deepest dw<=0 depth
import sys, re
for fn in sys.argv[1:]:
    print(fn.split('/')[-1]); print(f"{'K':>3} {'nodes':>11} {'terminal':>11} {'frac_dw<=0':>10} {'min_dw':>6} {'max_m':>5} {'deep_neg_m':>10} {'m/K':>6} {'mean_ratio':>10}")
    for blk in open(fn).read().split('MACHINE')[1:]:
        L = blk.strip().split('\n'); K = int(L[0].split()[2]); nodes = int(L[0].split()[4])
        rows = [list(map(float, l.split())) for l in L[2:] if re.match(r'^\s*\d', l)]
        T = sum(r[1] for r in rows); neg = sum(r[4] for r in rows); mn = min(r[2] for r in rows); mx = max(r[0] for r in rows)
        rat = sum(r[1]*r[3] for r in rows)/T
        dn = int([l for l in L if l.startswith('deepest')][0].split()[4])
        print(f"{K:>3} {nodes:>11} {int(T):>11} {neg/T:>10.4f} {int(mn):>6} {int(mx):>5} {dn:>10} {dn/K:>6.3f} {rat:>10.4f}")
