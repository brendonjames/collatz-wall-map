"""Build 371 COLD setup (written from scratch; shares no code with cyclotail341): builds the parameter file for cold371.c.
Classes: n mod g = 2*3^12 such that 2^n mod 3^13 has only 0/1 trits.  Period of 2^n mod (3^72 - 1) for n >= 5: o = ord of 2 mod the odd part,
verified here by pow (2^o = 1, 2^(o/p) != 1 for every prime p | o).  Mirror constants Q_e = 3^13 (3^e - 1)/2 mod M, e = D - 13 mod 144 (period 2L)."""
import sys
L = 72; M = 3**L - 1; Mo = M
while Mo % 2 == 0: Mo //= 2
two = M // Mo
o = 70607251260
def pf(n):
    out = []; p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1
    return out + ([n] if n > 1 else [])
assert pow(2, o, Mo) == 1 and all(pow(2, o // p, Mo) != 1 for p in pf(o))
g = 2 * 3**12; P13 = 3**13; assert o % g == 0
assert pow(2, g, P13) == 1 and all(pow(2, g // p, P13) != 1 for p in pf(g))
def low01(x):
    for _ in range(13):
        x, r = divmod(x, 3)
        if r == 2: return False
    return True
cls = []
x = 1
for c in range(g):
    if low01(x): cls.append((c, x))
    x = 2 * x % P13
# Q_e: (3^(e) - 1)/2 is periodic mod M in e with period 2L since 2M | 3^(2L) - 1
assert (3**(2 * L) - 1) % (2 * M) == 0
Q = [(P13 * ((3**e - 1) // 2)) % M for e in range(2 * L)]
st = pow(2, g, M)
with open(sys.argv[1], 'w') as f:
    f.write(f'{L} {M} {st} {o // g} {len(cls)}\n')
    for c, K in cls:
        wk = 0; y = K
        while y: y, r = divmod(y, 3); wk += r
        f.write(f'{c} {K} {wk} {pow(2, c + o, M)}\n')     # n = c + o >= 9: the 2-part of 2^n mod M is 0
    f.write(' '.join(map(str, Q)) + '\n')
print('classes', len(cls), 'C', o // g, 'two-part', two)
