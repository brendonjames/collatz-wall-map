# Build 383 controls.
# C1: base 4 (4/2) chart puts 1..4096 into 2 depth-10 cylinders (no lattice).
# C2: critical odd 3/2 relay (every odd u stays odd): N_n(X) - V_n(X) with V = (X-1)/2, |N - V| <= 1 forever.
# C3: negative ghosts: relay -5, -9 legal forever; half tube -9/19 legal forever, and its eternal
#     candidate x0 - G is exactly 0 (the phantom law), as for 0 itself; -1/2 (word 1^inf) is refused.
# usage: ctrl383.py out.txt
import sys, importlib.util
from fractions import Fraction as F
spec = importlib.util.spec_from_file_location("sk", "/mnt/project-files/skewadic347/scripts/skewadic347.py")
sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
out = open(sys.argv[1], "w")
def w(s): print(s); out.write(s + "\n")
cyl = {}
for m in range(1, 4097): cyl.setdefault(tuple(sk.M42.encode(m, 10)), 0); cyl[tuple(sk.M42.encode(m, 10))] += 1
w("C1 4/2: m = 1..4096 land in %d depth-10 cylinders, sizes %s" % (len(cyl), sorted(cyl.values())))
for X in (100, 1000, 10000, 100000):
    worst = 0
    for n in (1, 5, 10, 20, 40):
        c = 0
        for u in range(1, X + 1, 2):
            z = u; ok = True
            for _ in range(n):
                z = (3 * z - 1) // 2 if z % 4 == 1 else (3 * z + 1) // 2
                if z % 2 == 0: ok = False; break
            c += ok
        worst = max(worst, abs(F(c) - F(X - 1, 2)))
    w("C2 critical odd relay X = %d: max over n in {1,5,10,20,40} of |N_n - V_n| = %s (V = (X-1)/2 never decays)" % (X, worst))
for x in (-5, -9):
    wd = sk.M98.encode(x, 400)
    w("C3 relay ghost %d: 400 digits all in {3,7}: %s" % (x, set(wd) <= {3, 7}))
def tails_ok(wd):
    r = F(0)
    for e in reversed(wd):
        r = e + F(2, 3) * r
        if r >= F(3, 2): return False
    return True
for xq in (F(-9, 19), F(0), F(-1, 2), F(-3, 19)):
    z = xq; wd = []
    for _ in range(300):
        e = z.numerator % 2; wd.append(e); z = (3 * z + e) / 2
    negG = sum(F(e) * F(2, 3) ** t for t, e in enumerate(wd)) / 3
    w("C3 half tube %s: word %s..., prefix rule 300 letters: %s, -G = %.12f, x0 - G = %.3e" %
      (xq, "".join(map(str, wd[:12])), tails_ok(wd), float(negG), float(xq + negG)))
