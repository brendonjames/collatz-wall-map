"""e2_lowweight410.py (Build 410): upper bounds on the FULL two-time carry cost
   Delta_m = min { S2(n) + S2(L^m n) : n >= 1, L^m n != 0 }      (no window)
from both ends, in exact Python integers:
   forward  : every admissible input n of binary weight <= WIN with all bits below EXP_F, run m = 1..MMAX steps;
   backward : every admissible output w of weight <= WOUT with bits below EXP_B, pulled back m steps by the exact inverse
              (every map here is injective on its domain; the inverse is tested by re-applying the forward map).
The minimum of the two is an upper bound for Delta_m; the trivial lower bound is 2 (both weights >= 1).
usage: e2_lowweight410.py SYSTEM MMAX WIN EXP_F WOUT EXP_B"""
import sys, itertools
name, MMAX, WIN, EF, WOUT, EB = sys.argv[1], *map(int, sys.argv[2:])
def s2(x): return bin(x).count('1')
def fw(x):
    if name == 'twin': return (9 * x + 4) // 8 if x >= 4 else None
    if name == 'relay32':
        if x < 3 or x % 2 == 0: return None
        return (3 * x + 1) // 2 if x % 4 == 3 else (3 * x - 1) // 2
    if name == 'b32y':
        r = x % 8
        return (9 * x + 5) // 8 if r == 3 else (9 * x + 9) // 8 if r == 7 else None
    if name == 'b32z':
        if x < 8: return None
        r = x % 8
        return (9 * x - 2) // 8 if r == 2 else (9 * x + 2) // 8 if r == 6 else None
    raise SystemExit('unknown system')
def bw(w):  # exact inverse: the unique x with fw(x) == w, or None
    if name in ('twin', 'b32y', 'b32z'):
        c = (8 * w) // 9
        for x in (c - 1, c, c + 1, c + 2):
            if x >= 1 and fw(x) == w: return x
        return None
    if name == 'relay32':
        for x in ((2 * w - 1) // 3, (2 * w + 1) // 3):
            if x >= 3 and fw(x) == w: return x
        return None
def lowweight(wmax, emax):
    for k in range(1, wmax + 1):
        for bits in itertools.combinations(range(emax), k): yield sum(1 << b for b in bits)
best = [None] * (MMAX + 1); who = [None] * (MMAX + 1)
def note(m, v, tag):
    if best[m] is None or v < best[m]: best[m] = v; who[m] = tag
nf = nb = 0
for n in lowweight(WIN, EF):
    x = n; s = s2(n)
    if fw(x) is None: continue
    nf += 1
    for m in range(1, MMAX + 1):
        x = fw(x)
        if x is None: break
        note(m, s + s2(x), ('F', n))
for w in lowweight(WOUT, EB):
    x = w; s = s2(w); nb += 1
    for m in range(1, MMAX + 1):
        x = bw(x)
        if x is None: break
        note(m, s + s2(x), ('B', w))
print(f'{name}: forward inputs weight <= {WIN} below 2^{EF} ({nf} admissible), backward outputs weight <= {WOUT} below 2^{EB} ({nb})')
print('m: upper bound on Delta_m (F = found from a low-weight input, B = from a low-weight output)')
row = []
for m in range(1, MMAX + 1):
    row.append(f'{m}:{best[m]}{who[m][0] if who[m] else ""}' if best[m] is not None else f'{m}:none')
for i in range(0, len(row), 20): print('  ' + ' '.join(row[i:i + 20]))
