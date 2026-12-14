"""hist346.py: piece-length histogram of a windowtube checkpoint, against the uniform-phase renewal density.
Checkpoint lines: H aL ML aR MR, x = q^BLK H + M / 2^(s age). A stored piece is a stretched piece at time t (not yet cut),
so its length L = lam_R - lam_L, and l = (q/p) L is its post-cut length one step earlier, the variable of the renewal operator.
usage: hist346.py ckpt p s nu.npy [label]"""
import sys, numpy as np
fn, p, s = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); q = 1 << s
f = open(fn); hd = f.readline().split(); t, n = int(hd[1]), int(hd[2])
ls = []
for line in f:
    parts = line.split()
    aL, ML, aR, MR = int(parts[1]), parts[2], int(parts[3]), parts[4]
    eL, eR = s * aL, s * aR; e = max(eL, eR)
    num = (int(MR, 16) << (e - eR)) - (int(ML, 16) << (e - eL))
    ls.append(num * q / (p * 2.0 ** e) if e < 1000 else float((num * q) >> (e - 60)) / (p * 2.0 ** 60))
ls = np.array(ls); g = 1.0 / p; lam = p / q; top = 1 - g
nu = np.load(sys.argv[4]); cen, m = nu[0], nu[1]
print('%s t = %d, pieces %d: mean post-cut length %.6f (uniform-phase law q/p^2 = %.6f), ratio %.4f; max %.4f; pieces above the split threshold %.4f: %.4f (law %.4f)'
      % (sys.argv[5] if len(sys.argv) > 5 else fn, t, n, ls.mean(), g / lam, ls.mean() / (g / lam), ls.max(), g / lam, (ls > g / lam).mean(), m[cen > g / lam].sum()))
nb = 12; edges = np.linspace(0, top * 0.75, nb + 1)
h, _ = np.histogram(ls, bins=edges)
for j in range(nb):
    sel = (cen >= edges[j]) & (cen < edges[j + 1])
    print('  [%.3f, %.3f)  tube %.4f   law %.4f' % (edges[j], edges[j + 1], h[j] / len(ls), m[sel].sum()))
print('  tail >= %.3f      tube %.4f   law %.4f' % (edges[-1], (ls >= edges[-1]).mean(), m[cen >= edges[-1]].sum()))
