# Is the cheap child's letter a fair coin relative to the parent's letter? Exact DFS over T_<=K (B_{3,2}).
# At each non-root node with letter P, children L/l cost c_L = S2((3-z)&7), c_l = S2((7-z)&7) = c_L +/- 1.
# Count how often the cheaper child keeps the parent's letter (no handoff) vs switches (handoff).
import sys
K = int(sys.argv[1]); P9 = [1]
for i in range(300): P9.append(P9[-1] * 9)
same = diff = 0; st = [(0, 0, 0, -1)]
while st:
    m, z, w, last = st.pop()
    cL = bin((3 - z) & 7).count('1'); cl = bin((7 - z) & 7).count('1')
    if last >= 0:
        cheap = 0 if cL < cl else 1
        if cheap == last: same += 1
        else: diff += 1
    for lp in (0, 1):
        b = ((7 if lp else 3) - z) & 7; w2 = w + bin(b).count('1')
        if w2 > K: continue
        st.append((m + 1, (9 * (z + P9[m] * b) + (9 if lp else 5)) >> 3, w2, lp))
print('K', K, 'cheap child keeps letter', same, 'switches', diff, 'switch share', diff / (same + diff))
