#!/usr/bin/env python3
"""Control for joint335 (c): after its 78 guaranteed relay steps, the 319 champion's shadow interval has width w78 (in x_78).
Compare its further real lifetime with random intervals of the same width w78 placed at the same magnitude."""
import sys, random
from fractions import Fraction as F
sys.path.insert(0, '/mnt/project-files/threeswitch335/scripts')
from bridge335 import relay_z, shadow_interval
from joint335 import tube_steps
X = 111209884854704220039493423012636946298849383006247334200693383927547
sig, _ = relay_z('B32', X + 7, 200); lo, hi = shadow_interval('B32', X + 7, sig)
r = F(9, 8) ** 78; a78, b78 = lo / 8 * r, hi / 8 * r; w = b78 - a78
CAP = int(sys.argv[1])
_, T = tube_steps([(a78, b78)], CAP)
print(f"champion shadow at t = 78: x-interval width {float(w):.4f}; further real lifetime: {T if T is not None else 'ALIVE at +' + str(CAP)}")
rnd = random.Random(78); lives = []
for i in range(int(sys.argv[2])):
    c = F(rnd.getrandbits(240)) + F(rnd.getrandbits(64), 1 << 64)
    _, Tr = tube_steps([(c, c + w)], CAP); lives.append(Tr)
al = sum(1 for x in lives if x is None)
print(f"control: {len(lives)} random x-intervals of width {float(w):.4f} at 240-bit size: lifetimes {lives} (None = alive at {CAP}); alive {al}/{len(lives)}")
