# Build 382 controls: C3 ghost erasure for the chart fixed points, and the ceiling-ring parity sieve.
# C3: for 3x+1 the 2-adic fixed point -1 has positive shadows 2^k - 1, fixed by pi_N for every
#     N <= k + v2(3^k - 1); same for 7x+1's -1/3 (shadows = the k-bit truncations).
# usage: ctrl382.py
import importlib.util
spec = importlib.util.spec_from_file_location("cy", "/mnt/project-files/blocksieve382/scripts/cycles382.py")
cy = importlib.util.module_from_spec(spec); spec.loader.exec_module(cy)

def word(m, x, n):
    w = 0
    for t in range(n):
        d = x & 1; w |= d << t; x = (m * x + 1) >> 1 if d else x >> 1
    return w

def v2(v): return (v & -v).bit_length() - 1
print("C3 ghost shadows of the 2-adic fixed point -1 on 3x+1: x = 2^k - 1 (a positive integer)")
for k in (4, 8, 12, 16, 20, 24):
    x = (1 << k) - 1; last = max(n for n in range(1, 3 * k) if word(3, x, n) == x % (1 << n))
    print("  k=%2d: fixed by pi_N for every N <= %d; predicted k + v2(3^k - 1) = %d" % (k, last, k + v2(3 ** k - 1)))
print("C3 on 7x+1: k-bit truncations of the 2-adic fixed point -1/3 = ...01010101")
for k in (8, 12, 16, 20):
    inv3 = pow(3, -1, 1 << (3 * k)); x = ((-inv3) % (1 << (3 * k))) & ((1 << k) - 1)
    last = max(n for n in range(1, 3 * k) if word(7, x, n) == x % (1 << n))
    print("  k=%2d: x = %d fixed by pi_N for N <= %d" % (k, x, last))
