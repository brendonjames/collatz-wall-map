"""Build 297 E1: the order-8 survivor 533*2^n - 7099*3^m = -6865, anchor (18, 9). Exact valuation cascade.
Above the anchor (u = n - 18, v = m - 9 >= 1):  533 * 2^18 (2^u - 1) = 7099 * 3^9 (3^v - 1).
Transfer rules (l prime, l not 2, 3):
  l | 3^v - 1 and l not | 533  =>  l | 2^u - 1  =>  ord_l(2) | u
  l | 2^u - 1 and l not | 7099 =>  l | 3^v - 1  =>  ord_l(3) | v
Start: v_3(u) = 8 and 2 | u ; v_2(v) = 16. Contradiction: v_3(Du) >= 9 or v_2(Dv) >= 17, where Du | u and Dv | v are the
divisors proved so far.  usage: python3 -I cascade297.py PRIME_BOUND"""
import sys, os, time, math
import numpy as np
from math import lcm
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
N = int(sys.argv[1]) if len(sys.argv) > 1 else 2 * 10 ** 6
OUT = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); OUT.append(s)
def vp(x, p):
    c = 0
    while x % p == 0: x //= p; c += 1
    return c
def spf_sieve(n):
    s = np.zeros(n + 1, dtype=np.int64)
    for i in range(2, int(n ** 0.5) + 1):
        if s[i] == 0:
            blk = s[i * i::i]; blk[blk == 0] = i
    return s
def factor_small(x, spf):
    f = {}
    while x > 1:
        p = int(spf[x]) or x
        f[p] = f.get(p, 0) + 1; x //= p
    return f
def order(a, l, fac):
    o = l - 1
    for q in fac:
        while o % q == 0 and pow(a, o // q, l) == 1: o //= q
    return o

P('=== P0.1 the equation and its anchor ===')
P(f'  533 = 13 * 41: {13 * 41 == 533};  7099 = 31 * 229: {31 * 229 == 7099}; both prime to 6')
P(f'  533 * 2^18 - 7099 * 3^9 = {533 * 2 ** 18 - 7099 * 3 ** 9} (want -6865)')
sols = [(n, m) for n in range(0, 400) for m in range(0, 260) if 533 * 2 ** n - 7099 * 3 ** m == -6865]
P(f'  all solutions with n < 400, m < 260 (direct): {sols}')
P('  size: for n > 18, 7099*3^m = 533*2^n + 6865 > 533*2^18 + 6865 = 7099*3^9, so m > 9; and conversely. So u, v >= 1 together.')
P('  3-adic pin: v_3(LHS) = v_3(2^u - 1) (533 prime to 3); v_3(RHS) = 9 + v_3(3^v - 1) = 9. So v_3(2^u - 1) = 9:')
P('    u even (2^odd - 1 = 1 mod 3), and v_3(4^(u/2) - 1) = 1 + v_3(u/2) = 9 => v_3(u) = 8, 2 * 3^8 = 13122 | u, 3^9 not | u.')
P('  2-adic pin: v_2(LHS) = 18; v_2(3^v - 1) = 1 if v odd, 2 + v_2(v) if v even  =>  v even and v_2(v) = 16: 2^16 | v, 2^17 not | v.')
for x in range(1, 400):
    assert vp(4 ** x - 1, 3) == 1 + vp(x, 3)
    if x % 2 == 0: assert vp(3 ** x - 1, 2) == 2 + vp(x, 2)
P('  (both valuation laws asserted for exponents < 400)')
P()
P(f'=== E1 cascade over primes l < {N:,} ===')
t0 = time.time()
spf = spf_sieve(N)
primes = [int(p) for p in np.nonzero(spf == 0)[0] if p >= 5]
ORD = {}
for l in primes:
    if l in (13, 41, 31, 229): continue
    fac = factor_small(l - 1, spf)
    ORD[l] = (order(2, l, fac), order(3, l, fac))
P(f'  orders computed for {len(ORD):,} primes in {time.time() - t0:.0f}s')
Du = 2 * 3 ** 8; Dv = 2 ** 16
used = []; changed = True; rnd = 0
while changed:
    changed = False; rnd += 1
    for l, (o2, o3) in ORD.items():
        if Dv % o3 == 0 and Du % o2 != 0:          # l | 3^v - 1, l not | 533  => ord_l(2) | u
            nDu = lcm(Du, o2); used.append(('v->u', l, o2, o3)); Du = nDu; changed = True
            if vp(Du, 3) >= 9: break
        if Du % o2 == 0 and Dv % o3 != 0:          # l | 2^u - 1, l not | 7099 => ord_l(3) | v
            nDv = lcm(Dv, o3); used.append(('u->v', l, o2, o3)); Dv = nDv; changed = True
            if vp(Dv, 2) >= 17: break
    if vp(Du, 3) >= 9 or vp(Dv, 2) >= 17: break
P(f'  rounds {rnd}; transfers used {len(used)}; final Du = {Du} (v_2 {vp(Du, 2)}, v_3 {vp(Du, 3)}), Dv: v_2 {vp(Dv, 2)}, v_3 {vp(Dv, 3)}, size {Dv.bit_length()} bits')
contra = vp(Du, 3) >= 9 or vp(Dv, 2) >= 17
P(f'  CONTRADICTION: {contra}' + (f'  (fired by {used[-1]})' if contra else ''))
if contra:
    # minimal chain: replay backwards which transfers are needed (greedy pruning)
    def replay(chain):
        Du_, Dv_ = 2 * 3 ** 8, 2 ** 16
        for d, l, o2, o3 in chain:
            if d == 'v->u':
                if Dv_ % o3: return False
                Du_ = lcm(Du_, o2)
            else:
                if Du_ % o2: return False
                Dv_ = lcm(Dv_, o3)
        return vp(Du_, 3) >= 9 or vp(Dv_, 2) >= 17
    chain = list(used)
    i = len(chain) - 2
    while i >= 0:
        trial = chain[:i] + chain[i + 1:]
        if replay(trial): chain = trial
        i -= 1
    P(f'  pruned certificate ({len(chain)} transfers), each checked by recomputing the order from scratch:')
    Du_, Dv_ = 2 * 3 ** 8, 2 ** 16
    for d, l, o2, o3 in chain:
        fac = factor_small(l - 1, spf)
        assert order(2, l, fac) == o2 and order(3, l, fac) == o3 and pow(2, o2, l) == 1 and pow(3, o3, l) == 1
        if d == 'v->u':
            assert Dv_ % o3 == 0 and l not in (13, 41); Du_ = lcm(Du_, o2)
            P(f'    l = {l:>9d}: ord_l(3) = {o3} divides v (known 2^{vp(Dv_, 2)}...) => l | 3^v - 1 => l | 2^u - 1 => ord_l(2) = {o2} | u.  u-divisor now v2={vp(Du_, 2)} v3={vp(Du_, 3)}')
        else:
            assert Du_ % o2 == 0 and l not in (31, 229); Dv_ = lcm(Dv_, o3)
            P(f'    l = {l:>9d}: ord_l(2) = {o2} divides u => l | 2^u - 1 => l | 3^v - 1 => ord_l(3) = {o3} | v.  v-divisor now v2={vp(Dv_, 2)} v3={vp(Dv_, 3)}')
    P(f'  => v_3(u) >= {vp(Du_, 3)} or v_2(v) >= {vp(Dv_, 2)}: contradicts the pins (8 and 16). No solution with n > 18.')
open(os.path.join(RAW, 'E1_cascade.txt'), 'w').write('\n'.join(OUT) + '\n')
