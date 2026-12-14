# Same fair-coin check as coin319.py, on the B5 relay tree (base-4 digits, multiplier 5).
import sys
K = int(sys.argv[1]); P5 = [1]
for i in range(300): P5.append(P5[-1] * 5)
same = diff = 0; st = [(0, 0, 0, -1)]
while st:
    m, z, w, last = st.pop()
    cL = bin((3 - z) & 3).count('1'); cl = bin((1 - z) & 3).count('1')
    if last >= 0:
        cheap = 0 if cL < cl else 1
        if cheap == last: same += 1
        else: diff += 1
    for lp in (0, 1):
        b = ((1 if lp else 3) - z) & 3; w2 = w + bin(b).count('1')
        if w2 > K: continue
        st.append((m + 1, (5 * (z + P5[m] * b) + (3 if lp else 1)) >> 2, w2, lp))
print('B5 K', K, 'cheap child keeps letter', same, 'switches', diff, 'switch share', diff / (same + diff))
