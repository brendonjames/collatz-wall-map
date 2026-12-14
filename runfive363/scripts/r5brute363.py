# brute-force cross-check of r5ghost363 at small clocks: exact triple counts by histogram convolution over Z/M (M = product of lens moduli, CRT-additive)
import sys, numpy as np
def crt_val(res, mods):
    M = 1
    for m in mods: M *= m
    v = 0
    for r, m in zip(res, mods):
        Mi = M // m; v += r * Mi * pow(Mi, -1, m)
    return v % M, M
def count(E, mods, two_adic_idx, alarge, mult, K, a):
    pairs = []
    for x in range(E):
        for c in range(E):
            pairs.append(crt_val([pow(3, x, m) * (pow(3, c, m) - 1) % m for m in mods], mods)[0])
    M = 1
    for m in mods: M *= m
    h = np.bincount(np.array(pairs), minlength=M).astype(np.int64)
    L = []
    for i, m in enumerate(mods):
        L.append((-K) % m if (i in two_adic_idx and alarge) else (mult * pow(2, a + 9, m) - K) % m)
    Lv = crt_val(L, mods)[0]
    # h2 = h*h cyclic, exact via integer loop over nonzero support
    nz = np.nonzero(h)[0]; h2 = np.zeros(M, dtype=np.int64)
    for v in nz: h2 += h[v] * np.roll(h, v)
    return int(sum(h[v] * h2[(Lv - v) % M] for v in nz))
if __name__ == '__main__':
    E = int(sys.argv[1]); mods = [int(t) for t in sys.argv[2].split(',')]; tw = {len(mods) - 1} if sys.argv[3] == '1' else set()
    tot = 0
    for a in [int(t) for t in sys.argv[4].split(',')]:
        c = count(E, mods, tw, 1, 1, 512, a); tot += c; print(f'a={a}: {c}')
    print('total', tot)
