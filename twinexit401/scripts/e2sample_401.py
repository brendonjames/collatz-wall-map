"""Build 401 E2b: on 2000 random pinned seeds z0 < 2^30 (and their exits): is Delta_(T_exit) in [-2, 2] (the integer prefix continues as a
real +-2 fibre), and when does the twin's real point Xi (9/8)^t / 8 first fall into the (4/9, 5/9) gap, relative to T_exit?
Xi enclosed from T = 260 twin steps (width 7 (8/9)^260 < 3e-13); undecidable cases are counted separately."""
import sys, random
from fractions import Fraction as F
sys.dont_write_bytecode = True
RAW = '/mnt/project-files/twinexit401/raw'
def twin_d(z):
    d = (-9 * z) % 8
    return d - 8 if d > 4 else d
rng = random.Random(4011); T = 260
inb = outb = undec = 0; before = same = after = amb = 0; lag = {}
for _ in range(2000):
    z0 = rng.randrange(1, 2 ** 27) * 8 + rng.choice((2, 6)); zs = [z0]
    for t in range(T): zs.append((9 * zs[-1] + twin_d(zs[-1])) // 8)
    Te = next(t for t in range(T) if zs[t] % 8 not in (2, 6))
    w = F(8, 9) ** T; lo, hi = w * (zs[T] - 3), w * (zs[T] + 4)
    a, b = lo * F(9, 8) ** Te - zs[Te], hi * F(9, 8) ** Te - zs[Te]
    if a >= -2 and b <= 2: inb += 1
    elif b < -2 or a > 2: outb += 1
    else: undec += 1
    g = None
    for t in range(0, 120):
        xa, xb = lo * F(9, 8) ** t / 8, hi * F(9, 8) ** t / 8; n = xa.numerator // xa.denominator
        if xb.numerator // xb.denominator != n: g = 'amb'; break
        fa, fb = xa - n, xb - n
        if fa > F(4, 9) and fb < F(5, 9): g = t; break
        if not (fb <= F(4, 9) or fa >= F(5, 9)): g = 'amb'; break
    if g == 'amb' or g is None: amb += 1; continue
    if g < Te: before += 1
    elif g == Te: same += 1
    else: after += 1; lag[g - Te] = lag.get(g - Te, 0) + 1
s = (f'2000 random pinned seeds: Delta_exit in [-2,2] (prefix continues as a real +-2 fibre): {inb}; outside: {outb}; undecided: {undec}\n'
     f'twin real point falls in the (4/9,5/9) gap: before T_exit {before}, at T_exit {same}, after {after}, undecided/none {amb}\n'
     f'lag (gap step - T_exit) histogram, first 12: {dict(sorted(lag.items())[:12])}; mean lag {sum(k*v for k,v in lag.items())/max(1,sum(lag.values())):.2f}\n')
print(s); open(f'{RAW}/E2_sample.txt', 'w').write(s)
