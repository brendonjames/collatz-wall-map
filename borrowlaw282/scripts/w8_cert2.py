"""Build 282 E3.3b: second, differently-built check of the three weight-8 rows Build 281's code cannot answer
(five or six free exponents with a big modulus): the two-key multiset engine instead of the deduplicated sumset."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from sieve282 import BigEngine, alive_peel
out = []
for k, E, P1, P2, J in [(2, (1,), [5, 7, 13], [19, 37, 73], 3), (4, (2,), [13, 109], [433, 3889], 0), (4, (2, 3), [13, 109], [433, 3889], 0)]:
    K = 1 + sum(3**e for e in E); r = 7 - len(E)
    be = BigEngine(P1, P2, J, k)
    n, w = be.alive(K, r) if r <= 5 else alive_peel(be, K, r)
    s = f'  level {k} {E} free {r} primes {sorted(P1+P2)} J={J} L={be.L}: reachable targets {n} (two-key multiset engine)'
    print(s, flush=True); out.append(s); assert n == 0
open(os.path.join(HERE, '..', 'raw', 'W8_cert2.txt'), 'w').write('\n'.join(out) + '\n')
