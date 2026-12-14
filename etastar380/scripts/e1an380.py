# Build 380 E1 analysis: survival laws of T* and T_cell, the gap Delta = T_cell - T*, independence check, decade slopes
import sys, json, math
txt = open(sys.argv[1]).read().split('\n')
def H(tag):
    for l in txt:
        if l.startswith(tag): return {int(a): int(b) for a, b in (x.split(':') for x in l.split()[1:])}
hs, hc, hg = H('hist_tstar'), H('hist_tcell'), H('hist_gap')
joint = {}
for l in txt:
    if l.startswith('joint'):
        for x in l.split()[1:]:
            ab, c = x.split(':'); a, b = map(int, ab.split(',')); joint[(a, b)] = int(c)
N = sum(hs.values())
def surv(h, t): return sum(v for k, v in h.items() if k > t) / N
print(f"cells: {N}")
print("t | P(T* > t) | P(T_cell > t) | P(T*>t)/(3/4)^t | P(T_cell>t)/(3/4)^t | ratio")
for t in range(0, 61, 4):
    a, b = surv(hs, t), surv(hc, t)
    print(f"{t} | {a:.4e} | {b:.4e} | {a / 0.75 ** t:.4f} | {b / 0.75 ** t:.4f} | {a / b if b else float('nan'):.4f}")
# fitted constants over t = 15..45
def fitc(h):
    xs = [t for t in range(15, 46)]; ys = [math.log(surv(h, t)) - t * math.log(0.75) for t in xs]
    return math.exp(sum(ys) / len(ys))
cs, cc = fitc(hs), fitc(hc)
print(f"\nfitted constants (t = 15..45, slope fixed at 3/4): c_star = {cs:.4f}, c_cell = {cc:.4f}, ratio c_star/c_cell = {cs / cc:.4f}")
# free slope fit
for name, h in (('T*', hs), ('T_cell', hc)):
    xs = list(range(15, 46)); ys = [math.log(surv(h, t)) for t in xs]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    print(f"free fit {name}: decay per step {math.exp(b):.5f} (3/4 = 0.75)")
G = sum(hg.values()); Ed = sum(k * v for k, v in hg.items()) / G
E34 = sum(v * 0.75 ** k for k, v in hg.items()) / G
print(f"\nDelta = T_cell - T*: mean {Ed:.4f}; distribution " + ", ".join(f"{k}: {v / G:.4f}" for k, v in sorted(hg.items()) if v / G > 1e-4))
print(f"independence prediction c_star/c_cell = E[(3/4)^Delta] * (4/3)^0 ... = {E34:.4f}  [P(T*>t) = sum_j P(Delta=j) P(T_cell > t + j)]")
print("\nmean Delta conditioned on T_cell (independence check):")
for lo, hi in ((2, 5), (6, 9), (10, 14), (15, 19), (20, 29), (30, 39), (40, 49), (50, 63)):
    num = sum((b - a) * c for (a, b), c in joint.items() if lo <= b <= hi); den = sum(c for (a, b), c in joint.items() if lo <= b <= hi)
    d2 = sum(c for (a, b), c in joint.items() if lo <= b <= hi and b - a == 2)
    if den: print(f"  T_cell in [{lo},{hi}]: cells {den}, mean Delta {num / den:.3f}, share Delta=2 {d2 / den:.3f}")
if len(sys.argv) > 2:
    lad = json.load(open(sys.argv[2]))
    print("\ndecade ladder:")
    ds = sorted(lad, key=int)
    for d in ds:
        r = lad[d]; print(f"  d={d}: T*_max {r['tstar_max']} at {r['champion']} (its T_cell {r['champ_tcell']}); T_cell_max {r['tcell_max']} at {r['tcell_champ']}; same cell: {r['champion'] == r['tcell_champ']}")
    for key in ('tstar_max', 'tcell_max'):
        xs = [int(d) for d in ds if int(d) >= 6]; ys = [lad[str(d)][key] for d in xs]
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        print(f"  slope of {key} over d = 6..{xs[-1]}: {b:.3f} steps per decade (log(10)/log(4/3) = {math.log(10) / math.log(4 / 3):.3f})")
    gaps = [lad[d]['champ_tcell'] - lad[d]['tstar_max'] for d in ds if int(d) >= 3]
    print(f"  T_cell - T* on the T* champions, d = 3..16: {gaps}, mean {sum(gaps) / len(gaps):.2f}")
# deep-cell Delta law (T_cell >= 10) and the record-lag prediction
dd = {}
for (a, b), c in joint.items():
    if b >= 10: dd[b - a] = dd.get(b - a, 0) + c
D = sum(dd.values())
print("\ndeep cells (T_cell >= 10): Delta law " + ", ".join(f"{k}: {v / D:.4f}" for k, v in sorted(dd.items())))
e34d = sum(v * 0.75 ** k for k, v in dd.items()) / D
print(f"deep mean Delta {sum(k * v for k, v in dd.items()) / D:.4f}; E[(3/4)^Delta | deep] = {e34d:.4f}  vs measured c_star/c_cell (t = 12..28) = "
      f"{sum(surv(hs, t) / surv(hc, t) for t in range(12, 29)) / 17:.4f}")
lag = math.log(1 / e34d) / math.log(4 / 3)
print(f"predicted record lag: log(c_cell/c_star)/log(4/3) = {lag:.2f} steps")
