"""atoms375.py: exact post-cut length law of a real tube snapshot (windowtube checkpoint) against the age-lattice model sample.
Real lengths are exact rationals; model lengths are doubles rounded to 1e-9.  Reports the heaviest atoms and a histogram whose
bin edges sit strictly between lattice values (edges shifted by 1e-6), so no atom straddles a float rounding boundary.
usage: atoms375.py ckpt p s model_sample"""
import sys
from fractions import Fraction as Fr
from collections import Counter
fn, p, s, samp = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; q = 1 << s
f = open(fn); hd = f.readline().split(); t, n = int(hd[1]), int(hd[2])
real = Counter()
for line in f:
    pr = line.split(); aL, ML, aR, MR = int(pr[1]), int(pr[2], 16), int(pr[3]), int(pr[4], 16)
    L = Fr(MR, 2**(s * aR)) - Fr(ML, 2**(s * aL)); real[L * q / p] += 1
N = sum(real.values())
model = Counter(); M = 0
for ln in open(samp):
    model[round(float(ln.split()[0]), 9)] += 1; M += 1
print('real tube (%d,%d) snapshot t = %d, %d pieces; model sample %d pieces' % (p, q, t, N, M))
print('mean length: real %.6f  model %.6f' % (float(sum(k * v for k, v in real.items()) / N), sum(k * v for k, v in model.items()) / M))
print('heaviest exact atoms of the real tube, with the model mass at the same length:')
for k, v in real.most_common(14):
    print('  l = %-14s = %.6f   real %.4f   model %.4f' % (k, float(k), v / N, model.get(round(float(k), 9), 0) / M))
print('share of pieces sitting on an atom of mass >= 0.5%%: real %.3f  model %.3f' % (sum(v for v in real.values() if v / N >= 0.005) / N, sum(v for v in model.values() if v / M >= 0.005) / M))
w = 0.05 if p == 5 else 1 / 18; eps = 1e-6
edges = [i * w + eps for i in range(int(0.75 * (1 - 1 / p) / w) + 1)] + [10]
edges[0] = 0
print('histogram, bins [a, b) with edges shifted up by 1e-6 so lattice atoms land in the bin they visibly start:')
for a, b in zip(edges, edges[1:]):
    r = sum(v for k, v in real.items() if a <= k < b) / N; m = sum(v for k, v in model.items() if a <= k < b) / M
    print('  [%.4f, %.4f)  real %.4f  model %.4f' % (a, min(b, 1), r, m))
