import sys; sys.path.insert(0,'/mnt/project-files/dualsqueeze290/scripts')
from coweight290 import fiber_run
s = int(sys.argv[1]); k = int(sys.argv[2])
# lift: Lx = 2^6 * 3^6 = 46656 ; lens primes with ord3 | Lx, ord2 2-part <= 2^7, 3-part <= 3^k
fiber_run(s, k, 576, 8, 46656, [17497, 487, 163, 1297, 3889])
