#!/usr/bin/env python3
"""Build 332 controls for the binge-exit census.  Every number here is from direct integer simulation.
 C1 cycle seeds of B5 / B32 must show dw = 0 binges that the census also contains (ΣΔw over a cycle = 0).
 C2 5x+1 cycles 13 and 17 (binge = run of odd y with (5y+1)/2 odd): per-binge dw, must sum to 0 around each cycle.
 C3 ghost drains: B32 seeds 2^N u - 5 (ghost -5 of L) and 2^N u - 9 (ghost -9 of L'); depth ~ N/3; dw slope.
 C4 the 3x+1 spine 2^m - 1 -> 3^m - 1 (m steps of (3y+1)/2): dw = S2(odd(3^m-1)) - m.
 C5 halving wire 2^k: binge depth 0, never a census node.
 C6 B5,3 long relay (13 mod 16 -> (125y+39)/16, 5 mod 16 -> (125y+47)/16), weight-capped tree by brute digit search.
 C7 Build 292 slow seed 16151 and the 292 drain seeds y0 = 2^(3M) u - 5 on B32."""
import sys, random
sys.set_int_max_str_digits(0)
def S2(n): return bin(n).count('1')
def odd(n):
    while n and n % 2 == 0: n //= 2
    return n
# ---- B32 / B5 machines
def b32_long(y):
    r = y % 8
    return (9*y+5)//8 if r == 3 else (9*y+9)//8 if r == 7 else None
def b5_long(y):
    r = y % 4
    return (5*y+1)//4 if r == 3 else (5*y+3)//4 if r == 1 else None
def binge(y, long, mac):
    m = 0; z = y
    while True:
        n = long(z)
        if n is None: break
        z = n; m += 1
    if mac == 'B32' and z % 2 == 1: z = (3*z+1)//4
    return m, odd(z)
out = []
P = out.append
P("C1 cycle seeds (binge from each odd cycle element): m, y_next, dw")
for mac, long, seeds in (('B5', b5_long, [31, 37, 61, 1]), ('B32', b32_long, [7, 9, 1])):
    for s in seeds:
        m, yn = binge(s, long, mac); P(f"  {mac} y={s:3d} (S2={S2(s)}): depth {m}, y_next {yn}, dw {S2(yn)-S2(s):+d}")
P("  -> every nontrivial cycle passes through a single dw = 0 binge of depth 3 (B5) / 1 (B32); y=1 and B32 y=9 have depth 0 (not census nodes).")
P("")
P("C2 5x+1 cycles: binge = maximal run of odd steps y -> (5y+1)/2 that stay odd; exit halves to odd")
def fx_binge(y):
    m = 0; z = y
    while True:
        z = 5*z + 1; m += 1; z //= 2
        if z % 2 == 0: break
    return m, odd(z)
for c in (13, 17):
    y = c; tot = 0; seq = []
    for _ in range(10):
        m, yn = fx_binge(y); d = S2(yn) - S2(y); tot += d; seq.append(f"{y}->{yn} (m={m}, dw={d:+d})"); y = yn
        if y == c: break
    P(f"  cycle {c}: " + ", ".join(seq) + f"; sum dw = {tot}")
P("  -> the 17-cycle has a +2 binge paid back by a -2 binge: sign of dw per binge is NOT fixed, only the cycle sum is 0.")
P("")
P("C3 ghost drains on B32: y0 = 2^N u - g, u random odd < 2^20, g in {5, 9}; 20 seeds per N")
random.seed(332)
for g in (5, 9):
    for N in (30, 60, 120, 240, 480):
        rows = []
        for _ in range(20):
            u = random.randrange(1, 1 << 20, 2); y0 = (u << N) - g
            m, yn = binge(y0, b32_long, 'B32'); rows.append((m, S2(yn) - S2(y0), S2(y0)))
        mm = sum(r[0] for r in rows)/20; dd = sum(r[1] for r in rows)/20; ww = sum(r[2] for r in rows)/20
        P(f"  g={g} N={N:3d}: mean depth {mm:7.2f} (N/3 = {N/3:6.1f}), mean w_in {ww:6.1f}, mean dw {dd:+8.2f}, dw/depth {dd/mm:+.3f}, max dw {max(r[1] for r in rows):+d}")
P("  -> dw/depth -> log2(9)/2 - 3 = -1.415 (in: 3 ones per step from the -g tail; out: a random-looking 9^m u, half its 3.17m bits): linear weight loss, at m/w_in ~ 1/3.")
P("")
P("C4 3x+1 spine: y = 2^m - 1 runs m steps of (3y+1)/2 to 3^m - 1")
for m in (5, 10, 20, 40, 80, 160, 320, 640):
    y = (1 << m) - 1; z = y; k = 0
    while z % 2 == 1: z = (3*z+1)//2; k += 1
    assert k == m and z == 3**m - 1
    d = S2(odd(z)) - m; P(f"  m={m:4d}: S2(odd(3^m-1)) = {S2(odd(z)):4d}, dw = {d:+5d}, dw/m = {d/m:+.3f}")
P("  -> spine dw/m -> log2(3)/2 - 1 = -0.2075: the cleanest single-binge weight loss there is.")
P("")
P("C5 halving wire y = 2^k: B32 and B5 binge depth from odd part 1:")
for k in (1, 10, 100):
    P(f"  2^{k}: odd part 1, B32 depth {binge(1, b32_long, 'B32')[0]}, B5 depth {binge(1, b5_long, 'B5')[0]} -> B32: never a census node; B5: odd part 1 sits on the trivial cycle {1,2}, a depth-1 dw=0 binge (the root's own L' child)")
P("")
P("C6 B5,3 long relay, weight-capped tree (brute digit search over base 16), exit dw = S2(odd(z_m)) - S2(X)")
def b53_long(y):
    r = y % 16
    return (125*y+39)//16 if r == 13 else (125*y+47)//16 if r == 5 else None
def runs(X, m):
    y = X
    for _ in range(m):
        y = b53_long(y)
        if y is None: return None
    return y
for K in (8, 12, 16, 20):
    fr = [(0, 0, 0)]; nodes = 0; term = 0; neg = 0; mind = 99; deep = 0; maxm = 0
    while fr:
        nf = []
        for m, X, w in fr:
            nodes += 1; y = runs(X, m)
            if m >= 1 and b53_long(y) is None:
                d = S2(odd(y)) - w; term += 1; maxm = max(maxm, m)
                if d <= 0: neg += 1; deep = max(deep, m)
                mind = min(mind, d)
            for b in range(16):
                X2 = X + b * 16**m; w2 = w + S2(b)
                if w2 <= K and runs(X2, m + 1) is not None: nf.append((m + 1, X2, w2))
        fr = nf
    P(f"  K={K:2d}: nodes {nodes:6d}, terminal {term:6d}, max depth {maxm:3d}, frac dw<=0 {neg/term:.4f}, min dw {mind:+d}, deepest dw<=0 depth {deep}")
P("")
P("C7 Build 292 seeds on B32")
m, yn = binge(16151, b32_long, 'B32'); P(f"  slow seed 16151 (S2={S2(16151)}): first binge depth {m}, y_next {yn}, dw {S2(yn)-S2(16151):+d}")
y = 16151; tot = 0; bs = []
for _ in range(40):
    if y == 1 or y in (7, 9): break
    if y % 2 == 0: y = odd(y); continue
    if y % 4 == 1 and b32_long(y) is None: y = odd((3*y+1)//4); continue
    m, yn = binge(y, b32_long, 'B32'); bs.append((m, S2(yn)-S2(y))); y = yn
P(f"  16151 binge sequence (depth, dw) until drop: {bs[:20]}")
print("\n".join(out))
