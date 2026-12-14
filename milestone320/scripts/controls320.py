import sys; sys.path.insert(0, '/mnt/project-files/milestone320/scripts')
from cascade320 import Relay
from sympy import primerange
P = list(primerange(3, 3000))
# Control 1: base 4.  2^i (2^m + 1) = 4^a (4^c + 1) has the infinite family m = 2c (2^(2a) + 2^(2b) = 4^a + 4^b).
R = Relay(4, +1, +1, [0], 1, [0], 1); print('base-4 family (must stay open):', R.run(P), ' deductions', len(R.log))
# Control 2: planted.  8(2^u - 1) = 45(3^v - 1) has the solution (u, v) = (12, 6): 8*4095 = 45*728 = 32760.
# v3: v3(2^u-1) = 2  <=> u in {6, 12} mod 18 ; v2: v2(3^v-1) = 3 <=> v = 2 mod 4 ; prime 5 is in the constants.
R = Relay(3, -1, -1, [6, 12], 18, [2], 4, bad=(3, 5)); r = R.run(P)
print('planted (12,6) (must stay open):', r, ' u=12 alive:', 12 % R.Lu in R.U, ' v=6 alive:', 6 % R.Lv in R.V)
# Control 3: planted 2.  2^u - 1 = 3^v - 1 is only u = v = 0 ... use 3(2^u - 1) = 7(... ) skip; instead 2^i+2^j = 3^a+3^b+ k
