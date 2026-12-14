#!/usr/bin/env python3
"""ctrl389.py -- planted weight-11 controls for the tb389 engine (cold9 chain, i = 0 fixed).
  usage: python3 -I -B ctrl389.py K D LEVELS
  Each plant: 9 random distinct exponents in [1, 400) plus one huge exponent solved 2-adically so that the
  synthetic Q = 1 + sum 3^x satisfies Q = 3^-a1 mod 2^D, i.e. it looks exactly like (1 + 2^m)/3^a1 with m >= D.
  The plant must be present among the survivors at every level the run reaches."""
import sys, random
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/twobit8_389/scripts')
import tb389 as E

def v2(n):
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k

def dlog3_2adic(t, D):
    assert t % 8 in (1, 3)
    x = 0 if t % 8 == 1 else 1
    for b in range(1, D - 2):
        if (pow(3, x, 2 ** D) - t) % 2 ** (b + 3): x += 2 ** b
    assert pow(3, x, 2 ** D) == t % 2 ** D
    return x

def state_at(P, lev, cls, xs):
    L = P.L(lev); E_ = tuple(sorted(x for x in xs if x < 5)); fr = tuple(sorted(x % L for x in xs if x >= 5))
    return (cls, E_, None, fr)

def main():
    K, D, levels = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(389)
    P = E.Problem(11, smax=8, base=E.COLD9_LEVELS)
    print(f'planted weight-11 controls: K={K}, 2-adic depth D={D}, chain levels {P.levels[:levels + 1]}')
    allok = True
    for k in range(K):
        while True:
            xs = sorted(rng.sample(range(1, 400), 9)); a1 = rng.randrange(6, 60)
            s = 1 + sum(3 ** x for x in xs); t = (pow(3, -a1, 2 ** D) - s) % 2 ** D
            if t % 8 not in (1, 3): continue
            xb = dlog3_2adic(t, D) + 2 ** (D - 2) * rng.randrange(1, 4)
            if xb in xs: continue
            xs = xs + [xb]; break
        pid = f'plant11_{k}'
        E.PLANT[pid] = (lambda s=s, xb=xb: (lambda M: (s + pow(3, xb, M)) % M))()
        cls = ('P', pid, a1)
        st = E.stage1(P, [cls], log=lambda *a: None)
        rep = [state_at(P, 0, cls, xs) in set(st)]
        for lev in range(1, levels + 1):
            st = E.lift(P, st, lev, log=lambda *a: None)
            rep.append(state_at(P, lev, cls, xs) in set(st))
            if not st: break
        ok = all(rep) and len(rep) == levels + 1; allok &= ok
        print(f'  {pid}: a1={a1} max exponent={max(xs)} present at levels 0..{len(rep) - 1}: {rep}  survivors at end: {len(st)}  {"OK" if ok else "LOST"}', flush=True)
    print('ALL PLANTS SURVIVE' if allok else 'PLANT LOST -- ENGINE UNSOUND')

main()
