# lens primes of a clock E: odd primes p > 3 with 2^E = 3^E = 1 mod p, found as prime divisors of gcd(2^E - 1, 3^E - 1)
import sys
from math import gcd
from sympy import factorint, n_order
def lens(E):
    g = gcd(2 ** E - 1, 3 ** E - 1)
    f = factorint(g, limit=10 ** 7)
    return sorted(p for p in f if p > 3), g
if __name__ == '__main__':
    for E in map(int, sys.argv[1:]):
        ps, g = lens(E)
        print(E, ps, [(n_order(2, p), n_order(3, p)) for p in ps if p < 10 ** 12])
