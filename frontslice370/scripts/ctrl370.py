"""Build 370 P0.1 and controls.
(1) The L-step minimum extra weight from state z at depth d, computed by brute force on exact integers, equals the residue table
    T_L[d](z mod 8^L) built by the depth-indexed DP, for random big z and random d.  (2) The depth-blind reading fails: exhibit residues x
    whose L-step cost differs between two depths.  (3) Negative ghosts: the all-L and all-L' words have least residues 8^m - 5, 8^m - 9 of weight 3m - 1,
    and they are the only words of the top weight in the full histograms."""
import random, sys
sys.path.insert(0, '/mnt/project-files/gibbsfreeze340/scripts')
import spec340 as S
P, B, TGT, OFF = 9, 3, (3, 7), (5, 9)
def kid(z, d, e):
    t = (TGT[e] - z) % 8; u = 9 * (z + t * 9 ** d) + OFF[e]; assert u % 8 == 0; return u // 8, bin(t).count('1')
def brute(z, d, L):
    if L == 0: return 0
    return min(c + brute(u, d + 1, L - 1) for u, c in (kid(z, d, e) for e in (0, 1)))
def table(d, L):
    """T_L[d] as a dict over residues x mod 8^L, by the residue DP (the C engine's recursion)"""
    prev = None
    for r in range(1, L + 1):
        dd = d + L - r; N = 8 ** r; pd = pow(9, dd, N); cur = [0] * N
        for x in range(N):
            best = 99
            for e in (0, 1):
                t = (TGT[e] - x) % 8; s = (x + t * pd) % N; v = (9 * s + OFF[e]) % N
                c = bin(t).count('1') + (prev[v >> 3] if r > 1 else 0); best = min(best, c)
            cur[x] = best
        prev = cur
    return prev
rnd = random.Random(370); out = []
for L in (1, 2, 3, 4, 5):
    bad = 0; n = 0
    for d in rnd.sample(range(0, 80), 6):
        T = table(d, L)
        for _ in range(300 if L < 5 else 60):
            z = rnd.randrange(0, 16 * 9 ** d + 8 ** L); n += 1
            bad += (brute(z, d, L) != T[z % 8 ** L])
    out.append(f'P0.1 L = {L}: residue table vs exact integer brute force, {n} random (z, d): {bad} mismatches')
for L in (2, 3, 4):
    Ts = {d: table(d, L) for d in range(0, 8 ** (L - 1) + 1)}
    diff = sum(1 for x in range(8 ** L) if len({Ts[d][x] for d in Ts}) > 1)
    period = all(Ts[0][x] == Ts[8 ** (L - 1)][x] for x in range(8 ** L))
    out.append(f'P0.1 depth dependence, L = {L}: residues mod 8^{L} whose cost changes with the depth: {diff} of {8**L}; period 8^{L-1} in d holds: {period}')
    x = next(x for x in range(8 ** L) if len({Ts[d][x] for d in Ts}) > 1)
    ds = sorted(Ts, key=lambda d: Ts[d][x])
    out.append(f'   example: x = {x}: cost {Ts[ds[0]][x]} at depth {ds[0]}, cost {Ts[ds[-1]][x]} at depth {ds[-1]}')
# depth-blind floor: min over depths, as an admissible fallback
for L in (3, 4):
    Ts = [table(d, L) for d in range(8 ** (L - 1))]
    blind = [min(T[x] for T in Ts) for x in range(8 ** L)]
    avg_exact = sum(sum(T) for T in Ts) / (len(Ts) * 8 ** L); avg_blind = sum(blind) / 8 ** L
    out.append(f'   L = {L}: mean exact cost {avg_exact:.3f} bits, mean depth-blind floor {avg_blind:.3f} bits')
# negative ghosts
H = S.load_hist('/mnt/project-files/gibbsfreeze340/raw/h_B32_m30.txt'); okg = True
for m in range(2, 61):
    for g, e in ((5, 0), (9, 1)):
        r = 8 ** m - g; y = r; k = 0
        while k < m and y % 8 == TGT[e]: y = (9 * y + OFF[e]) // 8; k += 1
        okg &= (k == m) and bin(r).count('1') == 3 * m - 1
top = all(max(H[m]) == 3 * m - 1 and H[m][3 * m - 1] == 2 for m in range(2, 31))
out.append(f'ghosts -5, -9: residues 8^m - 5, 8^m - 9 run all-L / all-L\' for m steps with weight 3m - 1, m = 2..60: {okg}; '
           f'they are the only 2 words of the top weight 3m - 1 in the full histograms m = 2..30: {top}')
open('/mnt/project-files/frontslice370/raw/CTRL370.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
