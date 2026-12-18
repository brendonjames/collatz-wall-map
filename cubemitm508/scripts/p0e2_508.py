# Build 508 P0 (triangular split identity) and E2 (bi-base (9, 8) ends, the 3-adic mirror cube), exact Python integers.
import os, json, random, math
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
RELAYS = {'B32': (5, 9), 'B32P': (5, -7)}
out = {}; Lp = []; Le = []
def p(s, L): L.append(s); print(s)
random.seed(508)
for name, (e3, e7) in RELAYS.items():
    def step(y): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
    def freerun(y, cap=400):
        k = 0
        while k < cap and y % 4 == 3: y = step(y); k += 1
        return k
    # ---------- P0: triangular split ----------
    ok = tot = 0; okv = True
    for K in range(20, 37):
        n = 3*K - 1; M = 1 << n
        D = [(-(e7 - e3) * 8**t * pow(9, -(t + 1), M)) % M for t in range(K - 1)]
        okv &= all(D[t] % (1 << (3*t + 2)) == 0 and (D[t] >> (3*t + 2)) % 2 == 1 for t in range(K - 1))   # 2^(3t+2) || D_t
        for H in range(1, K - 1):
            for _ in range(6):
                eps = [random.getrandbits(1) for _ in range(K - 1)]
                r = (-e3 + sum(D[t] for t in range(K - 1) if eps[t])) % M
                RH = (-e3 + sum(D[t] for t in range(H) if eps[t])) % M
                b = 3*H + 2; Llow = RH % (1 << b); Ulow = RH >> b
                up = (Ulow + sum(D[t] >> b for t in range(H, K - 1) if eps[t])) % (1 << (n - b))
                tot += 1; ok += (r % (1 << b) == Llow) and (r >> b == up) and (n - b == 3*(K - 1 - H))
    p(f'{name}: 2^(3t+2) exactly divides D_t (t < K-1, K = 20..36): {okv};  triangular split r mod 2^(3H+2) = R_H mod 2^(3H+2) and '
      f'floor(r/2^(3H+2)) = (U_low + sum_(t>=H) eps_t D_t/2^(3H+2)) mod 2^(3(K-1-H)): {ok}/{tot}', Lp)
    out[name] = dict(tri=[ok, tot], div=okv)
    # ---------- E2: the bi-base identity and its two ends ----------
    good = tot = 0; ends = True
    for K in range(2, 17):
        n = 3*K - 1; M = 1 << n
        for _ in range(300):
            # random surviving class: walk the forward digit tree
            y0 = None
            for tries in range(50):
                cand = random.randrange(M) | 3
                if freerun(cand, K) >= K: y0 = cand; break
            if y0 is None: continue
            y = y0; w = []
            for t in range(K - 1): w.append(e3 if y % 8 == 3 else e7); y = step(y)
            Cw = sum(w[t] * 9**(K - 2 - t) * 8**t for t in range(K - 1))
            tot += 1; good += (8**(K - 1) * y - 9**(K - 1) * y0 == Cw) and (y % 4 == 3)
            for m in range(1, K):
                last = sum(w[t] * 9**(K - 2 - t) * 8**t for t in range(max(0, K - 1 - m), K - 1))
                first = sum(w[t] * 9**(K - 2 - t) * 8**t for t in range(min(m, K - 1)))
                ends &= (Cw - last) % 9**m == 0 and (Cw - first) % 8**m == 0
    p(f'{name}: 8^(K-1) y_(K-1) - 9^(K-1) y_0 = C_w on {good}/{tot} random K-step survivors (K <= 16); C_w mod 9^m set by the last m letters '
      f'and C_w mod 8^m by the first m letters (all m): {ends}', Le)
    # ---------- E2: backward (3-adic) mirror ----------
    # backward step: y -> (8y - e)/9 when 9 | 8y - e; the predecessor is automatically = -e mod 8 (letter consistent, free)
    def back(y):
        for e in (e3, e7):
            if (8*y - e) % 9 == 0:
                x = (8*y - e) // 9
                return x, e
        return None, None
    autoletter = True; unique = True
    for y in range(-3000, 3000):
        hits = [(8*y - e) // 9 for e in (e3, e7) if (8*y - e) % 9 == 0]
        unique &= len(hits) <= 1
        for x, e in [((8*y - e) // 9, e) for e in (e3, e7) if (8*y - e) % 9 == 0]:
            autoletter &= (x % 8 == (3 if e == e3 else 7)) and step(x) == y
    p(f'{name}: backward step has at most one integer predecessor ({unique}); the predecessor automatically has the right letter mod 8 and is free ({autoletter})', Le)
    # mirror cube G_n = {y mod 9^n with n integer backward steps}: 2^n classes, generators triangular in 3-adic valuation
    mir = {}
    for nn in range(1, 7):
        Q = 9**nn; G = []
        for y in range(Q):
            x = y; ok2 = True
            for _ in range(nn):
                x, e = back(x)
                if x is None: ok2 = False; break
            if ok2: G.append(y)
        # cube law: y_end = 8^(-n) * C'_w mod 9^n, C' linear in letters -> generators
        w0 = 8**nn
        base = sum(e3 * 9**(nn - 1 - t) * 8**t for t in range(nn)) * pow(w0, -1, Q) % Q
        gens = [((e7 - e3) * 9**(nn - 1 - t) * 8**t * pow(w0, -1, Q)) % Q for t in range(nn)]
        cube = sorted({(base + sum(gens[t] for t in range(nn) if mk >> t & 1)) % Q for mk in range(1 << nn)})
        mir[nn] = dict(count=len(G), cube=(cube == sorted(G)), val=[min(v for v in range(nn + 1) if g % 3**(2*v + 1)) for g in gens])
    p(f'{name}: |G_n| = 2^n and G_n == projected cube base + sum eps_t g_t mod 9^n (n <= 6, brute force over all residues mod 9^n): '
      f'{all(mir[q]["count"] == 2**q and mir[q]["cube"] for q in mir)};  generator 9-adic valuations at n = 6 (t = 0..5): {mir[6]["val"]}', Le)
    out[name]['mirror'] = {str(k): v for k, v in mir.items()}
    # ---------- E2: both ends on the same runs; positivity is the only extra constraint ----------
    # For K <= 21: enumerate F_K corners (least reps y0 < 2^(3K-1)), get y_(K-1); m'_K = min y_(K-1); compare with the 2-adic m_K.
    rows = []
    for K in range(4, 18):
        n = 3*K - 1; M = 1 << n
        D = [(-(e7 - e3) * 8**t * pow(9, -(t + 1), M)) % M for t in range(K - 1)]
        # Gray-code corners
        cur = (-e3) % M; vals = [cur]
        for g in range(1, 1 << (K - 1)):
            j = (g & -g).bit_length() - 1
            cur = (cur + D[j]) % M if ((g ^ (g >> 1)) >> j) & 1 else (cur - D[j]) % M
            vals.append(cur)
        ends_ = []
        for y0 in vals:
            if y0 <= 0: continue
            y = y0
            for t in range(K - 1): y = step(y)
            ends_.append((y, y0))
        mK = min(v for v in vals if v > 0); mpK = min(ends_)
        # the 3-adic end: y_(K-1) must lie in G_(K-1) (automatic) -- re-check the minimiser by backward walking
        y = mpK[0]; x = y; okb = True
        for _ in range(K - 1):
            x, e = back(x); okb &= x is not None
        okb &= (x == mpK[1])
        # pair counts below (2^(aK), 2^((a+0.17)K))
        cnt = {}
        for a in (1.6, 1.8, 2.0, 2.2):
            X0 = 2**(a*K); X1 = 2**((a + math.log2(9/8))*K)
            c0 = sum(1 for (yK, y0) in ends_ if y0 < X0); c1 = sum(1 for (yK, y0) in ends_ if yK < X1); c01 = sum(1 for (yK, y0) in ends_ if y0 < X0 and yK < X1)
            cnt[a] = (c0, c1, c01)
        rows.append(dict(K=K, mK=mK, mpK=mpK[0], mpK_y0=mpK[1], same=(mpK[1] == mK), backok=okb,
                         lb=(9/8)**(K - 1) * (mK + 5) - 9, cnt={str(a): v for a, v in cnt.items()}))
        p(f'{name} K={K:2d}: m_K = {mK}  min end y_(K-1) = {mpK[0]} (from y0 = {mpK[1]}, same run as m_K: {mpK[1] == mK}); '
          f'log2 m_K/K = {math.log2(mK)/K:.3f}, log2 m\'_K/K = {math.log2(mpK[0])/K:.3f}; backward walk recovers y0: {okb}; '
          f'pairs (y0<2^aK, yK<2^(a+.17)K, both) a=2.0: {cnt[2.0]}', Le)
    out[name]['ends'] = rows
json.dump(out, open(os.path.join(RAW, 'p0e2.json'), 'w'), indent=1)
open(os.path.join(RAW, 'P0_split.txt'), 'w').write('\n'.join(Lp) + '\n')
open(os.path.join(RAW, 'E2.txt'), 'w').write('\n'.join(Le) + '\n')
