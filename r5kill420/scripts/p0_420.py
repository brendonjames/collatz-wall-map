# Build 420 P0: lens primes for clocks E (primes p < LIM with ord_p(3) | E and ord_p(2) | E),
# found by trial division of gcd(3^E - 1, 2^E - 1), with exact orders.
import sys, math
from sympy import n_order, factorint, isprime
LIM = 5 * 10**7
def lens(E):
    g = math.gcd(pow(3, E) - 1, pow(2, E) - 1)
    out = []
    # g is divisible by small primes; strip them by trial division up to LIM via sieve over p | g
    from sympy import primerange
    for p in primerange(3, LIM):
        if g % p == 0:
            out.append(p)
            while g % p == 0: g //= p
            if g == 1: break
    return out, g
for E in map(int, sys.argv[1:]):
    ps, rest = lens(E)
    print(f"E={E} = {factorint(E)}: {len(ps)} odd lens primes < {LIM:.0e}; cofactor after stripping {'1' if rest==1 else str(rest.bit_length())+' bits'}")
    for p in ps:
        o3, o2 = n_order(3, p), n_order(2, p)
        assert E % o3 == 0 and E % o2 == 0 and pow(3, o3, p) == 1 and pow(2, o2, p) == 1
        print(f"   p={p:>9}  ord3={o3:>6} = {factorint(o3)}  ord2={o2:>6}")
    k = E.bit_length()
    v2 = (E & -E).bit_length() - 1
    print(f"   2-adic lens: 3-clock mod 2^D is 2^(D-2); usable depth D with 2^(D-2) | E: D <= {v2 + 2} -> mod {2**(v2+2)}")
