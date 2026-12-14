# Build 383 P0: the half-tube count three ways, and c_open to 50 certified digits.
# (1) renewal N(n) = 1 + sum_{j<=n, d_j=1} N(n-j) from the greedy 3/2 digits d_j of 1;
# (2) 351's backward count: words w (length n) with every tail of w0^inf < 3/2, via the C counter
#     backcount383 (state N_k = d 3^(k-1) + 2 N_(k-1), legal iff 2 N_k < 3^k);
# (3) 334's residue-class tree count (spectrum334.count, half-open), n <= 26.
# c_open = 1 / ((1 - z) z D'(z)), z = 2/3, D'(z) = sum_j j d_j z^(j-1): exact partial sum to J plus
# the exact tail bound sum_{j>J} j z^(j-1) = ((J+1) z^J (1-z) + z^(J+1)) / (1-z)^2.
# usage: copen383.py backcount_output.txt out.txt
import sys, importlib.util
from fractions import Fraction as F
from decimal import Decimal, getcontext
getcontext().prec = 120
out = open(sys.argv[2], "w")
def w(s): print(s); out.write(s + "\n"); out.flush()
J = 480
d = []; r = F(1); rs = []
for j in range(J):
    x = F(3, 2) * r; dj = int(x >= 1); d.append(dj); r = x - dj; rs.append(r)
z = F(2, 3)
# exact identity: sum_{j<=J} d_j z^j = 1 - z^J r_J
partial = sum(F(d[j - 1]) * z ** j for j in range(1, J + 1))
w("check D(2/3) partial sum identity: sum_{j<=J} d_j z^j == 1 - z^J r_J : %s" % (partial == 1 - z ** J * rs[-1]))
Dp_lo = sum(F(j * d[j - 1]) * z ** (j - 1) for j in range(1, J + 1))
tail = (F(J + 1) * z ** J * (1 - z) + z ** (J + 1)) / (1 - z) ** 2
Dp_hi = Dp_lo + tail
c_hi = 1 / ((1 - z) * z * Dp_lo); c_lo = 1 / ((1 - z) * z * Dp_hi)
def dec(q): return Decimal(q.numerator) / Decimal(q.denominator)
w("D'(2/3) in [%s, %s]" % (str(dec(Dp_lo))[:72], str(dec(Dp_hi))[:72]))
w("c_open in  [%s,\n            %s]" % (str(dec(c_lo))[:72], str(dec(c_hi))[:72]))
lo, hi = str(dec(c_lo)), str(dec(c_hi)); k = 0
while k < min(len(lo), len(hi)) and lo[k] == hi[k]: k += 1
w("certified agreeing digits: %s  (%d digits after the point)" % (lo[:k], k - 2))
w("tail bound width: %.3e" % float(tail))
w("greedy 3/2 digits of 1 (first 90): " + "".join(map(str, d[:90])))
# counts
N = [1]
for n in range(1, 201): N.append(1 + sum(N[n - j] for j in range(1, n + 1) if d[j - 1]))
back = {}
for l in open(sys.argv[1]):
    p = l.split()
    if p and p[0] == "S": back[int(p[1])] = int(p[2])
spec = importlib.util.spec_from_file_location("sp", "/mnt/project-files/halftube334/scripts/spectrum334.py")
src = open("/mnt/project-files/halftube334/scripts/spectrum334.py").read().split("d = []; r = F(1)")[0]
ns = {"__name__": "x"}; exec(compile(src.replace("RMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 28", "RMAX = 26"), "spectrum334", "exec"), ns)
tree = ns["count"](0, 26)
bad = 0
w(" n  renewal N(n)  backward S(n)  tree S_open(n)")
for n in range(1, max(back) + 1):
    t = tree[n] if n <= 26 else None
    ok = (N[n] == back[n]) and (t is None or t == N[n]); bad += (not ok)
    if n <= 12 or n % 3 == 0: w("%2d %13d %14d %15s %s" % (n, N[n], back[n], "-" if t is None else str(t), "" if ok else "MISMATCH"))
w("differences over n = 1..%d: %d" % (max(back), bad))
for n in (50, 100, 150, 200):
    w("N(%d)/(3/2)^%d = %s" % (n, n, str(dec(F(N[n]) / F(3, 2) ** n))[:40]))
# the size of the next correction: second-largest root modulus of 1 - D(x)
