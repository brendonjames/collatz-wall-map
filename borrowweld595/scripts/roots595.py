# Build 595: the 2^E0 depth-E0 nodes of the real root-0 relay tree (B32 and B32P), with their prefix cost S0. Writes raw/roots_<M>_E<e0>.txt
import os, sys
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
def step(y, P): return (9*y + 5)//8 if y % 8 == 3 else ((9*y - 7)//8 if P else (9*y + 9)//8)
def nodes(e0, P):
    lev = [('', 0, 0)]
    for s in range(e0):
        nl = []
        for tag, z, S in lev:
            c = (3 - z) % 4
            for b in (0, 1):
                t = c + 4*b; nl.append((tag + str(b), step(z + t * 9**s, P), S + bin(t).count('1')))
        lev = nl
    return lev
if __name__ == '__main__':
    for P, M in ((0, 'B32'), (1, 'B32P')):
        for e0 in (4, 5, 6):
            with open(os.path.join(RAW, f'roots_{M}_E{e0}.txt'), 'w') as f:
                for tag, z, S in nodes(e0, P): f.write(f'n{tag} {z} {S}\n')
