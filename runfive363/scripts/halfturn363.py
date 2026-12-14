# Build 363 E2: the "triple half-turn" shadow of the three-pair ghost, checked exactly against every lens at E = 3840.
# Pair (x, E/2): 3^(E/2) = 1 mod every lens prime whose 3-order has 2-part < 2^8, = -1 mod the ones whose 3-order has
# 2-part exactly 2^8 (here only 257), and 3^(E/2) = 513 mod 1024 (since 2-part of E/2 is 2^7).
import sys
from sympy import n_order
P = [5, 7, 11, 13, 17, 31, 41, 61, 97, 193, 241, 257, 641, 769, 7681, 15361]
E = 3840
sol = [(u, v) for u in range(256) for v in range(256) if (1 + pow(3, u, 257) + pow(3, v, 257)) % 257 == 0]
print('solutions (u, v) mod 256 of 1 + 3^u + 3^v = 0 mod 257:', len(sol), 'first', sol[:4])
def check(a, xs, cs):
    bad = []
    for m in P + [1024]:
        lhs = (-512) % m if m == 1024 else (pow(2, a + 9, m) - 512) % m
        rhs = sum(pow(3, x, m) * (pow(3, c, m) - 1) for x, c in zip(xs, cs)) % m
        if lhs != rhs: bad.append(m)
    return bad
u, v = sol[0]
for a in (0, 1920):
    print(f'a = {a}: tuple x = (0, {u}, {v}), c = (1920, 1920, 1920): failing lenses {check(a, (0, u, v), (1920,) * 3)}')
print('2-parts of 3-orders:', {p: n_order(3, p) & -n_order(3, p) for p in P})
print('3^1920 mod 1024 =', pow(3, 1920, 1024), '; ord2 of lens primes:', {p: n_order(2, p) for p in P})
cnt = 3840 ** 3 * (256 * len(sol)) // 256 ** 3
print('half-turn family size at a = 0 (all c = 1920):', cnt)
