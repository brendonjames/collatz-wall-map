"""Build 317: where in [A, A+1] does the surviving mass of a tube cell live?  Reads a checkpoint (T t n peak, then
'Lhex tbL Rhex tbR' per piece) and maps each piece back to xi-space: xi = q x_T (q/p)^T, x_T = X0 p^(j-1) / q^j, j = T - tb."""
import sys
import mpmath as mp
mp.mp.dps = int(sys.argv[2]) if len(sys.argv) > 2 else 50
p, q = 9, 8
fn = sys.argv[1]
f = open(fn); T = int(f.readline().split()[1])
pts = []
for line in f:
    Lh, tL, Rh, tR = line.split()
    xs = []
    for h, tb in ((Lh, int(tL)), (Rh, int(tR))):
        j = T - tb
        x = mp.mpf(int(h, 16)) * mp.power(p, j - 1) / mp.power(q, j)
        xs.append(q * x * mp.power(mp.mpf(q) / p, T))
    pts.append(xs)
lo = min(a for a, b in pts); hi = max(b for a, b in pts)
print(f'checkpoint t = {T}: {len(pts)} pieces; surviving mass lies in xi in [{mp.nstr(lo, 52)}, {mp.nstr(hi, 52)}]  (span {mp.nstr(hi - lo, 6)})')
# histogram over 20 sub-bins of the span, and gaps
xs = sorted(a for a, b in pts)
nb = 20; H = [0] * nb
for a in xs: H[min(nb - 1, int((a - lo) / (hi - lo) * nb))] += 1
print('  pieces per 1/20 of that span:', H)
gaps = sorted(((xs[i + 1] - xs[i], xs[i]) for i in range(len(xs) - 1)), reverse=True)[:5]
print('  five largest gaps between consecutive surviving pieces:', [(mp.nstr(g, 4), mp.nstr(x, 15)) for g, x in gaps])
