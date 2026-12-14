"""Build 316 controls: a generic weight-capped cone tree for any map built from letters
   y = res (mod 2^k)  ->  (p^u y + c) / 2^k,
with worst-case slopes at y >= Y0 (exact rationals, compared exactly: a prefix survives iff prod of ratios >= 1).
Node: word W, canonical residue r_W mod 2^K, state z = R^m(r_W); child letter picks the unique b in [0, 2^k) with
z + p^U b = res (mod 2^k).  usage: ctrl316.py MACHINE Kmax MCAP logY NODECAP"""
import sys
from fractions import Fraction as F
MACH = {
 'B32':  (3, [(1, 0, 0, 0), (2, 1, 1, 1), (3, 3, 2, 5), (3, 7, 2, 9)]),     # (k, res, u, c): H, S, L, L'
 'B52':  (5, [(1, 0, 0, 0), (2, 1, 1, 3), (3, 3, 2, 5), (3, 7, 2, 1)]),     # Build 303's B_{5,2}
 'B53':  (5, [(1, 0, 0, 0), (2, 3, 1, 1), (3, 1, 2, 7), (4, 13, 3, 39), (4, 5, 3, 47)]),  # Build 307's B_{5,3}
}
def run(name, Kmax, MCAP, logY, NODECAP):
    p, L = MACH[name]; Y0 = 2 ** logY
    for k, res, u, c in L:
        if k > 1: assert (p ** u * res + c) % 2 ** k == 0
    ratio = [F(p ** u * Y0 + c, 2 ** k * Y0) for k, res, u, c in L]   # worst case at y = Y0 (decreasing in y; c >= 0)
    cnt_w = [0] * (Kmax + 1); maxd_w = [-1] * (Kmax + 1); nodes = 0; capped = 0; deepest = (0, '')
    stack = [(0, 0, 0, 0, F(1), '')]   # m, U, z, w, product, word
    letters = 'HSLlM'[:len(L)] if name != 'B53' else 'H123q'
    while stack:
        m, U, z, w, pr, word = stack.pop()
        nodes += 1; cnt_w[w] += 1
        if m > maxd_w[w]: maxd_w[w] = m
        if m > deepest[0]: deepest = (m, word)
        if nodes > NODECAP: return dict(status='NODECAP', nodes=nodes, cnt_w=cnt_w, maxd_w=maxd_w, deepest=deepest, capped=capped)
        if m >= MCAP: capped += 1; continue
        pu = p ** U
        for i, (k, res, u, c) in enumerate(L):
            npr = pr * ratio[i]
            if npr < 1: continue
            M = 2 ** k
            b = ((res - z) * pow(pu, -1, M)) % M
            w2 = w + bin(b).count('1')
            if w2 > Kmax: continue
            t = z + pu * b
            nz = (p ** u * t + c) // M if k > 1 else t // 2
            assert (p ** u * t + c) % M == 0 if k > 1 else t % 2 == 0
            stack.append((m + 1, U + u, nz, w2, npr, word + letters[i]))
    return dict(status='CLOSED', nodes=nodes, cnt_w=cnt_w, maxd_w=maxd_w, deepest=deepest, capped=capped)

if __name__ == '__main__':
    name, K, MC, ly, NC = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    r = run(name, K, MC, ly, NC)
    cum = 0; em = -1
    print(f'{name} Kmax {K} MCAP {MC} Y0 2^{ly}: {r["status"]} after {r["nodes"]} nodes, depth-capped leaves {r["capped"]}')
    for w in range(K + 1):
        cum += r['cnt_w'][w]; em = max(em, r['maxd_w'][w]); print(f'  W {w} {r["cnt_w"][w]} {cum} {em}')
    print(f'  deepest depth {r["deepest"][0]} word {r["deepest"][1][:200]}')
