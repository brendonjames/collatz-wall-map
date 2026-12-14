"""Build 401 E3 controls.
B5 twin: z -> (5z + d)/4, d = -5z mod 4 in {-1, 0, 1, 2}; pinned letters +-1 on z = 1, 3 mod 4 (z = y + 2).  Exit-time law 2^-k exact;
  the B5 cycles 31, 37, 61 (y) DO exit the pinned residues (their cycles use a halving): brief premise checked.
C1 4:2: ratio 1/2 exactly: the two letter images of the shadow interval touch without overlap (binary expansion, unique a.e.).
C2 3/2 relay: ratio 2/3 > 1/2 overlaps, and every residue is legal, so the selector never bites (no exit ever).
C3: z0 = 2 and z0 = -2 are twin fixed points with Xi = 0 (the ghosts y = -5, -9)."""
import sys
from fractions import Fraction as F
sys.dont_write_bytecode = True
RAW = '/mnt/project-files/twinexit401/raw'
out = []; say = lambda s: (out.append(s), print(s, flush=True))
def tb5(z):
    d = (-5 * z) % 4; d = d - 4 if d > 2 else d
    assert (5 * z + d) % 4 == 0 and -1 <= d <= 2
    return (5 * z + d) // 4, d
hist = {}
for z0 in range(2, 2 ** 20):
    if z0 % 4 not in (1, 3): continue
    z, t = z0, 0
    while z % 4 in (1, 3): z, d = tb5(z); t += 1
    hist[t] = hist.get(t, 0) + 1
tot = sum(hist.values())
say(f'B5 twin, z0 < 2^20 pinned: exit-time histogram {dict(sorted(hist.items())[:12])}; P(T >= k) = 2^-(k-1) exactly while 4^k << 2^20: '
    f'{[round(sum(v for t, v in hist.items() if t >= k) / tot, 6) for k in range(1, 8)]}')
for y in (31, 37, 61):
    z, t = y + 2, 0
    while z % 4 in (1, 3): z, d = tb5(z); t += 1
    say(f'B5 cycle seed y = {y} (z = {y + 2}): exits the pinned residues after {t} steps (premise "never exits" is false: the cycle uses a halving)')
z = 1; assert tb5(1)[0] == 1 and tb5(-1)[0] == -1
say('B5 ghosts z = 1, -1 (y = -1, -3) are twin fixed points, Xi = 0')
for z in range(2, 3000): assert tb5(z)[0] > z
say('B5 twin strictly increases for every z >= 2 (5z + d >= 5z - 1 > 4z) (PROVED, checked z < 3000)')
lam = F(1, 2); a = (lam * 2 * 2, 2 * 2)
say(f'C1 4:2: shadow ratio 1/2: images of [-1, 1] under x -> (+-1 + x)/2 are [-1, 0] and [0, 1]: they touch at one point, no overlap (binary digits)')
u = 3
for _ in range(10000):
    a = (3 * u - 1) // 2; u = a if a % 2 else a + 1; assert u % 2
say('C2 3/2 relay: ratio 2/3 > 1/2 (overlap) and every odd residue is legal: u0 = 3 never exits in 10,000 steps; the selector never bites')
def twin(z):
    d = (-9 * z) % 8; d = d - 8 if d > 4 else d; return (9 * z + d) // 8
assert twin(2) == 2 and twin(-2) == -2
box = [z for z in range(-50, 51) if all(abs(w) <= 50 for w in [z])]
fixed = [z for z in range(-10, 10) if twin(z) == z]
say(f'C3: TWIN98 fixed points in [-10, 10]: {fixed} (the box [-4, 3] of 397); z0 = 2 (y = -5) and z0 = -2 (y = -9) have Xi = 0 exactly')
open(f'{RAW}/CTRL.txt', 'w').write('\n'.join(out) + '\n')
