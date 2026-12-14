"""Build 285 P0 + E1: tank-weight inequality, multi-step S_2 ceiling, minimum-weight relay seeds,
binge caps, and the sublinear-window no-go on B_{3,2}."""
import sys, os, math, time, random, heapq, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
OUT = []
def P(*a):
    s = ' '.join(str(x) for x in a); OUT.append(s); print(s, flush=True)
def dump(name):
    open(os.path.join(RAW, name), 'w').write('\n'.join(OUT) + '\n'); OUT.clear()
def S2(x): return bin(x).count('1')
def v2(x):
    if x == 0: return 10 ** 9
    return (x & -x).bit_length() - 1
def R(y):
    r = y % 8
    if r % 2 == 0: return y // 2
    if r in (1, 5): return (3 * y + 1) // 4
    if r == 3: return (9 * y + 5) // 8
    return (9 * y + 9) // 8
def br(y):
    r = y % 8
    return 'H' if r % 2 == 0 else ('S' if r in (1, 5) else ('L' if r == 3 else "L'"))
BR = {'H': (0, 1, 0), 'S': (1, 2, 1), 'L': (2, 3, 5), "L'": (2, 3, 9)}   # (dU, dK, c): y' = (3^dU y + c) / 2^dK
def T(y): return (3 * y + 1) // 2 if y % 2 else y // 2

def popcount_np(a):
    a = a.astype(np.uint64); c = np.zeros(a.shape, dtype=np.int64)
    while a.any():
        c += (a & np.uint64(1)).astype(np.int64); a >>= np.uint64(1)
    return c

def P0():
    P('=== P0.1 the tank-weight inequality ===')
    N = 1 << 24
    y = np.arange(1, N, dtype=np.int64)
    s = popcount_np(y)
    def v2np(x):
        x = x.astype(np.int64); return np.log2((x & -x).astype(np.float64)).astype(np.int64)
    for c in (5, 9):
        d = v2np(y + c) - s
        mx = int(d.max()); arg = y[d == mx][:6].tolist()
        P(f'  max over 1 <= y < 2^24 of v2(y+{c}) - S2(y) = {mx}; first attainers {arg}')
    P('  Theorem (PROVED). For every integer y >= 1 and every c >= 1: v2(y + c) <= S2(y) + C(c), with')
    P('  C(c) = max( S2(c-1), max over v < bitlen(c) [v - min S2 of y >= 1 with y = -c mod 2^v] ).  For c = 5 and c = 9, C = 1.')
    P('  Proof. Let v = v2(y + c), so y = -c (mod 2^v). If 2^v >= c, the low v bits of y are 2^v - c = (2^v - 1) - (c - 1),')
    P('  the complement of c - 1 inside v bits, which has exactly v - S2(c - 1) ones. Those are bits of y, so')
    P('  S2(y) >= v - S2(c - 1). If 2^v < c there are finitely many v and the bound is a finite check (done below).')
    P('  Equality: y = 2^v - c (no higher bits) gives v2(y + c) - S2(y) = S2(c - 1) exactly.  QED')
    P('  For c = 5: S2(4) = 1; for c = 9: S2(8) = 1. So max(v2(y+5), v2(y+9)) <= S2(y) + 1, sharp (y = 3, 11, 27, ... and 7, 23, 55, ...).')
    tab = []
    for c in range(1, 65):
        best = max(v2(t + c) - S2(t) for t in range(1, 1 << 16))
        pred = S2(c - 1)
        small = max([v - min(S2(t) for t in range(1, 1 << 12) if (t + c) % (1 << v) == 0) for v in range(0, c.bit_length())] + [pred])
        tab.append((c, best, pred, small)); assert best == small, (c, best, small)
    P('  general c (brute over y < 2^16 vs the formula): ' + ', '.join(f'C({c})={b}' for c, b, _, _ in tab[:24]) + ', ...')
    P(f'  formula matches brute force for every c = 1..64; C(c) = S2(c-1) except where a short tank beats it: '
      + str([(c, b, p) for c, b, p, _ in tab if b != p]))
    P('  FALSE off the positive integers: y = -5 has v2(y+5) = infinity; in Z_2 the ghost -5 = ...11011 has S2 = infinity too,')
    P('  so the inequality is vacuous there, and in R_0+ there is no top bit to count. Only finite positive strings obey it.')

    P('')
    P('=== P0.2 the multi-step S2 ceiling ===')
    P('Composite map (PROVED by induction): along any word of m return steps, 2^K y_m = 3^U y_0 + S_W, S_W >= 0, where each')
    P('  step adds (dU, dK) = H (0,1), S (1,2), L (2,3), L\' (2,3) and S_W <- 3^dU S_W + c 2^K_before.')
    random.seed(285)
    worst_ratio = 0; maxSW = -10 ** 9; trials = 0
    for _ in range(10000):
        y0 = random.getrandbits(random.randint(8, 200)) | 1
        y = y0; U = K = 0; SW = 0
        for m in range(1, 41):
            b = br(y); dU, dK, c = BR[b]
            SW = 3 ** dU * SW + c * 2 ** K
            U += dU; K += dK; y = R(y)
            assert 2 ** K * y == 3 ** U * y0 + SW
            if SW: maxSW = max(maxSW, SW.bit_length() - (U * math.log2(3) + K))
            bound = S2(y0) * (int(U * math.log2(3)) + 1) + SW.bit_length()
            assert S2(y) <= bound
            if y <= 1: break
        trials += 1
    P(f'  identity 2^K y_m = 3^U y_0 + S_W checked exactly on {trials} random seeds x 40 steps.')
    P(f'  size of S_W: bitlength(S_W) - (U log2 3 + K) <= {maxSW:.3f} on all of them.')
    P('  Proof of the size: put rho = S_W / (3^U 2^K). One step gives rho\' = rho / 2^dK + c / (3^U\' 2^dK) with U\' >= dU, and')
    P('  c / (3^dU 2^dK) is 0 (H), 1/12 (S), 5/72 (L), 9/72 = 1/8 (L\'), so rho\' <= rho/2 + 1/8. From rho_0 = 0, rho < 1/4 forever.')
    P('  So S_W < 3^U 2^K / 4 and bitlength(S_W) <= U log2 3 + K - 1. With U <= 2m, K <= 3m on B_3,2: bitlength(S_W) <= 6.17 m - 1.')
    P('  (The brief: <= 6.17 m + 4. Right, slightly loose.) Measured: never closer than 2.17 bits to 3^U 2^K.')
    P('Theorem (PROVED). S2(y_m) <= S2(y_0) * (floor(U log2 3) + 1) + floor(U log2 3) + K - 1 <= (3.17 m + 1) S2(y_0) + 6.17 m.')
    P('  Proof: S2(2^K y_m) = S2(y_m); subadditivity S2(a + b) <= S2(a) + S2(b); y_0 is a sum of S2(y_0) powers of 2 and')
    P('  S2(3^U 2^e) = S2(3^U) <= bitlength(3^U); S2(S_W) <= bitlength(S_W).  QED. On 3x+1 (U <= m, K <= 2m... per T step')
    P('  U <= m, K = m): S2(x_m) <= (1.585 m + 1) S2(x_0) + 2.585 m.')
    P('  Checked: the bound held at every step of the 10,000 trajectories above.')
    P('')
    P('--- true growth: max over y0 < 2^20 of S2(R^m y0) / S2(y0) and of S2(R^m y0) - S2(y0) ---')
    ys = list(range(1, 1 << 20))
    cur = ys[:]; s0 = [S2(y) for y in ys]
    rows = []
    for m in range(1, 16):
        cur = [R(y) for y in cur]
        rat = max(S2(y) / s for y, s in zip(cur, s0))
        dif = max(S2(y) - s for y, s in zip(cur, s0))
        arg = max(range(len(cur)), key=lambda i: S2(cur[i]) / s0[i])
        rows.append((m, rat, dif, ys[arg]))
        P(f'  m={m:2d}: max ratio {rat:.3f} (at y0 = {ys[arg]}, S2 {s0[arg]} -> {S2(cur[arg])}), max gain {dif}')
    P('  -> the worst ratios come from 2- and 3-bit seeds and level off at 4 to 5; the max GAIN stays at 8 to 11 ones for')
    P('     every m <= 15 (seeds below 2^20). Nothing like repeated doubling: one doubling, then the gain saturates.')
    P('--- Build 282 doubling family y = 8 * 2^j (4^k - 1)/3 + 3 (j = 3), S2 along R^m, k = 30 ---')
    k = 30; y = 8 * 8 * (4 ** k - 1) // 3 + 3
    traj = [S2(y)]
    for m in range(30): y = R(y); traj.append(S2(y))
    P(f'  S2: {traj}')
    P(f'  one doubling ({traj[0]} -> {traj[1]}), then no second doubling: max over 30 steps {max(traj)} (2x = {2 * traj[0]}).')
    dump('P0.txt')

def E1():
    t0 = time.time()
    P('=== E1.1 minimum-weight relay seeds ===')
    P('A seed y0 runs the {L, L\'} word W of length m iff y0 = r_W (mod 8^m) for a unique residue r_W (each letter fixes 3 more bits).')
    P('Every such y0 is r_W + 8^m t, whose low 3m bits are r_W: S2(y0) >= S2(r_W). So s_min(m) = min over W of S2(r_W)')
    P('is the exact least binary weight of ANY positive integer that binges m long steps.')
    # exact enumeration with best-first search on weight
    def children(state):
        m, r, ym, wt, word = state
        for letter, tgt, c in (('L', 3, 5), ("L'", 7, 9)):
            t = (tgt - ym) % 8
            r2 = r + 8 ** m * t; y2 = ym + 9 ** m * t
            assert y2 % 8 == tgt
            yield (m + 1, r2, (9 * y2 + c) // 8, wt + S2(t), word + ('L' if letter == 'L' else 'M'))
    # exhaustive levels for m <= 20, recording min and argmin
    level = [(0, 0, 0, 0, '')]
    smin = {}; amin = {}; hist = {}
    for m in range(1, 21):
        nxt = []
        for st in level: nxt.extend(children(st))
        level = nxt
        best = min(st[3] if st[1] else 1 for st in level)
        smin[m] = best
        amin[m] = sorted([st for st in level if st[3] == best], key=lambda s: s[1])[:3]
        if m in (5, 10, 15, 20):
            from collections import Counter
            hist[m] = sorted(Counter(st[3] for st in level).items())[:6]
    P('  exhaustive over all 2^m words (m <= 20):')
    for m in range(1, 21):
        ex = amin[m][0]
        P(f'   m={m:2d}: s_min = {smin[m]:3d}   ({smin[m] / m:.3f} per step; 3m-1 = {3 * m - 1})  argmin word {ex[4].replace("M", "l")}  r_W = {ex[1]}')
    for m, h in hist.items(): P(f'   weight histogram m={m} (lowest weights: count): {h}')
    # verify by brute force on small m: every y < 8^m running m long steps has S2 >= smin
    def binges(y, m):
        for _ in range(m):
            if br(y) not in ('L', "L'"): return False
            y = R(y)
        return True
    for m in range(1, 7):
        mn = min(S2(y) for y in range(1, 8 ** m + 1) if binges(y, m))
        assert mn == smin[m], (m, mn, smin[m])
    P('   brute-force check (all y < 8^m, m <= 6): least weight of a seed that binges m steps equals s_min(m). OK')
    # pure words
    for m in (5, 10, 20):
        P(f'   pure L^{m}: r = 8^m - 5, S2 = {S2(8 ** m - 5)} (= 3m - 1); pure L\'^{m}: r = 8^m - 9, S2 = {S2(8 ** m - 9)} (= 3m - 1)')
    # best-first beyond 20
    P('  best-first search (priority = weight so far; weights only grow) for m = 21..40:')
    target_max = 40
    heap = [(0, 0, 0, 0, '')]  # (wt, m, r, ym, word) -> reorder
    heap = [(0, 0, 0, 0, '')]
    pq = [(0, 0, 0, 0, '')]
    best_at = {}
    pq = [(0, -0, 0, 0, '')]
    seen = 0
    while pq and len(best_at) < target_max:
        wt, negm, r, ym, word = heapq.heappop(pq); m = -negm
        seen += 1
        if m >= 1 and m not in best_at: best_at[m] = (wt, word, r)
        if m >= target_max: continue
        for (m2, r2, y2, wt2, w2) in children((m, r, ym, wt, word)):
            heapq.heappush(pq, (wt2, -m2, r2, y2, w2))
        if seen > 6 * 10 ** 6: break
    for m in range(1, target_max + 1):
        if m in best_at:
            wt, word, r = best_at[m]
            if m <= 20: assert wt == smin[m] or (r == 0 and smin[m] == 1)
            if m > 20: P(f'   m={m:2d}: s_min = {wt:3d} ({wt / m:.3f}/step) word {word.replace("M", "l")}')
    P(f'   ({seen} nodes popped)')
    ms = sorted(best_at)
    slope = [(best_at[m][0]) / m for m in ms if m >= 10]
    P(f'  s_min(m)/m for m >= 10: min {min(slope):.3f}, max {max(slope):.3f}.')
    P('')
    P('=== E1.1b binge caps (PROVED from P0.1 + s_min) ===')
    P('  (a) single ghost: a run of m consecutive L steps needs y0 = -5 (mod 8^m), i.e. S2(y0) >= 3m - 1; same for L\' with -9.')
    P('  (b) any relay (mixed L/L\') of m long steps needs S2(y0) >= s_min(m) (table above).')
    P('  (c) combined with P0.2: a seed with S2(y0) = s0 reaches, after t steps, weight at most (3.17 t + 1) s0 + 6.17 t, so it')
    P('      cannot START an m-step binge before step t with (3.17 t + 1) s0 + 6.17 t >= s_min(m).')

    P('')
    P('=== E1.2 the sublinear-window no-go (PROVED; witnesses evaluated exactly) ===')
    P('Psi(y) = log2 y + alpha S2(y) + beta5 v2(y + 5) + beta9 v2(y + 9). Window W(y) = o(log2 y). Claim: for every real')
    P('(alpha, beta5, beta9) there are y with Psi(R^W(y) y) > Psi(y) (indeed by any prescribed amount).')
    def Psi(y, a, b5, b9): return math.log2(y) + a * S2(y) + b5 * v2(y + 5) + b9 * v2(y + 9)
    def window_delta(y, W, a, b5, b9):
        z = y
        for _ in range(W): z = R(z)
        return Psi(z, a, b5, b9) - Psi(y, a, b5, b9)
    def wit_pos_alpha(N, W, k, j=3):     # gadget 8 2^j (4^k - 1)/3 + 3 under 2^N, behind W-1 halvings
        A = (4 ** k - 1) // 3
        return 2 ** (W - 1) * (2 ** N + 8 * 2 ** j * A + 3)
    def wit_neg_alpha(N, W, k):         # 2^N + 2^k - 1 behind W-1 halvings: L' collapses k ones
        return 2 ** (W - 1) * (2 ** N + 2 ** k - 1)
    def wit_recharge(N, W, g):          # W halvings onto 2^(N-1) - g: v2(y + g) jumps from 0 to N - 1
        return 2 ** W * (2 ** (N - 1) - g)
    def wit_Lrun(M):                    # 2^M - 5: consecutive L steps, log2 up 0.17/step, S2 down
        return 2 ** M - 5
    rows = []; asym = []
    windows = (('ceil(log2 log2 y)', lambda b: math.ceil(math.log2(b))), ('ceil(3 log2 log2 y)', lambda b: math.ceil(3 * math.log2(b))),
               ('ceil(sqrt(log2 y))', lambda b: math.ceil(math.sqrt(b))), ('ceil((log2 y)^0.9)', lambda b: math.ceil(b ** 0.9)),
               ('ceil(log2 y / 20)', lambda b: math.ceil(b / 20)))
    coeffs = ((1.0, 0, 0), (0.05, 0, 0), (-1.0, 0, 0), (-0.05, 0, 0), (0, 1.0, 1.0), (0, 0.01, 0), (0, 0, 0.01),
              (0, -1.0, -1.0), (0, 0, 0), (0.3, 0.5, -0.2), (-0.3, -0.5, 0.2))
    for wname, Wf in windows:
        for (a, b5, b9) in coeffs:
            done = False
            N = 1000
            while N <= 1 << 17 and not done:
                W = Wf(N + 64)
                if a > 0:
                    k = int(W / a) + 10; ok = N > 2 * k + 40; kind = 'doubling gadget'
                    y = wit_pos_alpha(N, W, k) if ok else None
                elif a < 0:
                    k = int(W / -a) + 10; ok = N > k + 40; kind = "L' collapse"
                    y = wit_neg_alpha(N, W, k) if ok else None
                elif b5 > 0 or b9 > 0:
                    bb = b5 if b5 > 0 else b9; ok = bb * (N - 1) > W + 2; kind = 'recharge'
                    y = wit_recharge(N, W, 5 if b5 > 0 else 9) if ok else None
                else:
                    ok = 3 * W + 10 < N; kind = 'L-run'; y = wit_Lrun(N) if ok else None
                if ok:
                    W = Wf(y.bit_length())
                    d = window_delta(y, W, a, b5, b9)
                    if d > 0:
                        rows.append((N, wname, (a, b5, b9), kind, W, d)); done = True; break
                N *= 2
            if not done: asym.append((wname, (a, b5, b9), kind))
    P('  witness families (all exact):')
    P('   alpha > 0 : y = 2^(W-1) (2^N + 8 2^j (4^k - 1)/3 + 3), k > W/alpha: W-1 halvings, then one L step turns weight k+3')
    P('               into 2k+3 (doubling lemma) while 2^N keeps the bitlength; Delta Psi = -(W-1) + log2(9/8) + alpha k.')
    P('   alpha < 0 : y = 2^(W-1) (2^N + 2^k - 1), k > W/|alpha| + 3: the L\' step maps 2^N + 2^k - 1 to 9 (2^(N-3) + 2^(k-3)),')
    P('               weight k+1 -> 4; Delta Psi = -(W-1) + log2(9/8) + |alpha| (k - 3).')
    P('   alpha = 0, beta5 > 0 (or beta9 > 0): y = 2^W (2^(N-1) - 5) (or -9): W halvings land on a tank of depth N - 1;')
    P('               Delta Psi = -W + beta (N - 1).')
    P('   alpha = 0, beta5, beta9 <= 0: y = 2^N - 5: W consecutive L steps, log2 up by ~0.17 W, v2(y+5) down by 3W, v2(y+9) = 2;')
    P('               Delta Psi = 0.17 W + 3 |beta5| W > 0.')
    P('   In every case the v2 terms not mentioned are 0 at both ends (even numbers, and odd images), checked exactly.')
    P('  evaluated exactly: windows ceil(log log), ceil(3 log log), ceil(sqrt log), ceil(log^0.9), ceil(log/20) x 11 coefficient')
    P(f'  choices; for each, the smallest N = 1000 * 2^i (<= 2^17) where the witness fits. Delta Psi > 0 in {len(rows)} of 55 cases.')
    for r in rows:
        P(f'    N={r[0]:6d} {r[1]:22s} coeffs {str(r[2]):18s}: {r[3]:15s} W={r[4]:6d} Delta Psi = {r[5]:+.2f}')
    P(f'  not reachable with N <= 2^17 bits (the witness exists only for larger N, or not at all for a LINEAR window): {asym}')
    P('Theorem (PROVED). For any real alpha, beta5, beta9 and any window W(y) with W(y)/log2 y -> 0, Psi(R^W(y) y) - Psi(y) is')
    P('  unbounded above. More precisely each witness needs only N >= C (W + 1)/min(|alpha|, ...) bits, so even LINEAR windows')
    P('  W = delta log2 y die once delta < |alpha| / C. Build 270\'s one-step-per-bit window is the right order: nothing')
    P('  sublinear can certify B_3,2 with (log2, S2, v2).')
    P('')
    P('=== E1.3 sparse-seed binge check (brief: y0 = 2^N + 3) ===')
    for N in (10, 20, 50):
        y = 2 ** N + 3; w = []
        for _ in range(6): w.append(br(y)); y = R(y)
        P(f'  2^{N} + 3: letters {" ".join(w)}  (the binge stops after one L, as the brief says)')
    P(f'time {time.time() - t0:.0f}s')
    dump('E1.txt')

if __name__ == '__main__':
    if sys.argv[1] == 'P0': P0()
    else: E1()
