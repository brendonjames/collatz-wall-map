#!/usr/bin/env python3
"""cclosed392.py -- E1/E2 of Build 392.
 1. Exact counts S_open, S_closed from the word automaton (words392.dp_counts) to NDP; match against Build 360's class
    counter (r <= 50); deficit, y(n) = R(Deficit)(n) = n + 1 - x(n).
 2. The closed formula y(n) = alpha(n) + beta2(n-1) + beta3(n-1) from the greedy digits g (ell_s = g_s, ell_0 = ell_{-1} = 0):
      alpha(s) = [ell_s = 1] + [ell_{s-1} ell_s = 10] + [ell_{s-2} ell_{s-1} ell_s = 101]
      beta2(s) = [ell_{s-1} ell_s = 10] [g_{s+1} = 0],   beta3(s) = [ell_{s-2} ell_{s-1} ell_s = 101]
    checked against the automaton for every n <= NDP.
 3. Certified enclosures with exact rationals (z = 2/3, truncation at NT, tails bounded with 0 <= d_j <= 1, 0 <= y <= 2):
      c_open = 1 / ((1 - z) z D'(z)),  c_closed = c_open (3 - Y(z)/3),  Y(z) = sum y(n) z^n.
usage: cclosed392.py OUTDIR NDP NT"""
import sys, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/closeddrip392/scripts')
from fractions import Fraction as F
from words392 import greedy, point_word, dp_counts

def dec(q, nd):
    """floor of q to nd decimals, as a string"""
    s = '-' if q < 0 else ''; q = abs(q)
    ip = q.numerator // q.denominator; fr = q - ip
    digs = (fr * 10 ** nd).numerator // (fr * 10 ** nd).denominator
    return f'{s}{ip}.{digs:0{nd}d}'

def main():
    outd, NDP, NT = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    o = open(outd + '/E1_E2_cclosed.txt', 'w')
    def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
    t0 = time.time()
    g = greedy(max(NDP, NT) + 5)
    So, Sc, P, Po, ns = dp_counts(NDP)
    w(f'== automaton counts to n = {NDP}: {ns} live states at the end, {time.time() - t0:.1f} s')
    ref = [l.split() for l in open('/mnt/project-files/rationaltube360/raw/P0_2_spectrum_r50.txt') if l.startswith('S ')]
    mo = sum(int(r[2]) != So[int(r[1])] for r in ref); mc = sum(int(r[3]) != Sc[int(r[1])] for r in ref)
    w(f'   vs Build 360 class counter (r = 0..50): S_open mismatches {mo}, S_closed mismatches {mc}; S_closed(50) = {Sc[50]}')
    Pt = [sum(So[:n]) for n in range(NDP + 1)]
    w(f'   point pairs P(n) = sum_(j<n) S_open(j) (births never die): {Pt == P}')
    Def = [So[n] + P[n] - Sc[n] for n in range(NDP + 1)]
    R = lambda f, n: f[n] - sum(f[n - j] for j in range(1, n + 1) if g[j - 1])
    x = [R(Sc, n) for n in range(NDP + 1)]; y = [R(Def, n) for n in range(NDP + 1)]
    w(f'   R(S_open) = 1 for all n: {all(R(So, n) == 1 for n in range(NDP + 1))};  y(n) = n + 1 - x(n): {all(y[n] == n + 1 - x[n] for n in range(NDP + 1))}')
    w(f'   y(0..120) = {"".join(map(str, y[:121]))}')
    w(f'   y range on 0..{NDP}: [{min(y)}, {max(y)}]')
    inc = [x[0]] + [x[i] - x[i - 1] for i in range(1, 51)]
    w(f'   inc(0..50) = {"".join(map(str, inc))}  (Build 360: 101012211011111110122111111011211101121011211101111)')
    # closed formula
    def ell(s): return g[s - 1] if s >= 1 else 0
    def alpha(s): return int(ell(s) == 1) + int((ell(s - 1), ell(s)) == (1, 0)) + int((ell(s - 2), ell(s - 1), ell(s)) == (1, 0, 1))
    def beta2(s): return int((ell(s - 1), ell(s)) == (1, 0) and g[s] == 0) if s >= 0 else 0
    def beta3(s): return int((ell(s - 2), ell(s - 1), ell(s)) == (1, 0, 1)) if s >= 0 else 0
    yf = lambda n: alpha(n) + beta2(n - 1) + beta3(n - 1)
    mm = sum(yf(n) != y[n] for n in range(NDP + 1))
    w(f'== closed formula y(n) = alpha(n) + beta2(n-1) + beta3(n-1): mismatches against the automaton on 0..{NDP}: {mm}')
    w(f'   greedy digits g_1..g_80 = {"".join(map(str, g[:80]))}  (no two adjacent 1s: {all(not (g[i] and g[i + 1]) for i in range(len(g) - 1))})')
    # certified constants
    z = F(2, 3)
    D1 = sum(F(j) * g[j - 1] * z ** (j - 1) for j in range(1, NT + 1))
    # tail of D'(z): 0 <= sum_{j > NT} j d_j z^(j-1) <= sum_{j > NT} j z^(j-1) = z^NT (NT + 1 - NT z) / (1 - z)^2
    tD = z ** NT * (NT + 1 - NT * z) / (1 - z) ** 2
    co_lo = 1 / ((1 - z) * z * (D1 + tD)); co_hi = 1 / ((1 - z) * z * D1)
    Yp = sum(F(yf(n)) * z ** n for n in range(NT + 1))
    tY = 2 * z ** (NT + 1) / (1 - z)
    bk_lo = 3 - (Yp + tY) / 3; bk_hi = 3 - Yp / 3
    cc_lo = co_lo * bk_lo; cc_hi = co_hi * bk_hi
    # also the sum of D(z) itself: must be 1 (greedy expansion of 1)
    Dz = sum(F(g[j - 1]) * z ** j for j in range(1, NT + 1))
    w(f'== certified enclosures, truncation NT = {NT} (exact rationals; tails: 0 <= d_j <= 1, 0 <= y <= 2 PROVED)')
    w(f'   sum_(j<=NT) d_j z^j = 1 - {float(1 - Dz):.3e} (the greedy expansion of 1)')
    w(f'   c_open   in [{dec(co_lo, 60)},')
    w(f'               {dec(co_hi, 60)}]  width {float(co_hi - co_lo):.2e}')
    w(f'   bracket 3 - Y(2/3)/3 in [{dec(bk_lo, 60)}, {dec(bk_hi, 60)}]')
    w(f'   c_closed in [{dec(cc_lo, 60)},')
    w(f'               {dec(cc_hi, 60)}]  width {float(cc_hi - cc_lo):.2e}')
    w(f'   ratio c_closed / c_open in [{dec(bk_lo, 55)}, {dec(bk_hi, 55)}]')
    # reconstruct S_closed(50) from y via the renewal
    xs = [n + 1 - yf(n) for n in range(51)]
    S = []
    for n in range(51): S.append(xs[n] + sum(S[n - j] for j in range(1, n + 1) if g[j - 1]))
    w(f'   S_closed reconstructed from the formula for y (renewal): S_closed(50) = {S[50]} (Build 360: 2205649498): {S[50] == 2205649498}; all n <= 50 equal: {S == Sc[:51]}')
    w(f'   Build 360 CONDITIONAL bracket [3.459183051809822, 3.459183061540016] contains the new enclosure: {F(3459183051809822, 10 ** 15) <= cc_lo and cc_hi <= F(3459183061540016, 10 ** 15)}')
    w(f'   ({time.time() - t0:.1f} s)')
    o.close()

main()
