#!/usr/bin/env python3
"""p0_425.py -- P0 for Build 425: five-bit weight 3, 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c.
  P0.1 exact check of the C census candidates (census5bit425.c, KMAX = 260, every g).
  P0.2 pins: g = 0; the a = 0 branch; mod 3 parity pattern; mod 8 split; all by exhaustive residue checks.
  usage: p0_425.py CENSUS_FILE OUT"""
import sys
from collections import Counter
sys.dont_write_bytecode = True
def tern(n):
    d = []
    while n: d.append(n % 3); n //= 3
    return d
cf, outp = sys.argv[1], sys.argv[2]; o = open(outp, 'w')
def w(x=''): o.write(x + '\n'); print(x)
w('== P0.1 five-bit census, 0 <= g < h < i < j < k <= 260 (C filter on the low 39 ternary digits, exact check here)')
hits = []
for line in open(cf):
    if not line.startswith('C '): continue
    q = tuple(map(int, line.split()[1:])); n = sum(2 ** e for e in q); d = tern(n)
    if all(x < 2 for x in d): hits.append((sum(d), n, q, [e for e, x in enumerate(d) if x]))
hits.sort()
w(f'   candidates from the filter: {sum(1 for l in open(cf) if l.startswith("C "))}; exact five-bit numbers with ternary digits 0/1: {len(hits)}')
w(f'   by ternary weight: {dict(sorted(Counter(h[0] for h in hits).items()))}')
w(f'   largest top exponent among exact hits: {max(h[2][4] for h in hits)}')
w3 = [h for h in hits if h[0] == 3]
w(f'   WEIGHT 3 values: {[h[1] for h in w3]}')
for wt, n, q, ex in w3:
    a = ex[0]; oo = sum(e % 2 for e in ex)
    w(f'     {n} = ' + ' + '.join(f'2^{e}' for e in q) + ' = ' + ' + '.join(f'3^{e}' for e in ex) +
      f'   g = {q[0]}, a = {a}, odd among (h,i,j,k) = {sum(e % 2 for e in q[1:])}, o = {oo}')
w(f'   weight 2 values (the a = 0 branch feeds on these after adding 1): {[h[1] for h in hits if h[0] == 2]}')
w()
w('== P0.2 pins')
w('   g = 0: the right side (three odd numbers) is odd, so the left side must be odd.  PROVED.  '
  f'Census check: every weight-3 hit has g = 0: {all(h[2][0] == 0 for h in w3)}')
w('   a = 0: cancel the 1 to get 2^h + 2^i + 2^j + 2^k = 3^b + 3^c with 1 <= b < c (four-bit weight 2, b >= 1).')
w('     This is NOT a 391 or 359 instance: it is a new two-power-of-3 problem.  Its own pins:')
w('     3^b + 3^c = 3^b (1 + 3^m), m = c - b; 1 + 3^m is 2 mod 8 (m even) or 4 mod 8 (m odd), so h = v2 = 1 or 2.  PROVED.')
w('     mod 3 (b >= 1): (-1)^h + (-1)^i + (-1)^j + (-1)^k = 0 mod 3  <=>  sum of signs in {0}  <=>  two odd, two even.')
ok = all((((-1) ** h + (-1) ** i + (-1) ** j + (-1) ** k) % 3 == 0) == ((h % 2 + i % 2 + j % 2 + k % 2) == 2)
         for h in range(2) for i in range(2) for j in range(2) for k in range(2))
w(f'       checked on all 16 parity patterns: {ok}')
a0 = [h for h in w3 if h[3][0] == 0]
w(f'     census a = 0 hits (k <= 260): {[h[1] for h in a0]}')
w()
w('   a >= 1, mod 3: 1 + (-1)^h + (-1)^i + (-1)^j + (-1)^k = 0 mod 3  <=>  exactly one of h, i, j, k odd, or all four odd.')
ok3 = all(((1 + sum((-1) ** x for x in p)) % 3 == 0) == (sum(p) in (1, 4))
          for p in [(a, b, c, d) for a in range(2) for b in range(2) for c in range(2) for d in range(2)])
w(f'       checked on all 16 parity patterns: {ok3}')
w('   a >= 1, mod 8: the right side is 3 + 2o (mod 8), o = number of odd exponents among a, b, c.')
cls = {}
for h in range(1, 7):
    for i in range(h + 1, 8):
        for j in range(i + 1, 9):
            for k in range(j + 1, 10):
                if (h % 2 + i % 2 + j % 2 + k % 2) not in (1, 4): continue
                L = (1 + 2 ** h + 2 ** i + 2 ** j + 2 ** k) % 8
                os_ = [x for x in range(4) if (3 + 2 * x) % 8 == L]
                key = 'h = 1, i = 2' if (h, i) == (1, 2) else ('h = 1, i >= 3' if h == 1 else ('h = 2, i >= 3' if h == 2 else 'h >= 3'))
                cls.setdefault(key, set()).update(os_)
for k_, v in cls.items(): w(f'     {k_}: forced o = {sorted(v)}')
w('     table: h >= 3 -> o = 3 (a, b, c all odd); h = 1, i >= 3 -> o = 0; h = 2 -> o = 1; (h, i) = (1, 2) -> o = 2.')
for wt, n, q, ex in w3:
    if ex[0] == 0: continue
    g, h, i, j, k = q; oo = sum(e % 2 for e in ex)
    pred = 3 if h >= 3 else (0 if h == 1 and i >= 3 else (1 if h == 2 else 2))
    w(f'     check {n}: predicted o = {pred}, actual o = {oo}: {pred == oo}; odd count among (h,i,j,k) = {sum(e % 2 for e in q[1:])} in {{1, 4}}: {sum(e % 2 for e in q[1:]) in (1, 4)}')
w()
w('   Ghost pin, h >= 3 branch: a, b, c odd, R = 1 - 3^a - 3^b = 3 mod 8, so R = 3^gamma in the 2-adics (gamma odd) and')
w('     3^c - R = 2^h (1 + 2^(i-h) + 2^(j-h) + 2^(k-h)) with an odd bracket, so h = 2 + v2(c - gamma).  h >= 18 forces c = gamma mod 2^16.')
w('     This is 391 stage 1 with FOUR free powers of 2 instead of three.')
o.close()
