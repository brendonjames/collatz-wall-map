# Build 396 controls: the eternal (3, 2) relay from u0 = 3 (never cycles, never dies): its prefix triples stay below q = 1,
# heading for the ceiling 1/(2 - log 2/log 3) = 0.7304; compare with the cycle lap triples.
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/radheight364/scripts')
from radlib364 import factor, positive_triple, _lg
import mpmath as mp
out = []
def say(s): out.append(s); print(s, flush=True)
z0 = 3; z, C = z0, 0; worst = 0
say(f'ceiling 1/(2 - log2/log3) = {mp.nstr(1 / (2 - mp.log(2) / mp.log(3)), 8)}')
for t in range(1, 81):
    s = 1 if (3 * z + 1) % 4 == 2 else -1
    C = 3 * C + s * 2 ** (t - 1); z = (3 * z + s) // 2
    assert z % 2 == 1 and 3 ** t * z0 + C == 2 ** t * z
    if t % 10 == 0 or t <= 5:
        A, B, Cc, g = positive_triple(3 ** t * z0, C, 2 ** t * z)
        r = 1; ok = True
        for n in (A, B, Cc):
            f = factor(n, 20)
            if f is None: ok = False; break
            for p in f: r *= p
        if ok:
            q = _lg(Cc) / _lg(r); worst = max(worst, q)
            say(f't = {t}: q = {q:.6f}')
        else: say(f't = {t}: unfactored within 20 s')
say(f'max q over the printed prefixes: {worst:.6f} (< 1: the orbit never needs a high-quality triple)')
open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
