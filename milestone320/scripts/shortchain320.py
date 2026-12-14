# Look for a short hand chain: greedy, at each step apply the single prime (p < 400) that removes the largest share of classes.
import sys, copy; sys.path.insert(0, '/mnt/project-files/milestone320/scripts')
from cascade320 import Relay
from sympy import primerange
P = list(primerange(3, 400))
def frac(R): return len(R.U) / R.Lu * len(R.V) / R.Lv
def greedy(R, maxlen=12):
    chain = []
    while R.U and R.V and len(chain) < maxlen:
        best = None
        for p in P:
            T = copy.deepcopy(R); T.log = []
            if T.step(p):
                f = frac(T)
                if best is None or f < best[0]: best = (f, p, T)
        if best is None: break
        R = best[2]; chain.append((best[1], R.log[-1] if R.log else None))
    return chain, (not R.U or not R.V)
for name, R in {'B5 a=1': Relay(5, -1, -1, [100, 200, 300, 400], 500, [32], 64, bad=(5,)),
                'B5 a>=2': Relay(5, +1, +1, [10], 20, [0], 1, bad=(5,)),
                'B3 a=2 i=1': Relay(9, -1, -1, [6, 12], 18, [2], 4, bad=(3,)),
                'B3 a=2 i=2': Relay(3, -1, -1, [18, 36], 54, [8], 16, bad=(3,))}.items():
    ch, dead = greedy(R)
    print(name, 'closed' if dead else 'open', 'with primes', [p for p, _ in ch])
    for p, l in ch: print('    ', l)
