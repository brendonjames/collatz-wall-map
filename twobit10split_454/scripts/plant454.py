"""Build 454 planted controls for the weight-10 split sieve (port of twobit8_389 plant389.py to L = 124416, 8 free slots).
A plant is V = 1 + sum of 9 DISTINCT powers 3^x whose residues mod L copy a weight-10 state's pattern (exact set E plus 8 free slots),
with chosen slots lifted (x = r + L t, t >= 1); the last lifted t is solved 2-adically so that 2^20 | V (the class-mode 2-adic depth
S + v2(L) + 2 at S = 9).  The sieve must keep the plant's own split ALIVE.  usage: plant454.py OUT.json"""
import sys, json, random
L = 124416; V2 = 11; MODQ = 2 ** 20
def plant(F, E, lifted_idx, seed):
    rnd = random.Random(seed); xs = []; tt = []
    for k, r in enumerate(F):
        if k in lifted_idx[:-1]: t = rnd.randrange(1, 50); xs.append(r + L * t); tt.append(t)
        elif k not in lifted_idx: xs.append(r)
    r = F[lifted_idx[-1]]; rest = 1 + sum(pow(3, x, MODQ) for x in list(E) + xs); target = (-rest) % MODQ
    u = pow(3, L, MODQ); base = pow(3, r, MODQ)
    if base % 2 ** V2 != target % 2 ** V2: return None, None
    t = 0
    for b in range(9):
        if base * pow(u, t, 2 ** (b + V2 + 1)) % 2 ** (b + V2 + 1) != target % 2 ** (b + V2 + 1): t += 1 << b
    if base * pow(u, t, MODQ) % MODQ != target: return None, None
    if t == 0: t = 2 ** 9
    xs.append(r + L * t); tt.append(t)
    X = list(E) + xs
    if len(set(X)) != len(X): return None, None
    assert (1 + sum(pow(3, x, MODQ) for x in X)) % MODQ == 0
    return X, tt
d = json.load(open('/mnt/project-files/twobit10_423/raw/E1_w10_main.txt.json'))
pick = [(0, [3]), (0, [2, 4]), (0, [0, 3, 6]), (4, [0, 1, 2, 4])]
out = []
for si, lifted in pick:
    st = d['states'][si]; F = st[3]; E = st[1]
    for sd in range(1, 50):
        X, tt = plant(F, E, lifted, sd)
        if X: break
    assert X, "no plant found"
    out.append([st[0], E, st[2], F, X, tt])
    print('plant on state', si, 'F', F, 'lifted slots', lifted, 'seed', sd, 't', tt)
json.dump({'levels': d['levels'], 'states': out}, open(sys.argv[1], 'w'))
