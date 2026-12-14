#!/usr/bin/env python3
"""Build 358 controls, exact integers throughout.
 C1 {7, 9} basin drain on B_{3,2}: X = 7 + 2^N.  Count binges / long steps until the orbit first hits 7, the step where y_t < X first
    happens, and the pure-cone slack along the way.
 C2 B_5 positive cycles 31, 37, 61 (and the 5x+1 cycles 13, 17 on y -> (5y+1)/2^v): lap words, true lap ratio (= 1), pure-cone lap
    slack (must be < 0: cycles are never pure-cone paths), floor-10 cone lap slack (> 0: infinite floor-cone paths).
 C3 negative ghosts -5, -9 on B_{3,2}: L and L' fixed points; 2-adic weight of the residues r = -5 mod 2^k grows like 3 bits/step.
 C4 Build 292's slow seed 16151 on B_{3,2}: binge sequence until the first drop, pure-cone membership of every prefix.
 C5 B_5 floor cone E_{Y0=10} (worst-case ratio (5*10+c)/(4*10) per long letter, 1/2 per H; exact rational test), weight <= 5,
    depth cap 120: capped nodes must appear (cycles 37 of weight 3, 31 and 61 of weight 5)."""
import math, sys
from fractions import Fraction as F
out = []
def P(s=''): print(s); out.append(s)
def S2(n): return bin(n).count('1')
def b32(y):
    if y % 2 == 0: return 'H', y // 2
    if y % 4 == 1: return 'S', (3 * y + 1) // 4
    if y % 8 == 3: return 'L', (9 * y + 5) // 8
    return 'l', (9 * y + 9) // 8
def b5(y):
    if y % 2 == 0: return 'H', y // 2
    if y % 4 == 3: return 'L', (5 * y + 1) // 4
    return 'l', (5 * y + 3) // 4
L3 = math.log2(3)
SL32 = {'H': -1.0, 'S': L3 - 2, 'L': 2 * L3 - 3, 'l': 2 * L3 - 3}
P("C1  {7, 9} basin drain on B_{3,2}: X = 7 + 2^N")
P(f"{'N':>4} {'weight':>6} {'end':>4} {'steps':>6} {'binges':>6} {'long':>5} {'first y<X':>9} {'min slack':>9} {'binges per bit':>14}")
for N in (10, 20, 40, 80, 160, 320, 640):
    X = 7 + (1 << N); y = X; t = 0; nb = 0; nl = 0; inb = False; drop = None; sl = 0.0; mins = 0.0
    while y not in (1, 7) and t < 100000:
        c, y = b32(y); t += 1; sl += SL32[c]; mins = min(mins, sl)
        if c in 'Ll': nl += 1; nb += (not inb); inb = True
        else: inb = False
        if drop is None and y < X: drop = t
    P(f"{N:>4} {S2(X):>6} {y:>4} {t:>6} {nb:>6} {nl:>5} {str(drop):>9} {mins:>9.2f} {nb / N:>14.4f}")
P("  the drain ends on the cycle {7, 9} (lap l S, slack -0.2451 bits per lap) or on the fixed point 1 (lap S, -0.415); either way y_t < X from step 2 on")
P()
P("C2  positive cycles: lap word, true lap ratio, pure-cone lap slack, floor-10 cone lap slack")
def lap(f, y0):
    y = y0; w = ''
    while True:
        c, y = f(y); w += c
        if y == y0: return w
for name, f, y0, slopes, fl in (('B5', b5, 31, None, None), ('B5', b5, 37, None, None), ('B5', b5, 61, None, None)):
    w = lap(f, y0)
    U = sum(c in 'Ll' for c in w); Kb = sum(2 if c in 'Ll' else 1 for c in w)
    pure = U * math.log2(5) - Kb
    flo = sum(math.log2((50 + (1 if c == 'L' else 3)) / 40) if c in 'Ll' else -1 for c in w)
    P(f"  {name} cycle {y0}: lap {w}, weight S2 = {S2(y0)}, 5^{U} vs 2^{Kb}: pure-cone lap slack {pure:+.4f} (5^U >= 2^Kb: {5**U >= 2**Kb}); floor-10 lap slack {flo:+.4f}")
def fivex(y):
    y = 5 * y + 1; v = 0
    while y % 2 == 0: y //= 2; v += 1
    return v, y
for y0 in (13, 17):
    y = y0; U = 0; Kb = 0; laps = []
    while True:
        v, y = fivex(y); U += 1; Kb += v; laps.append(y)
        if y == y0: break
    P(f"  5x+1 cycle {y0}: orbit {[y0] + laps[:-1]}, 5^{U} vs 2^{Kb}: pure-cone lap slack {U*math.log2(5)-Kb:+.4f}, true lap ratio exactly 1")
P("  every positive cycle has pure-cone lap slack < 0 (its constants c > 0 carry the rest) and is therefore NOT a pure-cone path,")
P("  but it IS an infinite path of any floor cone whose floor sits at or below the cycle (floor-10 slack > 0)")
P()
P("C3  negative ghosts on B_{3,2}: L fixes -5, L' fixes -9; least residues r_k = -5 mod 2^k")
for g, c in ((-5, 'L'), (-9, 'l')):
    y = g
    for _ in range(3): cc, y2 = b32(y % (1 << 64) - (1 << 64) if False else y); assert b32(y)[1] == y, "fixed"
    row = [(k, S2(g % (1 << k))) for k in (30, 60, 120, 240)]
    P(f"  ghost {g}: letter {b32(g)[0]} forever, residue weights {row}  (weight grows ~ k: infinite weight, never in a capped tree)")
P()
P("C4  Build 292's slow seed 16151 on B_{3,2}")
X = 16151; y = X; t = 0; nb = 0; nl = 0; inb = False; runs = []; cur = 0; U = 0; Kb = 0; allcone = True; firstout = None
while True:
    c, y = b32(y); t += 1
    U += {'H': 0, 'S': 1, 'L': 2, 'l': 2}[c]; Kb += {'H': 1, 'S': 2, 'L': 3, 'l': 3}[c]
    if 3 ** U < 2 ** Kb and firstout is None: firstout = t
    if c in 'Ll': nl += 1; cur += 1; nb += (not inb); inb = True
    else:
        inb = False
        if cur: runs.append(cur); cur = 0
    if y < X: break
if cur: runs.append(cur)
P(f"  16151 (weight {S2(X)}): drops below itself at step {t}, binges {nb} {runs}, long steps {nl}; first prefix outside the pure cone: {firstout}")
P()
P("C5  B_5 floor cone E_10 (exact rationals), weight <= 5, depth cap 120")
LETB5 = [('H', 1, 0, 1, 0), ('L', 2, 3, 5, 1), ('l', 2, 1, 5, 3)]
RAT = {'H': F(1, 2), 'L': F(51, 40), 'l': F(53, 40)}
KM, CAP = 5, 120
cnt = [0] * (KM + 1); capped = [0] * (KM + 1); capex = {}
def rec(z, U, w, m, prod, word):
    cnt[w] += 1
    if m >= CAP:
        capped[w] += 1; capex.setdefault(w, word); return
    PU = 5 ** U
    for name, k, e, mult, c in LETB5:
        mod = 1 << k
        b = next(b for b in range(mod) if (z + PU * b) % mod == e)
        w2 = w + S2(b)
        if w2 > KM: continue
        p2 = prod * RAT[name]
        if p2 < 1: continue
        t = z + PU * b
        rec((mult * t + c) // mod, U + (name != 'H'), w2, m + 1, p2, word + name)
rec(0, 0, 0, 0, F(1), '')
for w in range(KM + 1):
    P(f"  weight {w}: nodes {cnt[w]}, depth-capped nodes {capped[w]}" + (f", e.g. word {capex[w][:40]}..." if w in capex else ''))
P("  capped nodes at weight >= 3 = infinite floor-cone paths: long steps and binges both unbounded there (L_cone = B_cone = infinity)")
if len(sys.argv) > 1: open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
