import sys, time, math; sys.path.insert(0,'/mnt/project-files/carrydeficit302/scripts')
import runsieve302 as rs
from runsieve302 import *
pool = harvest(3_000_000); Lx = 2**8*3**7
c, n, R, Lb = map(int, sys.argv[1:5]); rs.LIFT2[0] = int(sys.argv[5]) if len(sys.argv) > 5 else 0
rs.CMULT[0] = c
x = c << n; tr = []
while x: tr.append(x % 3); x //= 3
print('planted', c, n, 'trits', ''.join(map(str, tr)), 'R', R)
for k in range(6, len(tr) + 3):
    bits = tuple((tr + [0] * 5)[:k + 1])
    J = min(10, 2 + vp(Lb, 2), math.floor(k * math.log2(3)) + 1)
    bp = pick_primes(pool, Lb, k, J); xp = pick_primes(pool, Lx, k, 0, 62, must=[257, 17497, 52489])
    e = Engine(Lb, J, bp, Lx, xp, pool)
    Es = boundaries(list(bits)); cc = len(Es)
    if cc >= 2 * R - 1: print(k, ''.join(map(str, bits)), 'all boundaries seen (small bucket)'); break
    f = 2 * R - 1 - cc; fp = (f + 1) // 2 if cc % 2 == 0 else f // 2; fm = f - fp
    true_cls = (n % 2 ** e.A, n % (2 * 3 ** k))
    alive = False; nsurv = 0
    for cls in e.classes(bits, k):
        surv, over = e.base_survivors(Es, fp, fm, cls)
        nsurv += len(surv)
        lifted = [s for s in surv if e.lift_alive(Es, cls, *s)]
        if lifted: alive = True
        if cls[0] == true_cls[0]: tc = (cls, len(surv), len(lifted))
    print(k, ''.join(map(str, bits)), 'alive' if alive else 'DEAD', 'surv', nsurv, 'true class', tc)
