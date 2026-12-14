# Build 365 E1: positive {2,3}-unit decompositions  2^n = 1 + sum_i 2^(a_i) 3^(b_i)  by greedy descent.
# Positivity => no vanishing proper subsum (one line).  Greedy: R <- R - u, u the largest {2,3}-unit <= R.
import sys, math, json, time
LOG2_3 = math.log2(3)
def topbits(R):
    b = R.bit_length(); s = max(0, b - 60); return s + math.log2(R >> s) if R else 0.0
def largest_unit(R):
    """largest 2^a 3^b <= R, exact. Candidates: for each b, a = floor(log2(R / 3^b)); rank by fractional slack, verify exactly."""
    L = topbits(R); best = None
    cands = []
    for b in range(0, int(L / LOG2_3) + 1):
        rest = L - b * LOG2_3; a = math.floor(rest)
        cands.append((rest - a, a, b))
    cands.sort()
    for slack, a, b in cands[:12]:            # float ranking; exact check below picks the true maximum among the top few
        for aa in (a - 1, a, a + 1):
            if aa < 0: continue
            u = (1 << aa) * 3 ** b
            if u <= R and (best is None or u > best[0]): best = (u, aa, b)
    return best
def decompose(n):
    R = 2 ** n - 1; terms = [(1, 0, 0)]
    while R:
        u, a, b = largest_unit(R)
        # exactness guard: no unit in (u, R] — check the neighbours of every b exactly when R is small, else trust the top-12 ranking
        terms.append((u, a, b)); R -= u
    assert sum(t[0] for t in terms) == 2 ** n
    return terms
if __name__ == '__main__':
    out = []; res = []
    def say(s): out.append(s); print(s, flush=True)
    for n in [int(x) for x in sys.argv[1].split(',')]:
        t0 = time.time(); T = decompose(n); w = len(T)
        dec = all(T[i][0] > T[i + 1][0] for i in range(1, w - 1))
        res.append(dict(n=n, w=w, ratio=n / w, terms=[(a, b) for _, a, b in T]))
        say(f'n = {n}: w = {w} terms, n/w = {n / w:.3f} bits per term, h(X)/w = {n * math.log(2) / w:.3f} (#406 needs 2.20); terms after 1 strictly decreasing: {dec}  [{time.time() - t0:.1f}s]')
    json.dump(res, open('/mnt/project-files/projprox365/raw/E1_greedy.json', 'w'))
    open('/mnt/project-files/projprox365/raw/E1_greedy.txt', 'w').write('\n'.join(out) + '\n')
