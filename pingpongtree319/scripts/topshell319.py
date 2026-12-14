# P0.1 side checks on the top weight shell w = K of T_<=K (B_{3,2}): what fraction of w=K nodes have a child
# (z = 3 or 7 mod 8), and at w = K-1 what fraction have 0/1/2 legal children. Exact DFS in Python ints.
import sys
K = int(sys.argv[1]); P = [1]
for i in range(400): P.append(P[-1] * 9)
top = [0, 0]; sub = [0, 0, 0]; nodes = 0
st = [(0, 0, 0)]
while st:
    m, z, w = st.pop(); nodes += 1; kids = 0
    for lp in (0, 1):
        b = ((7 if lp else 3) - z) & 7; w2 = w + bin(b).count('1')
        if w2 > K: continue
        kids += 1; st.append((m + 1, (9 * (z + P[m] * b) + (9 if lp else 5)) >> 3, w2))
    if w == K: top[kids > 0] += 1
    if w == K - 1: sub[kids] += 1
print('K', K, 'nodes', nodes, 'top-shell nodes', sum(top), 'share', sum(top) / nodes)
print(' w=K nodes with a child', top[1], 'fraction', top[1] / sum(top), ' (dead fraction', top[0] / sum(top), ')')
print(' w=K-1 nodes with 0/1/2 children', sub, [round(x / sum(sub), 4) for x in sub])
