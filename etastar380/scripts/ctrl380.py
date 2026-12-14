# Build 380 controls: C2 critical relay, ghost shadows (x + delta = 0), k0 = 0 refusal, T* <= T_cell - 2 on 10^9 cells (from the
# C engine output), open/closed agreement, and the exact resolver's lookahead statistics.
import sys, os
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tstar380 import tstar, tcell, word
print("== C2: critical 3/2 tube {(3/2)^t x} in [0,1/3] u [2/3,1]; eternal relay points x = xi(u0)/4, odd u0 = 3..99 ==")
# xi(u0) = u0 + sum_t (2/3)^{t+1} e_t / 2 with the odd relay u -> (3u -+ 1)/2 (e = -1 if u = 1 mod 4 else +1). Truncate at T = 1600:
# |xi - xi_T| <= (1/2) sum_{t>=T} (2/3)^{t+1} = (2/3)^T; so (3/2)^t x is known to within (3/2)^t (2/3)^T / 4.
T = 1600; bad = 0
for u0 in range(3, 100, 2):
    u = u0; num = 0  # xi_T * 2 * 3^T = 2 u0 3^T + sum_t e_t 2^{t+1} 3^{T-t-1}
    for t in range(T):
        e = -1 if u % 4 == 1 else 1
        num += e * 2 ** (t + 1) * 3 ** (T - t - 1)
        u = (3 * u - 1) // 2 if u % 4 == 1 else (3 * u + 1) // 2
    x = F(2 * u0 * 3 ** T + num, 2 * 3 ** T * 4)
    err = F(2, 3) ** T / 4; ok = True
    for t in range(0, 501):
        y = x * F(3, 2) ** t; e = err * F(3, 2) ** t
        fr = y - (y.numerator // y.denominator)
        inside = (fr + e <= F(1, 3)) or (fr - e >= F(2, 3) and fr + e <= 1) or (fr - e >= 0 and fr + e <= F(1, 3))
        if not inside: ok = False; break
    bad += (not ok)
print(f"  48 odd u0 in 3..99: every relay point certified inside the retained set for t = 0..500 (bracketed): {bad == 0} (failures {bad})")
print("\n== Ghost shadows: x(W) + delta(W) = 0 and the integer shadows k0 = x(W) mod 2^N ==")
for (W, x) in (('(100)', F(-9, 19)), ('(1000)', F(-27, 65))):
    L = len(W) - 2; w = [int(c) for c in W[1:-1]]
    tail = sum(F(w[s % L]) * F(2, 3) ** s for s in range(L)) / (1 - F(2, 3) ** L)
    print(f"  {W}: x(W) = {x}, delta(W) = tail/3 = {tail / 3}, sum = {x + tail / 3}")
    for N in (16, 32, 48, 64):
        k0 = int(x.numerator * pow(x.denominator, -1, 2 ** N)) % 2 ** N
        ts, _ = tstar(k0); tc = tcell(k0)
        print(f"     N={N}: k0={k0}: T* = {ts}, T_cell = {tc}")
print("\n== k0 = 0 guard ==")
try:
    tstar(0); print("  FAIL: k0 = 0 accepted")
except AssertionError as ex:
    print(f"  refused: {ex}")
print("\n== open vs closed T* on 2,000 cells (they can differ only on an exact tie tau_t = 3/2) ==")
diff = sum(tstar(k)[0] != tstar(k, closed=True)[0] for k in range(1, 2001))
print(f"  differences: {diff}")
print("\n== lookahead used by the exact resolver on the decade champions ==")
for k in (5328275054, 27255143437, 9850069454682037, 56950096741513141):
    ts, n = tstar(k); print(f"  k0={k}: T* = {ts}, lookahead n = {n}")
