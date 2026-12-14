#!/usr/bin/env python3
"""P0.1: exact step-by-step anatomy of Build 332's two-binge witnesses on B_{3,2}.
Letters: H y/2 (1 bit) | S (3y+1)/4 on 1 mod 4 (2 bits) | L (9y+5)/8 on 3 mod 8 | L' (9y+9)/8 on 7 mod 8 (3 bits).
For the word read by X, at each step t: r_t = X mod 2^k_t (least residue), Y_t = f_{w_t}(r_t) (its image), A_t = 3^#S * 9^#L,
so the true value is y_t = Y_t + A_t * (X >> k_t) exactly.  b_t = the block of X read by letter t, dw_t = S2(b_t).
Cone slack (pure cone, = 2^32 cone up to 75,234 bits): U log2 3 - k_t, exact sign by 3^U vs 2^k."""
import math
WIT = {14: 944510190422724941186563, 16: 37931118641346507186395, 18: 40248276223209479466288940547,
       20: 5704739972269972393690463733251}
LET = {'H': (1, 1, 0, 0), 'S': (2, 3, 1, 1), 'L': (3, 9, 5, 2), "L'": (3, 9, 9, 2)}
def letter(y):
    if y % 2 == 0: return 'H'
    if y % 4 == 1: return 'S'
    return 'L' if y % 8 == 3 else "L'"
def S2(n): return bin(n).count('1')
def image(r, word):
    y = r
    for c in word:
        k, p, cst, _ = LET[c]; assert (p * y + cst) % (1 << k) == 0 or c == 'H'
        y = y // 2 if c == 'H' else (p * y + cst) >> k
    return y
def trace(K, X, nmax=60, out=print):
    out(f"== K = {K} witness X = {X}  (bits {X.bit_length()}, weight {S2(X)})")
    out(f"{'t':>3} {'let':>3} {'b_t':>4} {'dw':>3} {'w_t':>4} {'k_t':>4} {'U':>3} {'slack':>8} {'cone':>5} {'Y_t (image of least residue)':>34} {'A_t':>12} {'y_t/X':>12} {'y_t<X':>6}")
    y = X; k = 0; U = 0; A = 1; word = []; w = 0; runs = []; cur = 0; first_drop = None; t = 0
    while t < nmax:
        c = letter(y); kk, p, cst, dU = LET[c]
        b = (X >> k) & ((1 << kk) - 1); dw = S2(b)
        y = y // 2 if c == 'H' else (p * y + cst) >> kk
        word.append(c); k += kk; U += dU; A *= (1 if c == 'H' else (3 if c == 'S' else 9)); w += dw; t += 1
        r = X & ((1 << k) - 1); Y = image(r, word)
        assert y == Y + A * (X >> k), "decomposition"
        slack = U * math.log2(3) - k; incone = 3 ** U >= 2 ** k
        if y < X and first_drop is None: first_drop = t
        if c in ('L', "L'"): cur += 1
        elif cur: runs.append(cur); cur = 0
        Ys = str(Y) if len(str(Y)) <= 34 else str(Y)[:15] + '..' + f'({len(str(Y))}d)'
        As = str(A) if len(str(A)) <= 12 else f'3^{U}'
        out(f"{t:>3} {c:>3} {b:>4} {dw:>3} {w:>4} {k:>4} {U:>3} {slack:>8.3f} {str(incone):>5} {Ys:>34} {As:>12} {y / X:>12.4e} {str(y < X):>6}")
        if len(runs) >= 2: break
    if cur: runs.append(cur)
    out(f"   word {' '.join(word)}")
    out(f"   binge runs {runs}; first step with y_t < X: {first_drop}; X fully consumed at k = {k} (X bits {X.bit_length()})")
    return first_drop
if __name__ == '__main__':
    import sys
    lines = []
    def out(s): print(s); lines.append(s)
    for K, X in WIT.items():
        trace(K, X, nmax=200, out=out); out('')
    open(sys.argv[1], 'w').write('\n'.join(lines) + '\n') if len(sys.argv) > 1 else None
