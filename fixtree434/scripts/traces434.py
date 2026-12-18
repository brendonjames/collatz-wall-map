"""E1 for fixtree434: higher traces and zeta polynomials of the chart blocks, from the split/double cycle-lifting rule (382).
Block t (top bit t) has eigenvalues: l-th roots of unity per SPLIT cycle of pi_t (length l), roots of z^l = -1 per DOUBLED cycle.
  Tr((M^(t))^k) = sum_{l | k} l * (S_l(t) + (-1)^(k/l) D_l(t)) = Per_k(pi_{t+1}) - Per_k(pi_t),   Per_k = #{x : pi^k(x) = x}
  det(I - z M^(t)) = prod_split (1 - z^l) * prod_doubled (1 + z^l)
usage: traces434.py NMAX KMAX m1 m2 ...  (machines x -> parity chart of mx+1)"""
import sys
import numpy as np
sys.dont_write_bytecode = True
NMAX = int(sys.argv[1]); KMAX = int(sys.argv[2]); ms = [int(a) for a in sys.argv[3:]]
def chart(m, N):
    z = np.arange(1 << N, dtype=object) if m ** N > 2**62 else np.arange(1 << N, dtype=np.int64)
    pi = np.zeros(1 << N, dtype=np.int64)
    for t in range(N):
        d = (z & 1).astype(np.int64); pi += d << t
        z = np.where(d == 1, (m * z + 1) >> 1, z >> 1)
    return pi
out = {}
for m in ms:
    P = chart(m, NMAX).tolist()
    cyc = [(0, 1)]; per = []   # per[t][k] = Per_k(pi_t)
    blocks = []
    def perk(cs): return [sum(l for _, l in cs if k % l == 0) for k in range(1, KMAX + 1)]
    per.append(perk(cyc))
    for n in range(NMAX):
        mask = (1 << (n + 1)) - 1; new = []; S = {}; D = {}
        for r, l in cyc:
            y = r
            for _ in range(l): y = P[y] & mask
            if y == r: new += [(r, l), (r + (1 << n), l)]; S[l] = S.get(l, 0) + 1
            else: new.append((r, 2 * l)); D[l] = D.get(l, 0) + 1
        cyc = new; per.append(perk(cyc)); blocks.append((S, D))
    out[m] = (per, blocks, cyc)
    print(f"== {m}x+1: Per_k(pi_N) for N = {NMAX}, k = 1..{KMAX}")
    print("   ", per[NMAX])
    print(f"   cycles at N = {NMAX}: {len(cyc)}; longest {max(l for _, l in cyc)}")
    print(f"   block traces Tr((M^(t))^k) = Per_k(pi_t+1) - Per_k(pi_t), rule form check:")
    bad = 0
    for t in range(NMAX):
        S, D = blocks[t]
        for k in range(1, KMAX + 1):
            rule = sum(l * (S.get(l, 0) + (-1) ** (k // l) * D.get(l, 0)) for l in set(S) | set(D) if k % l == 0)
            if rule != per[t + 1][k - 1] - per[t][k - 1]: bad += 1
    print(f"   rule vs telescoped Per_k: {bad} mismatches over t < {NMAX}, k <= {KMAX}")
    print("    t | Tr(M^(t))^k for k = 1..KMAX")
    for t in range(max(0, NMAX - 6), NMAX):
        print(f"   {t:2d} | " + " ".join(f"{per[t+1][k] - per[t][k]:5d}" for k in range(KMAX)))
    # zeta polynomial of the top block in compact form
    S, D = blocks[NMAX - 1]
    print(f"   det(I - z M^({NMAX-1})) = " + " * ".join([f"(1-z^{l})^{c}" for l, c in sorted(S.items())] + [f"(1+z^{l})^{c}" for l, c in sorted(D.items())]))
    # growth of Per_k with N (k = 1, 2, 3, 4, 6, 12)
    print("   growth: N | Per_1  Per_2  Per_3  Per_4  Per_6  Per_12")
    for N in range(4, NMAX + 1, 2):
        p = per[N]; print(f"   {N:2d} | " + "  ".join(f"{p[k-1]:6d}" for k in (1, 2, 3, 4, 6, 12) if k <= KMAX))
    # primitive period-k orbit counts at N (exact Mobius inversion)
    def mob(n):
        r, p, x = 1, 2, n
        while p * p <= x:
            if x % p == 0:
                x //= p
                if x % p == 0: return 0
                r = -r
            p += 1
        return -r if x > 1 else r
    pr = [sum(mob(k // d) * per[NMAX][d - 1] for d in range(1, k + 1) if k % d == 0) // k for k in range(1, KMAX + 1)]
    print(f"   primitive orbits of exact period k at N = {NMAX}: {pr}")
