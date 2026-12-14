import sys
def tern_digits(n):
    # base-3 digits via base 3^20 chunks
    B = 3 ** 20; ds = []
    while n:
        n, r = divmod(n, B)
        for _ in range(20): ds.append(r % 3); r //= 3
    while ds and ds[-1] == 0: ds.pop()
    return ds
J = int(sys.argv[1]); from collections import Counter
cnt = Counter(); sols = []
for j in range(1, J + 1):
    for i in range(j):
        d = tern_digits(2 ** i + 2 ** j)
        if max(d) <= 1:
            w = sum(d); cnt[w] += 1; sols.append((i, j, 2 ** i + 2 ** j, w))
print("two-bit values 2^i + 2^j (0 <= i < j <= %d) with ternary digits in {0,1}:" % J)
for s in sols: print("  i=%d j=%d value=%d weight=%d" % s)
print("by weight:", dict(sorted(cnt.items())))
