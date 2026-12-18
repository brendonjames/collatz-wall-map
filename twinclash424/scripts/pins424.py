"""Build 424 P0: 3-adic pins on (i, m) from frozen low slots (Build 389 weld #2).
65 family (a1 = 0): 2^i (1 + 2^m) = 1 + 3^4 + 3^5 + 3^6 + (slots >= s0).  With 4, 5, 6 exact and every other slot >= s0,
2^i (1 + 2^m) = 1054 (mod 3^s0).  2 is a primitive root mod 3^k, so for each m the class of i mod 2 3^(s0-1) is unique.
683 family (a1 = 1): 2^i (1 + 2^m) = 3 (1 + 3^5 + 3^6 + 3^10 + slots >= 13), so mod 3^(s0+1) with s0 = 13."""
import sys, json
sys.dont_write_bytecode = True
def dlog2(x, k):
    """discrete log of x base 2 mod 3^k (2 is a primitive root), by digit lifting"""
    M = 3 ** k; o = 2 * 3 ** (k - 1); t = {}
    # baby-step giant-step
    import math
    n = int(math.isqrt(o)) + 1; e = 1
    for j in range(n): t.setdefault(e, j); e = e * 2 % M
    g = pow(pow(2, n, M), -1, M); y = x % M
    for i in range(n + 1):
        if y in t: return (i * n + t[y]) % o
        y = y * g % M
    raise ValueError
out = {}
for name, C, k, ipin, mpin, ghost in [('65 (4,5,6 exact, rest >= 15)', 1 + 81 + 243 + 729, 15, (23, 1458), (6, 31104), (23, 6)),
                                      ('65 (4,5,6 exact, both 15s lifted: rest >= 17)', 1 + 81 + 243 + 729, 17, (23, 1458), (6, 31104), None),
                                      ('683 (5,6,10 exact, rest >= 13), a1 = 1', 3 * (1 + 243 + 729 + 3 ** 10), 14, (15, 1458), (11, 31104), (15, 11))]:
    M = 3 ** k; o = 2 * 3 ** (k - 1); from math import gcd
    g = gcd(mpin[1], o); ms = [m for m in range(o) if m % g == mpin[0] % g]
    pairs = []
    for m in ms:
        a1 = 0; u = 1 + pow(2, m, 3 ** (k + 2))
        while u % 3 == 0: u //= 3; a1 += 1
        if C % 3 ** a1 or (C // 3 ** a1) % 3 == 0: continue
        kk = k - a1; Mk = 3 ** kk
        i = dlog2((C // 3 ** a1) * pow(u % Mk, -1, Mk) % Mk, kk) % (2 * 3 ** (kk - 1))
        if i % gcd(ipin[1], o) == ipin[0] % gcd(ipin[1], o): pairs.append((i, m))
    gh = None if ghost is None else any((i - ghost[0]) % (2 * 3 ** 5) == 0 and m == ghost[1] % o for i, m in pairs)
    print(f'{name}: mod 3^{k}: m-classes compatible with the engine pin: {len(ms)}; (i, m) pairs mod 2*3^{k-1} after the i pin: {len(pairs)}; ghost among them: {gh}; sample {pairs[:4]}')
    out[name] = {'k': k, 'mclasses': len(ms), 'pairs': len(pairs), 'ghost_in': gh, 'sample': pairs[:10]}
json.dump(out, open('/mnt/project-files/twinclash424/raw/P0_pins.json', 'w'), indent=1)
