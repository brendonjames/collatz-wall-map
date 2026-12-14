"""Build 371 E2: the one degenerate co-weight cell (class c = 8, n = 8 mod o72, D = 13 mod 144) is the cell where the zero set above trit 13 may be
empty, i.e. 2^n = 256 + (3^D - 3^13)/2, i.e. 2^9 (2^k - 1) = 3^13 (3^m - 1) with k = n - 8 >= 1, m = D - 13 >= 1.
PROVED here to have no solution, by an order-closure: v3(2^k - 1) = 13 forces v3(k) = 12; v2(3^m - 1) = 9 forces v2(m) = 7.  Then every odd prime q != 3 with
ord_q(2) | k divides u = (2^k - 1)/3^13 = (3^m - 1)/2^9, so ord_q(3) | m; every prime p != 2 with ord_p(3) | m divides u, so ord_p(2) | k.
Starting from the forced divisors, iterate over primes < PMAX until v2 of the forced m-divisor exceeds 7 or v3 of the forced k-divisor exceeds 12."""
from math import lcm
from sympy import primerange, n_order
def v(p, x):
    e = 0
    while x % p == 0: x //= p; e += 1
    return e
o72 = 70607251260
Kreq = lcm(2 * 3**12, o72)        # n = 8 mod 2*3^12 (class) and n = 8 mod o72 (sub-class): k = n - 8 divisible by both
Mreq = lcm(144, 2**7)             # D - 13 = 0 mod 144 (cell), and v2(m) = 7 exactly
log = [f'start: forced k-divisor {Kreq} (v3 = {v(3, Kreq)}), forced m-divisor {Mreq} (v2 = {v(2, Mreq)})']
PS = list(primerange(5, 200000))
for it in range(6):
    changed = False
    for q in PS:
        if Kreq % n_order(2, q) == 0:
            o3 = n_order(3, q)
            if Mreq % o3:
                Mreq = lcm(Mreq, o3); changed = True
                if v(2, Mreq) > 7: log.append(f'CONTRADICTION: q = {q}, ord_q(2) = {n_order(2, q)} divides k, so q | 3^m - 1, ord_q(3) = {o3} (v2 = {v(2, o3)}) must divide m, but v2(m) = 7'); break
    else:
        pass
    if v(2, Mreq) > 7: break
    for p in PS:
        if Mreq % n_order(3, p) == 0:
            o2 = n_order(2, p)
            if Kreq % o2:
                Kreq = lcm(Kreq, o2); changed = True
                if v(3, Kreq) > 12: log.append(f'CONTRADICTION: p = {p}, ord_p(3) = {n_order(3, p)} divides m, so p | 2^k - 1, ord_p(2) = {o2} (v3 = {v(3, o2)}) must divide k, but v3(k) = 12'); break
    if v(3, Kreq) > 12: break
    log.append(f'round {it}: k-divisor v3 {v(3, Kreq)}, m-divisor v2 {v(2, Mreq)}, m-divisor {Mreq}')
    if not changed: log.append('closure stable without contradiction'); break
open('/mnt/project-files/carryjump371/raw/E2_degenerate.txt', 'w').write('\n'.join(log) + '\n'); print('\n'.join(log))
