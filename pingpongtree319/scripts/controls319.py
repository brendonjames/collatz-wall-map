# Generic exact macro-tree in Python big ints, for the control gauntlet.
# A relay family = (lb, a, letters): seeds X = sum b_m (2^lb)^m, letter i applies to y = r_i mod 2^lb and sends y -> (a*y + c_i)/2^lb.
# Node at depth m: z_m = image after m steps of the partial seed; next digit b forced per letter: b = (r_i - z) * inv(a^m) mod 2^lb
# (for a = 1 mod 2^lb this is just r_i - z). Weight = binary weight of the seed. Records nodes, M, smin, Hmax, w_hand.
import sys
FAM = {
 'B32':  (3, 9,   [(3, 5), (7, 9)]),            # ghosts -5, -9
 'B5':   (2, 5,   [(3, 1), (1, 3)]),            # ghosts -1, -3
 'B53':  (4, 125, [(13, 39), (5, 47)]),         # Build 307 long relay (three odd steps + one halving), ghosts -39/109, -47/109
 '3x+1': (1, 3,   [(1, 1)]),                    # odd y -> (3y+1)/2, one letter, ghost -1
}
def tree(fam, K, MCAP=400):
    lb, a, LET = FAM[fam]; B = 1 << lb; mask = B - 1
    st = dict(nodes=0, M=0, smin={}, hmax=0, wh={}, deep=None)
    stack = [(0, 0, 0, 0, -1, 1, 0)]   # m, z, w, h, last, a^m, seed
    while stack:
        m, z, w, h, last, am, X = stack.pop()
        st['nodes'] += 1; st['smin'][m] = min(st['smin'].get(m, 1 << 30), w)
        if m > st['M'] or (m == st['M'] and st['deep'] and w < st['deep'][1]): st['M'] = m; st['deep'] = (X, w, h)
        st['hmax'] = max(st['hmax'], h); st['wh'][h] = min(st['wh'].get(h, 1 << 30), w)
        if m >= MCAP: continue
        inv = pow(am, -1, B)
        for i, (r, c) in enumerate(LET):
            b = ((r - z) * inv) & mask
            w2 = w + bin(b).count('1')
            if w2 > K: continue
            t = z + am * b; u = a * t + c
            assert u & mask == 0
            stack.append((m + 1, u >> lb, w2, h + (1 if last >= 0 and last != i else 0), i, am * a, X + (b << (lb * m))))
    return st
def wh_table(st):
    hm = st['hmax']; out = []; cur = 1 << 30
    for h in range(hm, -1, -1):
        cur = min(cur, st['wh'].get(h, 1 << 30)); out.append(cur)
    return out[::-1]
if __name__ == '__main__':
    fam, K = sys.argv[1], int(sys.argv[2])
    st = tree(fam, K)
    print(fam, 'K', K, 'nodes', st['nodes'], 'M', st['M'], 'Hmax', st['hmax'])
    print(' smin', [st['smin'][m] for m in range(1, st['M'] + 1)])
    print(' w_hand', wh_table(st))
    if st['deep']: print(' deep X', st['deep'][0], 'w', st['deep'][1], 'h', st['deep'][2])
