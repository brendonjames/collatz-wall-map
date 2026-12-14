"""Build 302: the one-pair n = 8 ghost.  2^(n+1) + 1 = 513 + 3^x - 3^y  (x > y > 16, n > 8)
   <=> 2^9 (2^a - 1) = 3^y (3^c - 1),  a = n - 8 >= 1, c = x - y >= 1.  Exact order chase, every step asserted."""
def order(g, p):
    o, x = 1, g % p
    while x != 1: x = x * g % p; o += 1
    return o
def v2(m):
    v = 0
    while m % 2 == 0: m //= 2; v += 1
    return v
print('# one-pair n = 8 ghost chase')
# step 1: v2(3^c - 1) = 1 (c odd) or v2(c) + 2 (c even); must equal 9
for c in range(1, 2000):
    assert v2(3 ** c - 1) == (1 if c % 2 else v2(c) + 2)
print('  v2(3^c - 1) = 1 (c odd), v2(c) + 2 (c even): asserted c < 2000.  So v2(c) = 7: 128 | c, 256 does not divide c.')
assert order(3, 193) == 16 and 16 % 16 == 0
print('  ord_193(3) =', order(3, 193), 'divides 128 | c  =>  193 | 3^c - 1  =>  193 | 2^a - 1')
print('  ord_193(2) =', order(2, 193), '=> 96 | a => 16 | a')
assert order(2, 193) == 96 and order(2, 257) == 16 and order(3, 257) == 256
print('  ord_257(2) =', order(2, 257), 'divides a  =>  257 | 2^a - 1  =>  257 | 3^c - 1 (257 is prime to 3^y)')
print('  ord_257(3) =', order(3, 257), '=> 256 | c, contradicting v2(c) = 7.  No solution with a >= 1.  PROVED.')
# brute sanity: 2^9 (2^a - 1) = 3^y (3^c - 1) with a, c <= 400
def is_pow3(q):
    while q % 3 == 0: q //= 3
    return q == 1
sols = []
for a in range(1, 401):
    L = 2 ** 9 * (2 ** a - 1)
    for c in range(1, 401):
        Rr = 3 ** c - 1
        if Rr > L: break
        if L % Rr == 0 and is_pow3(L // Rr): sols.append((a, c))
print('  brute force a, c <= 400: solutions', sols)
