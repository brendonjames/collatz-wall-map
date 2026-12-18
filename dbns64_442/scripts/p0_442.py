# Build 442 P0: the two-sided (exact gap) floor for one greedy {2,3}-unit step.
# For R with m = floor(log2 R), every unit 2^a 3^b with b <= B = floor(m / alpha) (alpha = log2 3) has a free choice of a >= 0,
# so log2 of the units, mod 1, contains the N = B + 1 points frac(b alpha). If g = largest circular gap of those points,
# then the largest unit u <= R has log2 u >= log2 R - g, so a greedy step removes at least phi(g) = -log2(1 - 2^-g) bits (PROVED).
# The gap of N points comes from the continued fraction of alpha (both convergent sides at once): with
# N = r q_k + q_{k-1} + s (1 <= r <= a_{k+1}, 0 <= s < q_k), the largest gap is delta_{k-1} - (r - 1) delta_k, delta_j = |q_j alpha - p_j|.
# usage: p0_442.py OUT
import sys, json, math
sys.dont_write_bytecode = True
import mpmath as mp
mp.mp.dps = 3000
OUT = sys.argv[1]
out = []
def say(s): out.append(s); print(s, flush=True)
al = mp.log(3, 2)
a = []; x = al; P = [0, 1]; Q = [1, 0]
for i in range(900):
    ai = int(mp.floor(x)); a.append(ai)
    P.append(ai * P[-1] + P[-2]); Q.append(ai * Q[-1] + Q[-2])
    x = 1 / (x - ai)
    if Q[-1] > 10 ** 330: break
p = P[2:]; q = Q[2:]                 # p[k]/q[k] = k-th convergent, k = 0..: q[0] = 1
dl = [abs(q[k] * al - p[k]) for k in range(len(q))]
say(f'{len(a)} partial quotients of log2 3 (3000 digits), q up to 10^{len(str(q[-1])) - 1}: [{a[0]}; {", ".join(map(str, a[1:25]))}, ...]')
exact = all((3 ** q[k] > 2 ** p[k]) == (q[k] * al > p[k]) for k in range(len(q)) if q[k] < 20000)
say(f'convergent sides agree with exact 3^q vs 2^p for q < 20000: {exact}')
def gap_formula(N):
    """largest circular gap of {frac(b alpha): 0 <= b < N}, N >= 2"""
    # find k with q_k + q_{k-1} <= N < q_{k+1} + q_k  (q_{-1} = 0)
    qm = [0] + q
    for k in range(0, len(q) - 1):
        lo = q[k] + qm[k]; hi = q[k + 1] + q[k]
        if lo <= N < hi:
            r = (N - qm[k]) // q[k]
            r = min(r, a[k + 1])
            dkm1 = dl[k - 1] if k >= 1 else mp.mpf(1)    # delta_{-1} = 1 (the whole circle)
            return dkm1 - (r - 1) * dl[k]
    raise ValueError(N)
def gap_brute(N):
    pts = sorted(float((b * al) % 1) for b in range(N))
    g = max(pts[i + 1] - pts[i] for i in range(N - 1))
    return max(g, 1 - pts[-1] + pts[0])
bad = 0
for N in list(range(2, 3001)) + [int(1.7 ** j) for j in range(15, 26)]:
    if abs(float(gap_formula(N)) - gap_brute(N)) > 1e-9: bad += 1
say(f'gap formula vs brute-force sorting on N = 2..3000 and 11 larger N up to {int(1.7 ** 25)}: mismatches {bad}')
def phi(g): return -mp.log(1 - mp.mpf(2) ** (-g), 2)
def floor_bits(m): return phi(gap_formula(int(m / al) + 1)) if m >= 2 else mp.mpf(0)
# 398's Lemma C floor for comparison: f(m) = log2 q_{r*+1} + log2(1/ln 2), r* = max r with 8 p_r q_{r+1} <= m (r >= 1)
def lemmaC(m):
    best = None
    for r in range(1, len(q) - 1):
        if p[r] >= 1 and 8 * p[r] * q[r + 1] <= m: best = r
    return (mp.log(q[best + 1], 2) - mp.log(mp.log(2), 2)) if best is not None else mp.mpf(0)
say('m | N = floor(m/alpha) + 1 points | largest gap g | new floor phi(g) bits/step | phi/log2 m | 398 ladder floor | ratio new/old')
rows = []
for j in list(range(7, 41)) + [50, 64, 80, 100, 128, 160, 200, 256, 320, 400, 512, 640, 800, 999]:
    m = 2 ** j; g = gap_formula(int(m / al) + 1); f = phi(g); old = lemmaC(m)
    rows.append((j, float(f), float(f / j)))
    say(f'2^{j} | ~2^{mp.nstr(mp.log(int(m / al) + 1, 2), 5)} | {mp.nstr(g, 5)} | {mp.nstr(f, 6)} | {mp.nstr(f / j, 4)} | {mp.nstr(old, 5)} | {mp.nstr(f / old, 4) if old > 0 else "-"}')
# exact infimum of phi(g(m))/log2 m over 2^7 <= m < 2^999: g is constant on N-pieces [N_a, N_b); worst m on a piece is the largest one
pieces = []
qm = [0] + q
for k in range(0, len(q) - 1):
    for r in range(1, a[k + 1] + 1):
        Na = r * q[k] + qm[k]; Nb = min((r + 1) * q[k] + qm[k], q[k + 1] + q[k])
        if Na < 2: continue
        mmax = int(mp.ceil(Nb * al)) - 1                  # largest m with floor(m/alpha) + 1 <= Nb - 1
        if mmax < 2 ** 7: continue
        if mmax >= 2 ** 999: break
        g = (dl[k - 1] if k >= 1 else mp.mpf(1)) - (r - 1) * dl[k]
        pieces.append((float(phi(g) / mp.log(mmax, 2)), k, r, float(mp.log(mmax, 2)), float(phi(g))))
    if pieces and pieces[-1][3] > 998: break
mn = min(pieces)
say(f'pieces scanned: {len(pieces)}; infimum of phi(g)/log2 m over 2^7 <= m < 2^999: {mn[0]:.4f} at k = {mn[1]}, r = {mn[2]}, log2 m = {mn[3]:.3f}, floor {mn[4]:.3f} bits (398 ladder: 0.2974)')
for lo in (10, 20, 30, 64, 128, 256, 512):
    sub = [t for t in pieces if t[3] >= lo]
    if sub: m2 = min(sub); say(f'   infimum over 2^{lo} <= m < 2^999: {m2[0]:.4f} (k = {m2[1]}, r = {m2[2]}, log2 m = {m2[3]:.2f}, partial quotient a_(k+1) = {a[m2[1] + 1]})')
# where it loses: N g ~ r (a - r + 1)/a -> the deficit is log2 of the local partial quotient
say('deficit log2 m - phi(g) at the worst m of each piece, max over pieces with log2 m in each band, against log2 of the largest partial quotient in play:')
for lo, hi in ((7, 32), (32, 128), (128, 512), (512, 999)):
    sub = [t for t in pieces if lo <= t[3] < hi]
    dmax = max(t[3] - t[4] for t in sub); arg = max(sub, key=lambda t: t[3] - t[4])
    say(f'   log2 m in [{lo}, {hi}): max deficit {dmax:.3f} bits at k = {arg[1]} (a_(k+1) = {a[arg[1] + 1]}, log2 a = {math.log2(a[arg[1] + 1]):.2f})')
# lethal control: 365's greedy witness steps (R >= 2^64) must all remove >= phi(g(m)); overclaim control: pretending 4N points must fail somewhere
G = json.load(open('/mnt/project-files/projprox365/raw/E1_greedy.json'))
steps = 0; below = 0; worst = None; over = 0
cache = {}
for rec in G:
    n = rec['n']
    if n > 20000: continue
    R = 2 ** n - 1
    for (aa, bb) in rec['terms'][1:]:
        u = 2 ** aa * 3 ** bb
        if R >= 2 ** 64:
            mb = R.bit_length() - 1; rem = R - u
            got = mp.log(R, 2) - mp.log(rem, 2) if rem else mp.inf
            if mb not in cache:
                cache[mb] = (floor_bits(mb), phi(gap_formula(4 * (int(mb / al) + 1))))
            need, fake = cache[mb]; steps += 1
            if got < need: below += 1
            if got < fake: over += 1
            sl = got - need
            if worst is None or sl < worst[0]: worst = (float(sl), n, mb, float(got), float(need))
        R -= u
say(f'lethal control: {steps} greedy steps of 365 witnesses (n <= 20000, R >= 2^64): {below} below the new floor; tightest slack {worst[0]:.3f} bits (n = {worst[1]}, size 2^{worst[2]}, removed {worst[3]:.3f}, floor {worst[4]:.3f})')
say(f'overclaim control (floor computed as if 4N points were available): {over} steps violate it (must be > 0, else the control is toothless)')
json.dump(dict(rows=rows, inf=mn), open(OUT.replace('.txt', '.json'), 'w'))
open(OUT, 'w').write('\n'.join(out) + '\n')
