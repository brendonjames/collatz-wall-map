"""E1 analysis for b32cone433: reads raw/E1_census_B32.txt and re-walks champions / top-50 seeds exactly in Python ints.
 (a) record curve Tmax(B) against the independent-seed expectation from the exact cone DP tail P_t;
 (b) tape / ring split of each champion: tape returns start while Kb < bitlength(X), ring returns are the rest;
 (c) headroom h = FL[U] - Kb along the walk: minimum, share of returns at h = 0, headroom at the tape/ring switch;
 (d) family clustering of the top-50 lists: two seeds are kin at depth D if their letter-map orbits share a value within D steps.
usage: ana433.py census.txt"""
import sys, math
sys.dont_write_bytecode = True
FL = [(3**u).bit_length() - 1 for u in range(400)]
def step(y):
    if y % 2 == 0: return y // 2, 1, 0
    if y % 4 == 1: return (3*y + 1) // 4, 2, 1
    if y % 8 == 3: return (9*y + 5) // 8, 3, 2
    return (9*y + 9) // 8, 3, 2
def walk(X):
    y, U, Kb, T = X, 0, 0, 0; hs = []; starts = []
    while True:
        y2, dK, dU = step(y)
        if Kb + dK > FL[U + dU]: return T, hs, starts
        starts.append(Kb); y = y2; Kb += dK; U += dU; T += 1; hs.append(FL[U] - Kb)
def orbit(X, D):
    o = [X]; y = X
    for _ in range(D): y = step(y)[0]; o.append(y)
    return o
# --- DP tail P_t (probability a random seed survives t returns), exact rationals not needed: floats fine
def dptail(TM):
    P = {(0, 0): 1.0}; out = [1.0]
    for t in range(TM):
        Q = {}
        for (u, k), p in P.items():
            for du, dk, w in ((0, 1, .5), (1, 2, .25), (2, 3, .25)):
                if k + dk <= FL[u + du]: Q[(u + du, k + dk)] = Q.get((u + du, k + dk), 0) + p * w
        P = Q; out.append(sum(P.values()))
    return out
lines = open(sys.argv[1]).read().split("\n")
rows = []; tops = {}
for L in lines:
    f = L.split()
    if not f: continue
    if f[0] == "B": rows.append((int(f[1]), int(f[3]), int(f[5])))
    elif f[0] == "TOP": tops[int(f[1][3:])] = [tuple(map(int, s.split(":"))) for s in f[2:]]
Pt = dptail(80)
print("(a) record curve: measured Tmax(B) vs independent-seed expectation E_iid = sum_t [1-(1-P_t)^N], N = 2^B - 1")
print(" B  Tmax  E_iid   gap    T* solving N*P_T = 1")
gaps = []
for B, Tm, ch in rows:
    N = 2**B - 1
    E = sum(1 - (1 - Pt[t])**N for t in range(1, 80))
    tsol = max(t for t in range(80) if N * Pt[t] >= 1)
    gaps.append((B, Tm - E)); print(f"{B:2d} {Tm:4d} {E:7.2f} {Tm-E:+6.2f}  {tsol}")
g16 = [g for B, g in gaps if B >= 16]; mg = sum(g16)/len(g16)
print(f"mean gap B=16..32: {mg:+.2f} steps (rows not independent: successive B share champions)")
print("\n(b,c) champions: tape/ring split and headroom")
print(" B  champ        T  tape ring tape/B ring/B  minh  share(h=0)  h@switch")
seen = set(); tp = []; rg = []
for B, Tm, ch in rows:
    if B < 6: continue
    T, hs, st = walk(ch); bl = ch.bit_length()
    tape = sum(1 for s in st if s < bl); ring = T - tape
    hsw = hs[tape - 1] if tape > 0 else None
    z = sum(1 for h in hs if h == 0) / max(T, 1)
    print(f"{B:2d} {ch:11d} {T:3d} {tape:4d} {ring:4d} {tape/B:6.3f} {ring/B:6.3f} {min(hs) if hs else '-':>5} {z:9.3f}  {hsw}")
# pooled over top-50 of the B<=32 list (all have bitlength <= 32)
print("\n(b') pooled over the top-50 of B<=32, per own bitlength:")
for key in sorted(tops):
    tt = rr = tb = 0; zz = 0; nT = 0; hsws = []
    for X, T in tops[key]:
        T2, hs, st = walk(X); assert T2 == T; bl = X.bit_length()
        tape = sum(1 for s in st if s < bl); tt += tape; rr += T - tape; tb += bl
        zz += sum(1 for h in hs if h == 0); nT += T; hsws.append(hs[tape-1] if tape else 0)
    print(f" B<={key}: tape/bit {tt/tb:.3f}  ring/bit {rr/tb:.3f}  total/bit {(tt+rr)/tb:.3f}  share h=0 {zz/nT:.3f}  mean h@switch {sum(hsws)/len(hsws):.2f}")
print(" heuristic asymptote (381): tape 0.369, ring 0.662, total c* = 1.0314 returns per bit")
print("\n(d) families among the top 50 at merge depth D (orbits share a value within D steps each)")
print(" list  D1 D5 D10 D20 D40  largest@D40  theta@D40  predicted shift ln(theta)/ln(1/rho)")
rho = 0.5106658211
for key in sorted(tops):
    seeds = [X for X, T in tops[key]]
    res = []
    for D in (1, 5, 10, 20, 40):
        par = list(range(len(seeds)))
        def fd(i):
            while par[i] != i: par[i] = par[par[i]]; i = par[i]
            return i
        firstseen = {}
        for i, X in enumerate(seeds):
            for v in orbit(X, D):
                if v in firstseen: par[fd(i)] = fd(firstseen[v])
                else: firstseen[v] = i
        roots = [fd(i) for i in range(len(seeds))]
        res.append(len(set(roots)))
    big = max(roots.count(r) for r in set(roots)); th = res[-1] / len(seeds)
    print(f" B<={key:2d} " + " ".join(f"{r:3d}" for r in res) + f"   {big:3d}        {th:.2f}       {math.log(th)/math.log(1/rho):+.2f}")
print("\n(d') same, but each orbit is cut at the seed's own cone exit (kin only while both are still alive in the cone)")
print(" list  D1 D5 D10 D20 D40  largest@D40  theta@D40  predicted shift")
for key in sorted(tops):
    seeds = [X for X, T in tops[key]]; Ts = [T for X, T in tops[key]]
    res = []
    for D in (1, 5, 10, 20, 40):
        par = list(range(len(seeds)))
        def fd(i):
            while par[i] != i: par[i] = par[par[i]]; i = par[i]
            return i
        firstseen = {}
        for i, X in enumerate(seeds):
            for v in orbit(X, min(D, Ts[i])):
                if v in firstseen: par[fd(i)] = fd(firstseen[v])
                else: firstseen[v] = i
        roots = [fd(i) for i in range(len(seeds))]; res.append(len(set(roots)))
    big = max(roots.count(r) for r in set(roots)); th = res[-1] / len(seeds)
    print(f" B<={key:2d} " + " ".join(f"{r:3d}" for r in res) + f"   {big:3d}        {th:.2f}       {math.log(th)/math.log(1/rho):+.2f}")
print("\n(e) where the 0.662 lives: T*(B) from B ln2 = T ln(1/rho) + 1.5 ln T - ln C (C = 1.2256, P0 fit), ring = T* - 0.369 B")
print("      B      T*     T*/B   ring/B")
C = 1.2256
for B in (16, 32, 64, 128, 256, 1024, 4096, 2**14, 2**16, 2**20):
    lo, hi = 0.0, 2.0 * B
    for _ in range(200):
        m = (lo + hi) / 2
        f = m * math.log(1/rho) + 1.5 * math.log(max(m, 1e-9)) - math.log(C) - B * math.log(2)
        lo, hi = (m, hi) if f < 0 else (lo, m)
    print(f" {B:7d} {lo:9.2f} {lo/B:7.4f} {lo/B-0.369070:7.4f}")
print(" limit: T*/B -> ln2/ln(1/rho) =", f"{math.log(2)/math.log(1/rho):.6f}", " ring/B ->", f"{math.log(2)/math.log(1/rho)-0.369070:.6f}")
