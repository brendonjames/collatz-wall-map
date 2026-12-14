#!/usr/bin/env python3
"""N(t), W(t) every 50,000 steps from the deep run's PROG lines (W = live-weight sum as printed by the engine), plus
least-squares power-law fits log N = log c + alpha log t over t >= 100,000, and the same for W."""
import sys, re, math
rows = []
for l in open(sys.argv[1]):
    m = re.match(r'PROG t=(\d+) n=(\d+) peak=(\d+) W=([\d.]+)', l)
    if m: rows.append((int(m[1]), int(m[2]), int(m[3]), float(m[4])))
print("%9s %8s %8s %12s %10s" % ("t", "N(t)", "peak", "W(t)", "W/N"))
for t, n, pk, W in rows:
    if t % 50000 == 0: print("%9d %8d %8d %12.3f %10.5f" % (t, n, pk, W, W / n))
def fit(col):
    pts = [(math.log(r[0]), math.log(r[col])) for r in rows if r[0] >= 100000]
    k = len(pts); sx = sum(p[0] for p in pts); sy = sum(p[1] for p in pts)
    sxx = sum(p[0] ** 2 for p in pts); sxy = sum(p[0] * p[1] for p in pts)
    a = (k * sxy - sx * sy) / (k * sxx - sx * sx); b = (sy - a * sx) / k
    res = [p[1] - (a * p[0] + b) for p in pts]; sd = math.sqrt(sum(r * r for r in res) / k)
    return a, math.exp(b), sd, k
for name, col in (("N", 1), ("W", 3)):
    a, c, sd, k = fit(col)
    print("fit %s(t) ~ %.4g * t^%.3f over %d points (t >= 1e5), rms log-residual %.3f" % (name, c, a, k, sd))
