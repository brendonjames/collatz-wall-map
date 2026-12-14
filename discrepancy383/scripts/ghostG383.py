# Build 383 E2: the real ghost limit -G(k0) = (1/3) sum_t eps_t(k0) (2/3)^t on the half tube
# (eps_t = parity of the orbit of k0 under k -> ceil(3k/2)), 60 exact steps, tail <= (2/3)^60.
# Groups: all k0 in [1, 2^18]; tape survivors at B = 26 and B = 30 (B-bit cells with T_cell >= B+1);
# deep survivors m <= 2^34 with T_cell >= 60; the decade / octave champions.
# Prediction for survivors: the invariant step density of the greedy 3/2 digit map, u = 2 delta,
#   h(u) = sum_j (2/3)^j [u < r_j],  r_0 = 1, r_j = greedy remainders of 1.
# usage: ghostG383.py ./sieve out.txt
import sys, subprocess, math
from fractions import Fraction as F
SIEVE = sys.argv[1]; out = open(sys.argv[2], "w")
def w(s=""): print(s); out.write(s + "\n"); out.flush()
STEPS = 60
def negG(k):
    s = 0; p = 1  # exact: s / 3^t scaled -> use integers: sum eps_t 2^t 3^(STEPS-1-t)
    acc = 0
    for t in range(STEPS):
        e = k & 1; acc += e * (2 ** t) * 3 ** (STEPS - 1 - t); k = (3 * k + 1) // 2 if e else k // 2 * 3 // 1 if False else (3 * k + e) // 2
    return F(acc, 3 ** STEPS)  # (1/3) sum eps_t (2/3)^t truncated, exact
TAIL = float(F(2, 3) ** STEPS)
def hist(vals, lo, hi, nb):
    h = [0] * nb; amb = 0
    for v in vals:
        x = float(v); b = int((x - lo) / (hi - lo) * nb)
        edge = lo + (hi - lo) * round((x - lo) / (hi - lo) * nb) / nb
        if abs(x - edge) < TAIL and 0 < round((x - lo) / (hi - lo) * nb) < nb: amb += 1
        h[min(max(b, 0), nb - 1)] += 1
    return h, amb
# prediction
d = []; r = F(1); rs = [F(1)]
for j in range(200):
    x = F(3, 2) * r; dj = int(x >= 1); d.append(dj); r = x - dj; rs.append(r)
def pred_bins(nb):
    tot = sum(float(F(2, 3) ** j) * float(rs[j]) / 2 for j in range(200))
    out = []
    for i in range(nb):
        a, b = 0.5 * i / nb, 0.5 * (i + 1) / nb
        m = sum(float(F(2, 3) ** j) * max(0.0, min(b, float(rs[j]) / 2) - a) for j in range(200))
        out.append(m / tot)
    return out
P = pred_bins(10)
def show(name, vals):
    n = len(vals)
    if n == 0: return
    fl = [float(v) for v in vals]
    inside = sum(1 for x in fl if x < 0.5)
    h, amb = hist([v for v in vals if float(v) < 0.5], 0.0, 0.5, 10)
    m = sum(fl) / n
    w("%s: n = %d, mean -G = %.4f, share in [0, 1/2) = %.4f, ambiguous-bin cases %d" % (name, n, m, inside / n, amb))
    w("   10 bins on [0,1/2): " + " ".join("%.3f" % (c / max(1, inside)) for c in h))
    if inside >= 200:
        tv = 0.5 * sum(abs(c / inside - p) for c, p in zip(h, P))
        chi = sum((c - inside * p) ** 2 / (inside * p) for c, p in zip(h, P) if p > 0)
        w("   vs greedy-map density: total variation %.4f, chi-square %.1f on 9 dof" % (tv, chi))
w("prediction (greedy 3/2 map invariant density, 10 bins on [0,1/2)): " + " ".join("%.3f" % p for p in P))
# 1. bulk
bulk = [negG(k) for k in range(1, (1 << 18) + 1)]
h, amb = hist(bulk, 0.0, 1.0, 20)
w("bulk k0 in [1, 2^18]: n = %d, mean %.5f (fair-coin value 1/2), share below 1/2: %.4f" % (len(bulk), sum(float(v) for v in bulk) / len(bulk), sum(1 for v in bulk if v < F(1, 2)) / len(bulk)))
w("   20 bins on [0,1]: " + " ".join("%.4f" % (c / len(bulk)) for c in h))
show("bulk restricted to [0,1/2)", [v for v in bulk if v < F(1, 2)])
# 2. tape survivors
for B in (26, 30):
    p = subprocess.run([SIEVE, str(1 << (B - 1)), str((1 << B) - 1), "0", str(B + 1)], capture_output=True, text=True)
    ks = [int(l.split()[1]) for l in p.stdout.split("\n") if l.startswith("CAND")]
    show("tape survivors B = %d" % B, [negG(k) for k in ks])
# 3. deep survivors
p = subprocess.run([SIEVE, "1", str(1 << 34), "0", "60"], capture_output=True, text=True)
ks = [(int(l.split()[1]), int(l.split()[2])) for l in p.stdout.split("\n") if l.startswith("CAND")]
show("deep survivors m <= 2^34, T_cell >= 60", [negG(k) for k, t in ks])
show("deeper survivors m <= 2^34, T_cell >= 66", [negG(k) for k, t in ks if t >= 66])
# 4. champions
champs = [4, 53, 149, 8101, 690773, 9547742, 13272845, 60983717, 119104516, 396683704, 3097089134, 5328275054,
          14007075598, 27255143437, 704731028141, 8255931584461, 62715017180782, 119619616250377,
          9850069454682037, 14775104182023056]
w("champions (k0: -G, percentile of -G under the greedy-map density):")
def cdf(x):
    tot = sum(float(F(2, 3) ** j) * float(rs[j]) / 2 for j in range(200))
    return sum(float(F(2, 3) ** j) * min(x, float(rs[j]) / 2) for j in range(200)) / tot
vals = []
for k in champs:
    g = negG(k); vals.append(float(g)); w("   %d: %.10f  (%.3f)" % (k, float(g), cdf(float(g))))
w("champion -G mean %.4f; percentiles mean %.3f (uniform would give 0.5)" % (sum(vals) / len(vals), sum(cdf(v) for v in vals) / len(vals)))
