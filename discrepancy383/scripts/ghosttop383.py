# Build 383 E2: -G on the top-50 deepest cells of every binary octave B = 16..40 (381's half.json),
# and on the octave champions; uniform law on [0, 1/2) is the prediction (PROVED for tape survivors).
# usage: ghosttop383.py half.json out.txt
import sys, json, math
from fractions import Fraction as F
H = json.load(open(sys.argv[1])); out = open(sys.argv[2], "w")
def w(s): print(s); out.write(s + "\n")
def negG(k, steps=80):
    acc = 0
    for t in range(steps):
        e = k & 1; acc += e * (2 ** t) * 3 ** (steps - 1 - t); k = (3 * k + e) // 2
    return float(F(acc, 3 ** steps))
for lo, hi in ((16, 28), (29, 40), (16, 40)):
    allv = []; ch = []; top5 = []
    for B in range(lo, hi + 1):
        top = H[str(B)]["top50"][:50]
        allv += [negG(k) for (_, k) in top]; top5 += [negG(k) for (_, k) in top[:5]]
        ch.append(negG(H[str(B)]["champion"]))
    def summ(v):
        u = [x / 0.5 for x in v]; m = sum(u) / len(u)
        bins = [0] * 5
        for x in u: bins[min(4, int(x * 5))] += 1
        return "n=%d mean percentile %.3f (uniform 0.500, sd %.3f), quintiles %s" % (len(u), m, 0.2887 / math.sqrt(len(u)), bins)
    w("B=%d..%d top-50 cells: %s" % (lo, hi, summ(allv)))
    w("B=%d..%d top-5 cells:  %s" % (lo, hi, summ(top5)))
    w("B=%d..%d champions:   %s" % (lo, hi, summ(ch)))
