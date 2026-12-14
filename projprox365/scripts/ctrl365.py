# Build 365 controls.
#  fixed w: all positive {2,3}-unit solutions of 1 + u = 2^n (w = 2) and 1 + u + v = 2^n (w = 3), u, v = 2^a 3^b, n <= NMAX.
#  At fixed w the heights stop early (finite, as the proximity inequality predicts): the max n found does not grow with NMAX.
#  degenerate control: 2^n + 3^e - 3^e = 2^n has a vanishing subsum and unbounded height.
#  base-4 control: 4^m = 3*4^(m-1) + 4^(m-1): infinitely many, but every one is the same projective point [3 : 1].
import math
out = []
def say(s): out.append(s); print(s, flush=True)
NMAX = 200
units = sorted(2 ** a * 3 ** b for a in range(NMAX + 1) for b in range(int(NMAX / math.log2(3)) + 1) if 2 ** a * 3 ** b < 2 ** NMAX)
U = set(units)
w2 = [(n, 2 ** n - 1) for n in range(1, NMAX + 1) if 2 ** n - 1 in U]
say(f'w = 2: 1 + u = 2^n with u a {{2,3}}-unit, n <= {NMAX}: {w2}')
w3 = []
for n in range(2, NMAX + 1):
    T = 2 ** n - 1
    for u in units:
        if u >= T: break
        v = T - u
        if v >= u and v in U: w3.append((n, u, v))
say(f'w = 3: 1 + u + v = 2^n (u <= v), n <= {NMAX}: {len(w3)} solutions, largest n = {max(s[0] for s in w3)}')
say(f'   all with n >= 8: {[s for s in w3 if s[0] >= 8]}')
say('degenerate control: 2^n + 3^e - 3^e = 2^n holds for every n, e (vanishing subsum 3^e - 3^e): height unbounded at fixed w = 3; the non-degeneracy hypothesis is what bounds heights.')
say('base-4 control C1: 4^m = 3*4^(m-1) + 4^(m-1) for every m, but dividing by the common 4^(m-1) every one is the point [3 : 1 : 4]: projective height log 4, bounded.')
open('/mnt/project-files/projprox365/raw/CTRL.txt', 'w').write('\n'.join(out) + '\n')
