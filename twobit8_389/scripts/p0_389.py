#!/usr/bin/env python3
"""Build 389 P0: shadow census, weight-8 parity pins, ghost identities.  usage: p0_389.py OUT"""
import sys, itertools
o = open(sys.argv[1], 'w'); w = o.write
def tern(n):
    d = []
    while n: d.append(n % 3); n //= 3
    return d
# P0.1 census
w("== P0.1 census: every 0 <= i < j <= 600 with S3(2^i + 2^j) <= 11\n")
rows = []
for j in range(1, 601):
    for i in range(j):
        d = tern(2 ** i + 2 ** j); s = sum(d)
        if s <= 11: rows.append((s, i, j, max(d), d))
for s in range(1, 12):
    R = [r for r in rows if r[0] == s]
    sol = [(i, j) for _, i, j, mx, _ in R if mx <= 1]
    gh = [(i, j) for _, i, j, mx, _ in R if mx == 2]
    w(f"S3 = {s:>2}: {len(R):>3} pairs; digits all 0/1 (true weight-{s} values): {[(i, j, 2**i + 2**j) for i, j in sol]}; with a digit 2: {gh}\n")
w("weight 8 and weight 11 have NO true value with j <= 600.  The S3 = 8 digit-2 pairs are the ghost list.\n")
w("odd S3 <= 11 with i = 0 (1 + 2^j): " + ", ".join(f"j={j}:S3={s}" for s, i, j, _, _ in rows if i == 0 and s % 2) + "\n")
# ghosts
w("\n== the two ghost identities (exact integers)\n")
g1 = 65 * 2 ** 23 == 1 + 3**4 + 3**5 + 3**6 + 2 * 3**15 + 3**17 + 3**18 and 2**23 + 2**29 == 65 * 2**23
g2 = 683 * 2 ** 15 == 1 + 3**5 + 3**6 + 3**10 + 2 * 3**13 + 3**14 + 3**15 and 2**15 + 2**26 == 3 * 683 * 2**15
w(f"65*2^23 = 2^23 + 2^29 = 1 + 3^4 + 3^5 + 3^6 + 2*3^15 + 3^17 + 3^18: {g1}\n")
w(f"2^15 + 2^26 = 3*683*2^15, 683*2^15 = 1 + 3^5 + 3^6 + 3^10 + 2*3^13 + 3^14 + 3^15: {g2}\n")
w(f"v2 of the ghost right sides: 65*2^23 -> 23, 683*2^15 -> 15; ternary of 2^23+2^29: {tern(2**23 + 2**29)[::-1]}, of 2^15+2^26: {tern(2**15 + 2**26)[::-1]}\n")
# parity pins
w("\n== P0.2 weight-8 pins mod 8: 3^a = 1 (a even) or 3 (a odd) mod 8, so 8 powers with o odd exponents sum to 8 + 2o = 2o mod 8\n")
for o_ in range(9):
    s = (2 * o_) % 8
    forced = {2: 'i = 1 (2^i + 2^j = 2 mod 8 needs i = 1, j >= 3)', 4: 'i = 2 (needs i = 2, j >= 3)', 0: 'i >= 3',
              6: 'only 2^1 + 2^2 = 6 is 6 mod 8 -> impossible (8 distinct powers sum to >= 3280)'}[s]
    w(f"o = {o_}: sum = {s} mod 8 -> {forced}\n")
# brute-force check of the pin table on all small two-bit values
bad = 0
for j in range(1, 40):
    for i in range(j):
        n = 2 ** i + 2 ** j
        if n % 8 == 6 and (i, j) != (1, 2): bad += 1
w(f"check: 2^i + 2^j = 6 mod 8 only at (1, 2) for j < 40: {bad == 0}; i = 0 gives an odd value, impossible for 8 (even count) powers of 3\n")
o.close(); print(open(sys.argv[1]).read())
