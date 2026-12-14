"""Build 311 E1c: the n = 8 disguise left by co-weight s = 7.
The lone survivor is E = {3,4,6,7,8,9,10}, no free zeros, D = 11 (mod 144), n = 8 (mod 2^7 and mod 2*3^10): it is 2^8 = 100111_3
padded with five leading zeros up to D = 11, a genuine solution of the relaxed equation (the top-trit condition is dropped).
Any other solution with this pattern satisfies 2^(n+1) = 3^D - 1 - 2*sum_E 3^z = 3^D - 3^11 + 2^9, i.e.
      3^11 (3^u - 1) = 2^9 (2^v - 1),   u = D - 11 > 0, v = n - 8 > 0.
Pins: v2(3^u - 1) = 9 forces u even with v2(u) = 7; v3(2^v - 1) = 11 forces v even with v3(v) = 10.
Relay: a prime p (not 2, 3) divides 3^u - 1 iff ord_p(3) | u, and 2^v - 1 iff ord_p(2) | v; both sides share their primes.
Propagate known divisors of u and v until 2^8 | u or 3^11 | v (contradiction).  Then prune to a minimal certificate."""
import sys, json
from math import lcm
sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
from mitm285 import primes_upto, mult_order, vp
E = [3, 4, 6, 7, 8, 9, 10]
assert 2 ** 9 + 1 + 2 * sum(3 ** z for z in E) == 3 ** 11      # the n = 8 padded identity
assert 2 ** 9 == 3 ** 11 - 1 - 2 * sum(3 ** z for z in E) and 256 == 1 + 3 + 9 + 243
# pins, asserted on small exponents
for u in range(1, 3000):
    if vp(3 ** u - 1, 2) == 9: assert u % 2 == 0 and vp(u, 2) == 7
for v in range(1, 3000):
    if vp(2 ** v - 1, 3) == 11: assert v % 2 == 0 and vp(v, 3) == 10
P = [p for p in primes_upto(3_000_000) if p > 3]
o2 = {}; o3 = {}
du, dv = 2 ** 7, 2 * 3 ** 10
steps = []
changed = True
while changed:
    changed = False
    for p in P:
        if p not in o3: o3[p] = mult_order(3, p); o2[p] = mult_order(2, p)
        if du % o3[p] == 0 and dv % o2[p] != 0:
            dv = lcm(dv, o2[p]); steps.append(('u->v', p, o3[p], o2[p])); changed = True
        elif dv % o2[p] == 0 and du % o3[p] != 0:
            du = lcm(du, o3[p]); steps.append(('v->u', p, o2[p], o3[p])); changed = True
        if vp(du, 2) >= 8 or vp(dv, 3) >= 11: break
    if vp(du, 2) >= 8 or vp(dv, 3) >= 11: break
dead = vp(du, 2) >= 8 or vp(dv, 3) >= 11
print('relay steps', len(steps), 'dead', dead, 'v2(du)', vp(du, 2), 'v3(dv)', vp(dv, 3))
# prune: greedy removal of steps that are not needed
def replay(S):
    a, b = 2 ** 7, 2 * 3 ** 10
    for kind, p, oi, oo in S:
        if kind == 'u->v':
            if a % o3[p]: return False
            b = lcm(b, o2[p])
        else:
            if b % o2[p]: return False
            a = lcm(a, o3[p])
    return vp(a, 2) >= 8 or vp(b, 3) >= 11
S = list(steps)
if dead:
    i = 0
    while i < len(S):
        T = S[:i] + S[i + 1:]
        if replay(T): S = T
        else: i += 1
    a, b = 2 ** 7, 2 * 3 ** 10
    for kind, p, oi, oo in S:
        if kind == 'u->v': b = lcm(b, o2[p]); print(f'  {p}: 3-clock {o3[p]} divides u  =>  2-clock {o2[p]} divides v   (now v-divisor {b})')
        else: a = lcm(a, o3[p]); print(f'  {p}: 2-clock {o2[p]} divides v  =>  3-clock {o3[p]} divides u   (now u-divisor {a})')
    print('  contradiction:', '2^8 | u against v2(u) = 7' if vp(a, 2) >= 8 else '3^11 | v against v3(v) = 10')
json.dump(dict(dead=dead, cert=S), open('/mnt/project-files/cosetsieve311/raw/E1_relay_n8.json', 'w'), indent=1)
