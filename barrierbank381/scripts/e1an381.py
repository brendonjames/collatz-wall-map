# Build 381 E1 analysis of the cone census: records vs the zero-parameter curve, banked height of champions, E[R | H_B]
import sys, json, math
L3 = math.log2(3); DRIFT = 1 - L3 / 2   # 0.20752 bits per blank-tape step (mean descent)
rows = {}; joint = {}; hist = {}
for line in open(sys.argv[1]):
    f = line.split()
    if not f: continue
    if f[0] == 'B': rows[int(f[1])] = dict(seeds=int(f[3]), Rmax=int(f[5]), champ=int(f[7]), U=int(f[9]), meanR=float(f[11]))
    if f[0] == 'JOINT':
        joint[int(f[1])] = [tuple(map(int, x.split(':'))) for x in f[2:]]
    if f[0] == 'HIST':
        hist[int(f[1])] = {int(a): int(b) for a, b in (x.split(':') for x in f[2:])}
pred = json.load(open(sys.argv[2]))
NT = [int(x) for x in json.load(open(sys.argv[3]))]
print("B | seeds | N_B/2 (exact cone words) | R_max | life L = B + R_max | predicted E[max life] | L - pred | R_max/B | champion | U_B | banked H_B (bits) | H_B/drift | mean R")
gaps = []
for B in sorted(rows):
    r = rows[B]; L = B + r['Rmax']; Lp = pred[str(B)][1]; HB = r['U'] * L3 - B
    if B >= 16: gaps.append(L - Lp)
    print(f"{B} | {r['seeds']:,} | {NT[B] // 2:,} | {r['Rmax']} | {L} | {Lp:.1f} | {L - Lp:+.1f} | {r['Rmax'] / B:.2f} | {r['champ']} | {r['U']} | {HB:.2f} | {HB / DRIFT:.1f} | {r['meanR']:.2f}")
print(f"\nmean (measured - predicted) life, B = 16..{max(rows)}: {sum(gaps) / len(gaps):+.1f} steps; sd {(sum((g - sum(gaps) / len(gaps)) ** 2 for g in gaps) / len(gaps)) ** 0.5:.1f}")
print("\nE[R | H_B] against H_B / 0.2075 (typical seeds), B = 30 and 38:")
for B in (30, 38):
    if B not in joint: continue
    print(f"  B={B}: U_B | H_B | seeds | mean R | H_B/drift | max R")
    for (u, c, s, mx) in joint[B]:
        HB = u * L3 - B
        if c >= 50: print(f"     {u} | {HB:.2f} | {c:,} | {s / c:.2f} | {HB / DRIFT:.2f} | {mx}")
    tot = sum(c for (u, c, s, mx) in joint[B]); mH = sum((u * L3 - B) * c for (u, c, s, mx) in joint[B]) / tot
    print(f"     mean banked height over all seeds at B={B}: {mH:.2f} bits")
# where do champions sit in the height distribution
print("\nchampion's banked height vs the seed population (percentile):")
for B in sorted(rows):
    if B < 20: continue
    u0 = rows[B]['U']; tot = sum(c for (u, c, s, mx) in joint[B]); below = sum(c for (u, c, s, mx) in joint[B] if u < u0)
    best_by_u = max(joint[B], key=lambda z: z[3])
    print(f"  B={B}: champion U_B={u0} (H_B {u0 * L3 - B:.1f}), percentile {below / tot:.3f}; tallest U_B present {max(u for u, *_ in joint[B])} (H_B {max(u for u, *_ in joint[B]) * L3 - B:.1f})")
