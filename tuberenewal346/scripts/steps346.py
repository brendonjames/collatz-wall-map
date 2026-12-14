"""steps346.py: along a real tube run (STEPS file "t n W"), test the uniform-phase count law
E[N(t+1)] = (1-g) N(t) + lam W(t) (W = (q/p) * total stretched length = total post-cut length), and the mean W/N.
usage: steps346.py STEPS p q"""
import sys
fn, p, q = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); g = 1 / p; lam = p / q
rows = [l.split() for l in open(fn)]; rows = [(int(a), int(b), float(c)) for a, b, c in (r for r in rows if len(r) == 3)]
for lo, hi in ((1000, 50000), (50000, 150000), (150000, 300000), (300000, 400000), (1000, 400000)):
    seg = [r for r in rows if lo <= r[0] < hi]
    nxt = {r[0]: r[1] for r in rows}
    S_act = sum(nxt[r[0] + 1] for r in seg if r[0] + 1 in nxt); S_pred = sum((1 - g) * r[1] + lam * r[2] for r in seg if r[0] + 1 in nxt)
    SN = sum(r[1] for r in seg); SW = sum(r[2] for r in seg)
    print('t in [%d, %d): sum N(t+1) = %d, uniform-phase prediction %.1f, ratio %.5f; per-piece-step excess (pred - actual)/N = %.5f; W/N = %.5f (law q/p^2 = %.5f, ratio %.4f)'
          % (lo, hi, S_act, S_pred, S_act / S_pred, (S_pred - S_act) / SN, SW / SN, q / p ** 2, SW / SN / (q / p ** 2)))
