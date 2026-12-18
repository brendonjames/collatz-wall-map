"""Build 491 E1 (full ladder): every seed that lands on a rung (306 + 665j, 485 + 1054j) must be 2^a 3^b with b < 306 + 665j
(the pair argument in pow491.py).  Rungs j >= 24 have eps < 0 and cannot be landed at all.  So the whole ladder j = 1..23
is a finite question: walk 3^b for b = 0..15600 in exact integers (gmpy2) and record every landing pair.
usage: python3 -I -B ladder491.py BMAX OUT"""
import sys, math, time
from multiprocessing import Pool
import gmpy2
from gmpy2 import mpz
def orbit(b):
    x = mpz(3) ** b; n = 0; K = 0; last = None
    while x != 1:
        last = x; x = 3 * x + 1; n += 1; s = gmpy2.bit_scan1(x); x >>= s; K += s
    return b, n + b, K, int(last) if last is not None and last < 10 ** 12 else -1
def main(BMAX, out):
    t0 = time.time()
    with Pool(4) as pool: rows = pool.map(orbit, range(BMAX + 1), chunksize=64)
    rung = {(306 + 665 * j, 485 + 1054 * j): j for j in range(0, 30)}
    L = [f"seeds 3^b, b = 0..{BMAX}: {len(set((N, K) for _, N, K, _ in rows))} distinct landing pairs ({time.time() - t0:.0f} s)"]
    hits = {}
    for b, N, K, door in rows:
        if (N, K) in rung: hits.setdefault(rung[(N, K)], []).append((b, door))
    for j in sorted(rung):
        pass
    for (N, K), j in sorted(rung.items(), key=lambda kv: kv[1]):
        eps = K - N * math.log2(3)
        h = hits.get(j, [])
        L.append(f"rung j={j:2d} ({N}, {K}) eps={eps:+.4e} landing seeds: {[b for b, _ in h] if h else 'none'}" + (f" doors {sorted(set(d for _, d in h))}" if h else ""))
    soft = sorted(set((N, K) for _, N, K, _ in rows if K - N * math.log2(3) < 0.0015))
    L.append(f"all landing pairs with eps < 0.0015: {soft}")
    open(out, 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
if __name__ == '__main__':
    main(int(sys.argv[1]), sys.argv[2])
