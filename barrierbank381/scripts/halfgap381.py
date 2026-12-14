# Build 381 E2: half-tube record gaps vs iid-geometric and clustered predictions.
# usage: halfgap381.py half.json theta
import sys, json, math
H = json.load(open(sys.argv[1])); th = float(sys.argv[2])
q = 0.75
def emax(N):
    s = 0.0; r = 1
    while True:
        t = 1 - (1 - q ** r) ** N if N * q ** r > 1e-12 else N * q ** r
        s += t
        if q ** r * N < 1e-12: break
        r += 1
    return s
print('B seeds Rmax logN E_iid E_clust Rmax-logN Rmax-E_iid Rmax-E_clust')
acc = {k: [] for k in ('a', 'b', 'c')}
for Bs in sorted(H, key=int):
    B = int(Bs); d = H[Bs]; N = d['seeds']; R = d['Rmax']
    if B < 13: continue
    L = math.log(N) / math.log(4 / 3); Ei = emax(N); Ec = emax(th * N)
    print('%2d %9d %3d %6.2f %6.2f %6.2f %+6.2f %+6.2f %+6.2f' % (B, N, R, L, Ei, Ec, R - L, R - Ei, R - Ec))
    for k, v in (('a', R - L), ('b', R - Ei), ('c', R - Ec)):
        acc[k].append((B, v))
for lo, hi in ((13, 26), (27, 40), (13, 40)):
    out = []
    for k in 'abc':
        v = [x for (B, x) in acc[k] if lo <= B <= hi]
        m = sum(v) / len(v); sd = (sum((x - m) ** 2 for x in v) / (len(v) - 1)) ** .5
        out.append('%+.2f (sd %.2f)' % (m, sd))
    print('B %d-%d mean gaps: vs logN %s | vs E_iid %s | vs E_clust %s' % (lo, hi, *out))
