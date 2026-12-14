# Build 397 E1 side census: B3,2 (H y/2; S (3y+1)/4 on y = 1 mod 4; L (9y+5)/8 on 3 mod 8; L' (9y+9)/8 on 7 mod 8) from y0 = 3^m,
# run to the first hit of {1, 7, 9}; landing identity 3^a y0 + C = 2^K v, reduced to a coprime triple; quality where it factors,
# and the free test 2^K-side > 6 * (product of the other radicals) using rad(B) <= B.
import sys, math
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/radheight364/scripts')
from radlib364 import factor, rad_of, positive_triple
import mpmath as mp
out = []
def say(s): out.append(s); print(s, flush=True)
def step(y):
    if y % 2 == 0: return y // 2, 0, 1, 0
    if y % 4 == 1: return (3 * y + 1) // 4, 1, 2, 1
    if y % 8 == 3: return (9 * y + 5) // 8, 2, 3, 5
    return (9 * y + 9) // 8, 2, 3, 9
tally = {}
for m in range(1, int(sys.argv[1]) + 1):
    y0 = 3 ** m; y = y0; a = K = 0; C = 0; t = 0
    while True:
        y2, da, dk, h = step(y)
        C = 3 ** da * C + h * 2 ** K; a += da; K += dk; y = y2; t += 1
        assert 3 ** a * y0 + C == 2 ** K * y
        if y in (1, 7, 9) or t > 100000: break
    A_, B_, C_, g = positive_triple(3 ** a * y0, C, 2 ** K * y)
    fs = [factor(v, 5) for v in (A_, B_, C_)]
    if all(f is not None for f in fs):
        r = 1
        for f in fs:
            for p in f: r *= p
        q = mp.log(C_) / mp.log(r); v = 'q>1' if q > 1 else 'q<1'
        say(f'm = {m}: lands on {y} after {t} steps; {A_.bit_length()}-bit + {B_.bit_length()}-bit = {C_.bit_length()}-bit, gcd {g}; q = {mp.nstr(q, 8)}')
    else:
        rb = 1
        for f, val in zip(fs, (A_, B_, C_)): rb *= rad_of(f) if f is not None else val
        lb = mp.log(C_) / mp.log(rb)
        v = 'q>1 (free bound)' if lb > 1 else 'unresolved'
        say(f'm = {m}: lands on {y} after {t} steps; B unfactored; free lower bound q >= {mp.nstr(lb, 8) if lb else "-"} -> {v}')
    tally[(y, v)] = tally.get((y, v), 0) + 1
say(f'tally (landing value, verdict): {tally}')
open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
