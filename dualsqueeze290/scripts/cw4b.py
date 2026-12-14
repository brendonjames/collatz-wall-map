import sys; sys.path.insert(0,'/mnt/project-files/dualsqueeze290/scripts')
from coweight290 import *
pool = harvest(3_000_000)
from mitm285 import mult_order
pool[52489] = (mult_order(2,52489), mult_order(3,52489))
base,_ = pick_primes(576, 10, pool, 60, 8)
for extra, Lx in (([52489, 17497, 487, 163], 139968),):
    eng = CoFiber(576, 8, base, Lx, extra, pool)
    E = {3,4,6,7}; k = 10; alive = 0; surv_n = 0
    for cls in eng.classes(E, k):
        surv, over = eng.base_survivors(E, 0, cls)
        surv_n += len(surv)
        for D, zs in surv:
            if eng.lift_alive(E, cls, D, zs): alive += 1; print('alive', cls, D, zs)
    print('pattern (3,4,6,7) s=4 k=10, lens', extra, 'Lx', Lx, ': base survivors', surv_n, 'lifted alive', alive, 'pool 52489', pool[52489])
