"""anabeam345.py: anatomy of the far-bit champions. For each champion x (far mode: the newest bit is the top bit b),
parent = x - 2^b; report the parent's cone life Lp, the back-off d = Lp - b (how far behind the parent's death the bit lands)
and the gain L - Lp. Also the slack U*log2(3) - t at the bit position and at death."""
import sys, ast, math
def T(y): return (3 * y + 1) >> 1 if y & 1 else y >> 1
UMAX = 40000; FL = []; p = 1
for u in range(UMAX): FL.append(p.bit_length() - 1); p *= 3
def life(x):
    t = U = 0; y = x
    while True:
        o = y & 1; U2 = U + o
        if t + 1 > FL[U2]: return t
        y = (3 * y + 1) >> 1 if o else y >> 1; t += 1; U = U2
rows = []
for line in open(sys.argv[1]):
    if not line.startswith('K ') or 'K/L' not in line: continue
    q = line.split(); K = int(q[1]); L = int(q[3]); bits = ast.literal_eval(line[line.index('bits') + 5:].strip())
    b = max(bits); x = sum(1 << c for c in bits); Lp = life(x - (1 << b))
    rows.append((K, L, Lp, Lp - b, L - Lp))
for r in rows[:12] + rows[-5:]: print('K %3d  L %6d  parent life %6d  back-off d %4d  gain %4d' % r)
ds = [r[3] for r in rows if r[0] >= 20]; gs = [r[4] for r in rows if r[0] >= 20]
print('K >= 20: mean back-off %.1f (median %d, max %d), mean gain %.1f (median %d, min %d, max %d)' % (sum(ds) / len(ds), sorted(ds)[len(ds) // 2], max(ds), sum(gs) / len(gs), sorted(gs)[len(gs) // 2], min(gs), max(gs)))
a = math.log2(3) - 1
th = -math.log(a) / (1 + a); f = 0.5 * (math.exp(a * th) + math.exp(-th)); lam = -math.log(f)
print('free-walk survival rate of the slack walk (+log2(3/2) or -1, fair): Lambda = %.6f per step, 1/Lambda = %.2f steps' % (lam, 1 / lam))
