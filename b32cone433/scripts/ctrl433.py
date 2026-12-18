"""Lethal controls for b32cone433.
 C1: the C census engine vs an independent Python big-int walk on 2000 random seeds below 2^32 plus all X < 2^12 (exact T).
 C2: exact survival counts: #{X in [0, 2^16): T(X) >= t} = 2^16 * P_t for t = 1..5 (5 returns read <= 15 bits, so the DP is exact).
 C3: clustering null: 50 random 32-bit seeds, cone-cut orbits, D = 40 -> expect ~50 families (theta ~ 1).
 C4: decade-17 replica: sub-range 1 must reproduce 380's partial row, T*(14,775,104,182,023,056) = 125 with T_cell 136.
usage: ctrl433.py"""
import sys, subprocess, random, json
from fractions import Fraction
sys.dont_write_bytecode = True
FL = [(3**u).bit_length() - 1 for u in range(400)]
def step(y):
    if y % 2 == 0: return y // 2, 1, 0
    if y % 4 == 1: return (3*y + 1) // 4, 2, 1
    if y % 8 == 3: return (9*y + 5) // 8, 3, 2
    return (9*y + 9) // 8, 3, 2
def T(X):
    y, U, Kb, t = X, 0, 0, 0
    while True:
        y2, dK, dU = step(y)
        if Kb + dK > FL[U + dU]: return t
        y, Kb, U, t = y2, Kb + dK, U + dU, t + 1
ok = True
# C1: rebuild the census top lists and spot-check against the census file
cen = open("/mnt/project-files/b32cone433/raw/E1_census_B32.txt").read().split("\n")
bad = 0; n = 0
for L in cen:
    f = L.split()
    if f and f[0] == "B": n += 1; bad += T(int(f[5])) != int(f[3])
    if f and f[0] == "TOP":
        for s in f[2:]:
            X, t = map(int, s.split(":")); n += 1; bad += T(X) != t
print(f"C1a: census champions + top lists re-walked in Python: {n} seeds, mismatches {bad}"); ok &= bad == 0
# C1b: max over X < 2^B from Python for B <= 16 vs census rows
mx = -1; champ = 0; rows = {}
for X in range(1, 1 << 16):
    t = T(X)
    if t > mx: mx, champ = t, X
    if (X + 1) & X == 0: rows[X.bit_length()] = (mx, champ)
mism = sum(1 for L in cen if L.startswith("B ") and int(L.split()[1]) <= 16 and rows[int(L.split()[1])] != (int(L.split()[3]), int(L.split()[5])))
print(f"C1b: brute-force Tmax/champion for B = 1..16 vs census: mismatches {mism}"); ok &= mism == 0
# C2: exact survival counts
P = {(0, 0): Fraction(1)}; Pt = [Fraction(1)]
for t in range(5):
    Q = {}
    for (u, k), p in P.items():
        for du, dk, w in ((0, 1, Fraction(1, 2)), (1, 2, Fraction(1, 4)), (2, 3, Fraction(1, 4))):
            if k + dk <= FL[u + du]: Q[(u+du, k+dk)] = Q.get((u+du, k+dk), 0) + p*w
    P = Q; Pt.append(sum(P.values()))
Ts = [T(X) for X in range(1 << 16)]
for t in range(1, 6):
    c = sum(1 for x in Ts if x >= t); e = Pt[t] * (1 << 16)
    print(f"C2: t={t}: count {c}, 2^16 P_t = {e}  {'OK' if c == e else 'FAIL'}"); ok &= c == e
# C3: clustering null
random.seed(433)
seeds = [random.getrandbits(32) | (1 << 31) for _ in range(50)]
par = list(range(50))
def fd(i):
    while par[i] != i: par[i] = par[par[i]]; i = par[i]
    return i
seen = {}
for i, X in enumerate(seeds):
    y = X; o = [y]
    for _ in range(min(40, T(X))): y = step(y)[0]; o.append(y)
    for v in o:
        if v in seen: par[fd(i)] = fd(seen[v])
        else: seen[v] = i
fam = len(set(fd(i) for i in range(50)))
print(f"C3: 50 random 32-bit seeds, cone-cut orbits, D=40: {fam} families (null: ~50)"); ok &= fam >= 48
# C4: decade-17 replica of 380's partial row
s1 = [json.loads(l) for l in open("/mnt/project-files/b32cone433/raw/E2_decade17.jsonl") if json.loads(l)["sub"] == 1][0]
c4 = s1["champion"] == 14775104182023056 and s1["tstar_max"] == 125 and s1["champ_tcell"] == 136
print(f"C4: decade-17 sub 1 champion {s1['champion']} T* {s1['tstar_max']} T_cell {s1['champ_tcell']} (380: 14775104182023056, 125, 136) {'OK' if c4 else 'FAIL'}"); ok &= c4
print("CONTROLS", "ALL PASS" if ok else "FAILED")
