import sys; sys.path.insert(0, '/mnt/project-files/milestone320/scripts')
from cascade320 import Relay
from sympy import primerange
P = list(primerange(3, 3000))
cases = {
 # base 3, a >= 3:  2^i (2^m + 1) = 3^a (3^c + 1); v3(2^m+1) >= 3  <=>  m = 9 mod 18 ; c >= 1 free
 'B3 a>=3': Relay(3, +1, +1, [9], 18, [0], 1, bad=(3,)),
 # base 3, a = 2, i = 1:  16(2^u - 1) = 9(9^x - 1) ; v3(2^u-1) = 2 <=> u in {6,12} mod 18 ; v2(9^x-1) = 4 <=> x = 2 mod 4
 'B3 a=2 i=1': Relay(9, -1, -1, [6, 12], 18, [2], 4, bad=(3,)),
 # base 3, a = 2, i = 2:  32(2^u - 1) = 27(3^v - 1) ; v3(2^u-1) = 3 <=> u in {18,36} mod 54 ; v2(3^v-1) = 5 <=> v = 8 mod 16
 'B3 a=2 i=2': Relay(3, -1, -1, [18, 36], 54, [8], 16, bad=(3,)),
 # base 5, a >= 2: 2(2^m + 1) = 5^a (5^c + 1); v5(2^m+1) >= 2 <=> m = 10 mod 20
 'B5 a>=2': Relay(5, +1, +1, [10], 20, [0], 1, bad=(5,)),
 # base 5, a = 1 (anchor 128 - 125 = 3): 128(2^u - 1) = 125(5^v - 1); v5(2^u-1) = 3 <=> u in {100,200,300,400} mod 500; v2(5^v-1) = 7 <=> v = 32 mod 64
 'B5 a=1': Relay(5, -1, -1, [100, 200, 300, 400], 500, [32], 64, bad=(5,)),
}
for name, R in cases.items():
    res = R.run(P)
    print(name, '->', res)
    for x in R.log: print('   p=%d %s forced=%s ord2=%d ordq=%d new modulus %d, %d classes left' % x)
