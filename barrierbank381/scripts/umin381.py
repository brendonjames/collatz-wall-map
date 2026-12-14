# Build 381: exact cone thresholds umin[t] = least U with m^U >= 2^t (big integers), t = 0..TMAX
import sys
m = int(sys.argv[1]); T = int(sys.argv[2])
U = 0; out = []
for t in range(T + 1):
    while m ** U < 2 ** t: U += 1
    assert m ** U >= 2 ** t and (U == 0 or m ** (U - 1) < 2 ** t)
    out.append(U)
print(" ".join(map(str, out)))
