# Independent brute force: smin(m) = min binary weight of a residue X < base^m that runs >= m relay steps,
# plus node counts |T_<=K| for B_{3,2} (base 8) and B5 (base 4), over all X of weight <= K.
import sys, itertools
def run3(y, cap):
    n = 0
    while n < cap and y % 8 in (3, 7): y = (9*y + (5 if y % 8 == 3 else 9)) // 8; n += 1
    return n
def run5(y, cap):
    n = 0
    while n < cap and y % 4 in (1, 3): y = (5*y + (1 if y % 4 == 3 else 3)) // 4; n += 1
    return n
def brute(kind, K, MB):
    base, run = (8, run3) if kind == 'B32' else (4, run5)
    lb = {8: 3, 4: 2}[base]
    nodes = 0; smin = {}; M = 0
    # node at depth m = residue X < base^m (X has bits only below lb*m) with weight <= K running >= m steps
    for k in range(0, K + 1):
        for bits in itertools.combinations(range(lb * MB), k):
            X = sum(1 << b for b in bits)
            r = run(X, MB)
            top = max(bits) // lb + 1 if bits else 0   # smallest m with X < base^m
            for m in range(top, r + 1):
                nodes += 1; smin[m] = min(smin.get(m, 99), k); M = max(M, m)
    return nodes, M, [smin[m] for m in range(1, M + 1)]
kind, K, MB = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
print(kind, K, brute(kind, K, MB))
