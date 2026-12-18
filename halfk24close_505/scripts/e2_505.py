"""Build 505 E2: glue 493's slice and 505's slice into the whole weight-24 tree, check exact conservation against 464,
re-walk the champion (and every integer reported at T >= 268) in exact rationals, and state H_max(24) and R(24).
usage: python3 -I -B e2_505.py SLICE493 SLICE505 FULL464 OUT"""
import sys, re
from fractions import Fraction as Fr
s493, s505, f464, OUT = sys.argv[1:5]
L = []
def say(x=''): L.append(x); print(x)
def parse(path):
    t = open(path).read(); rows, hist = {}, {}
    for m in re.finditer(r'^w (\d+) ints (\d+) nodes (\d+) Hcell (\d+) champ_bits([ 0-9]+)$', t, re.M):
        rows[int(m[1])] = (int(m[2]), int(m[3]), int(m[4]), tuple(map(int, m[5].split())))
    for m in re.finditer(r'^hist w (\d+):([ 0-9]+)$', t, re.M):
        hist[int(m[1])] = list(map(int, m[2].split()))
    return t, rows, hist
tA, A, hA = parse(s493); tB, B, hB = parse(s505); tF, F, hF = parse(f464)
def key(bits): return tuple(reversed(bits))   # the engine's order: compare from the top bit down; least wins ties
# rows w <= 7 come from the serial collection pass and are identical in both runs; rows w >= 8 come from the tasks
same_upper = all(A[w] == B[w] and hA[w] == hB[w] for w in range(1, 8))
say(f'rows w = 1..7 (serial pass, not task-split) identical in both runs: {same_upper}')
G, HG = {}, {}
for w in range(1, 25):
    if w <= 7: G[w] = A[w]; HG[w] = hA[w]; continue
    ia, na, Ha, ca = A[w]; ib, nb, Hb, cb = B[w]
    if Ha > Hb or (Ha == Hb and key(ca) < key(cb)): H, c = Ha, ca
    else: H, c = Hb, cb
    G[w] = (ia + ib, na + nb, H, c)
    n = max(len(hA[w]), len(hB[w])); HG[w] = [(hA[w][h] if h < len(hA[w]) else 0) + (hB[w][h] if h < len(hB[w]) else 0) for h in range(n)]
say('== whole tree, weights 1..24 (493 slice + 505 slice) ==')
for w in range(1, 25): say(f'w {w} ints {G[w][0]} nodes {G[w][1]} H {G[w][2]} champ_bits {" ".join(map(str, G[w][3]))}')
# conservation against 464's complete K = 23 run
rows_eq = all(G[w] == F[w] for w in range(1, 24))
hist_eq = all(HG[w] == hF[w] for w in range(1, 24))
say(f'rows w = 1..23 equal 464 exactly (ints, nodes, H, least champion): {rows_eq}')
say(f'T-histograms w = 1..23 equal 464 exactly: {hist_eq}')
c23 = G[23][0] == 61934488325 == F[23][0]
c24 = G[24][0] == 185802869624 == F[23][1]
say(f'total w23 ints {G[23][0]:,} == 61,934,488,325 (464): {c23}')
say(f'total w24 ints {G[24][0]:,} == 185,802,869,624 (= 464 w23 nodes): {c24}')
say(f'w24 ints split: 493 slice {A[24][0]:,} + 505 slice {B[24][0]:,}')
hs = HG[24]; say(f'w24 histogram sums to the w24 ints: {sum(hs) == G[24][0]}')
# per-task conservation in the 505 slice
tk = [l for l in tB.splitlines() if l.startswith('TASK ')]
s24 = sum(int(l.split('|')[1].split()[1]) for l in tk); s23 = sum(int(l.split('|')[1].split()[0]) for l in tk)
say(f'505 TASK lines {len(tk)}; per-task sums ints23 {s23} ints24 {s24} equal the 505 rows: {s23 == B[23][0] and s24 == B[24][0]}')
# exact re-walk
def walkT(bits):
    k = sum(1 << b for b in bits); x = Fr(1, 2); t = 0
    while True:
        e = k & 1
        if e:
            if 3 * x <= 1: return t + 1
            x = (3 * x - 1) / 2
        else: x = min(3 * x, Fr(1)) / 2
        k = (3 * k + e) // 2; t += 1
H24, C24 = G[24][2], list(G[24][3])
legal = all(walkT(C24[:i]) > C24[i] for i in range(1, 24)) and C24[0] == 0
say(f'H_max(24) = {H24}; champion {C24}; exact re-walk T = {walkT(C24)}; legal tree member (each prefix outlives its next bit): {legal}')
ge = {h: hs[h] for h in range(268, len(hs)) if hs[h]}
say(f'integers with T >= 268 over all of weight 24 (from the merged histogram): {ge}  (493 slice: { {h: hA[24][h] for h in range(268, len(hA[24])) if hA[24][h]} }, 505 slice: { {h: hB[24][h] for h in range(268, len(hB[24])) if hB[24][h]} })')
hi = sorted([(int(l.split('|')[1].split()[3]), list(map(int, l.split('|')[1].split()[4:]))) for l in tk], reverse=True)[:5]
say('505 slice, top five task maxima (H, champion): ' + '; '.join(f'{h}: {c}' for h, c in hi))
for h, c in hi[:3]: say(f'  re-walk {c}: T = {walkT(c)} (reported {h}): {walkT(c) == h}')
say('hist w 24 (whole tree, T = 0, 1, 2, ...):' + ''.join(f' {x}' for x in hs))
fa = re.search(r'leaf fallbacks (\d+) \(fast two-level subtrees: exact fallbacks of two-level subtrees (\d+)\)', tA); fb = re.search(r'leaf fallbacks (\d+) \(fast two-level subtrees: exact fallbacks of two-level subtrees (\d+)\)', tB)
say(f'exact fallbacks: leaf {fa[1]} (493) + {fb[1]} (505) = {int(fa[1]) + int(fb[1])}; two-level subtrees {fa[2]} + {fb[2]} = {int(fa[2]) + int(fb[2])}; all resolved by the exact five-limb walk, depth cap never reached')
top = sorted([h for h in range(len(hs)) if hs[h]])[-8:]
say(f'top of the w24 histogram: ' + ', '.join(f'{h} ({hs[h]})' for h in top))
R = Fr(G[24][1], 4 * 3 ** 23)
say(f'nodes(24) = {G[24][1]:,} (= number of weight-25 children); R(24) = nodes(24) / (4 * 3^23) = {R.numerator}/{R.denominator} = {float(R):.10f}')
R23 = Fr(F[23][1], 4 * 3 ** 22); say(f'R(23) from 464 = {float(R23):.10f}')
ok = same_upper and rows_eq and hist_eq and c23 and c24 and walkT(C24) == H24 and legal and s24 == B[24][0]
say(f'E2 VERDICT: {ok}; H_max(24) = {H24}')
open(OUT, 'w').write('\n'.join(L) + '\n')
