# Build 364 P0: where the radical-height oracle wins, and where it already goes blind on 4-term {2,3} equations.
import math, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from radlib364 import factor, rad_of, quality, _lg
out = []
def say(s): out.append(s); print(s, flush=True)
# P0.1a  R = 1: 2^(n+1) + 1 = 3^D. rad(1 * 2^(n+1) * 3^D) = 6 for every n.
say('P0.1a  2^(n+1) + 1 = 3^D (R = 1 / co-weight 0): solutions with 3^D < 2^4000:')
sols = [(m, D) for m in range(1, 4000) for D in [round(m * math.log(2) / math.log(3))] if 2 ** m + 1 == 3 ** D]
say(f'  {sols}  (2 + 1 = 3, 8 + 1 = 9)')
say('  rad(A B C) = 6 for every candidate, so the quality of a fake solution would be q = D log 3 / log 6 -> infinity.')
for D in (2, 10, 100, 1000):
    say(f'  D = {D}: q would be {D * math.log(3) / math.log(6):.3f}')
# P0.1b  fixed gap 2^j - 3^b = 5:  5 + 3^b = 2^j, rad = 30
say('P0.1b  fixed gap 2^j - 3^b = 5: rad(5 * 3^b * 2^j) = 30; solutions with j < 3000:')
s = [(j, b) for j in range(1, 3000) for b in [int(j * math.log(2) / math.log(3))] for bb in (b - 1, b, b + 1) if bb >= 0 and 2 ** j - 3 ** bb == 5 for b in [bb]]
say(f'  {sorted(set(s))}   (8 - 3, 32 - 27)')
say('  any gap d: rad <= 6 rad(d), so the oracle bounds j by a constant depending on d (CONDITIONAL).')
# P0.1c  weight 2: 2^i + 2^j = 3^a + 3^b with both gaps growing.
say('P0.1c  2^i + 2^j = 3^a + 3^b, i < j, a < b: 2^i(1 + 2^m) = 3^a(1 + 3^c). Coprime parts give 2^i = 2-part of 1 + 3^c (so i <= 2)')
say('       and 3^a = 3-part of 1 + 2^m (so a = 1 + v3(m) for odd m, else 0). The natural triple is 1 + 2^m = 3^a (1 + 3^c) / 2^i.')
say('  quality of 1 + 2^m = C on m = 1..120 (C = 1 + 2^m, rad = 2 rad(1 + 2^m)):')
mx = (0, None); unf = []
for m in range(1, 121):
    q, r = quality(1, 2 ** m, 2 ** m + 1, secs=10)
    if q is None: unf.append(m); continue
    if q > mx[0]: mx = (q, m)
    if m in (3, 9, 27, 81) or q > 1: say(f'    m = {m}: q = {q:.4f}')
say(f'  max q = {mx[0]:.4f} at m = {mx[1]}; unfactored within 10 s: {unf}')
# P0.1d  four terms, two growing gaps: 2^i + 2^j = 3^a1 + 3^a2 + 3^a3 + 3^a4. Any 3-term grouping A + B = C
say('P0.1d  four-term {2,3} sums with two growing gaps: grouping A = 2^i + 2^j, B = 3^a1, C = 3^a2 + 3^a3 + 3^a4 (rearranged positive).')
say('  The point: rad(A) ~ 2^i rad(1 + 2^m) and rad(C) ~ rad(1 + 3^x + 3^y) are both of full size, so rad(ABC) >= C^(~2) and q ~ 1/2.')
say('  measured on synthetic identities X = 3^a1 (1 + 3^x + 3^y) + 2^i (1 + 2^m) (a genuine 5-term {2,3} sum, any sizes):')
import random
rng = random.Random(364)
qs = []
for k in range(40):
    i = rng.randrange(0, 6); m = rng.randrange(20, 80); x = rng.randrange(5, 40); y = x + rng.randrange(5, 40); a1 = rng.randrange(0, 6)
    A = 2 ** i * (1 + 2 ** m); B = 3 ** a1 * (1 + 3 ** x + 3 ** y)
    from math import gcd
    g = gcd(A, B); A //= g; B //= g; C = A + B
    q, r = quality(A, B, C, secs=10)
    if q is not None: qs.append(q)
say(f'  {len(qs)} of 40 factored: q min {min(qs):.3f}, mean {sum(qs) / len(qs):.3f}, max {max(qs):.3f}  -> far below 1 (MEASURED)')
open('/mnt/project-files/radheight364/raw/P0.txt', 'w').write('\n'.join(out) + '\n')
