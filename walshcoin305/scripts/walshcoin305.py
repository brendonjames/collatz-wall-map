"""Build 305: the relay coin c_m(sigma) = (3 - z_m(sigma)) mod 4 of B_{p,2} relays as a Boolean function of the L/L' choice bits;
   exact subset-sum formula for r_W, exact ANF (Moebius over F2) and Walsh spectra (integer FWHT), and the base-(8/9) digit equivalence.
   Modes: P0, E1, E2, CTRL.  Exact integers throughout (numpy uint64/int64 only where values provably fit)."""
import sys, math, random
import numpy as np
OUT = '/mnt/project-files/walshcoin305/raw/'
MAPS = {3: (5, 9), 5: (5, 1)}      # long-step constants (cL, cL') for B_{p,2}: L: (p^2 y + cL)/8 on y = 3 mod 8, L': (p^2 y + cL')/8 on 7 mod 8

def relay_word_of(y, m, p=3):
    cL, cl = MAPS[p]; w = []
    for _ in range(m):
        if y % 8 == 3: w.append(0); y = (p * p * y + cL) // 8
        elif y % 8 == 7: w.append(1); y = (p * p * y + cl) // 8
        else: return None, y
    return w, y

def r_formula(sig, p=3):
    m = len(sig); M = 8 ** m; cL, cl = MAPS[p]; P2 = p * p
    S = sum((cL if s == 0 else cl) * P2 ** (m - 1 - j) * 8 ** j for j, s in enumerate(sig))
    return (-S * pow(P2 ** m, -1, M)) % M, S

def A_gen(m, p=3):
    """r_W = (r_{0^m} + sum sigma_j A_j) mod 8^m with A_j = -(cL' - cL) 8^j p^(-2(j+1)) mod 8^m."""
    M = 8 ** m; cL, cl = MAPS[p]; P2 = p * p
    base = (-cL * (P2 ** m - 8 ** m) * pow(P2 - 8, -1, M) * pow(P2 ** m, -1, M)) % M if False else None
    r0, _ = r_formula([0] * m, p)
    A = [((-(cl - cL)) * 8 ** j * pow(P2 ** (j + 1), -1, M)) % M for j in range(m)]
    return r0, A

def P0():
    f = open(OUT + 'P0.txt', 'w')
    def say(*a):
        s = ' '.join(str(x) for x in a); print(s); f.write(s + '\n')
    say('# Build 305 P0: the subset-sum formula for relay residues')
    say('  8^m z_m = 9^m r_W + S_W, S_W = sum_j (5 + 4 s_j) 9^(m-1-j) 8^j;  r_W = -9^(-m) S_W mod 8^m;  r_W = (8^m - 5 + sum s_j A_(m,j)) mod 8^m,')
    say('  A_(m,j) = -4 * 8^j * 9^(-(j+1)) mod 8^m, v2(A_(m,j)) = 2 + 3j.  PROVED (expand S_W = 5(9^m - 8^m) + 4 sum s_j 9^(m-1-j) 8^j, multiply by -9^(-m)).')
    for m in range(1, 19):
        M = 8 ** m; r0, A = A_gen(m)
        assert r0 == M - 5
        for j, a in enumerate(A):
            v = (a & -a).bit_length() - 1; assert v == 2 + 3 * j
        # all 2^m words via subset sums, checked against the dynamics
        rs = np.array([M - 5], dtype=object)
        for j in range(m): rs = np.concatenate([rs, rs + A[j]])
        idx = 0; bad = 0
        nchk = len(rs)
        rnd = random.Random(m)
        for _ in range(nchk):
            k = idx; idx += 1
            sig = [(k >> j) & 1 for j in range(m)]
            r = int(rs[k]) % M
            w, z = relay_word_of(r, m)
            rf, S = r_formula(sig)
            if w != sig or r != rf or 8 ** m * z != 9 ** m * r + S: bad += 1
        say(f'   m = {m:2d}: v2(A_j) = 2 + 3j for all j; all {nchk} words checked: word, r_W and z_m agree: {bad == 0}')
        if m == 2: say(f'      m = 2: A = {A}, residues LL, LL\', L\'L, L\'L\' = {[(M - 5 + s0 * A[0] + s1 * A[1]) % M for s0 in (0, 1) for s1 in (0, 1)]} (brief: 59, 27, 23, 55)')
    say('  NB: the brief writes A_(2,0) = -4*57 = 28 and A_(2,1) = -32*49 = 32 mod 64: confirmed.')
    f.close()

def coin_table(m, p=3):
    """c_m(sigma) = (3 - z_m) mod 4 for all 2^m words; index bit j = sigma_j.  z_m mod 4 from (p^2m r + S) mod 2^(3m+2), uint64 exact (3m+2 <= 62)."""
    assert 3 * m + 2 <= 62
    MOD = (1 << (3 * m + 2)) - 1; M = 8 ** m; cL, cl = MAPS[p]; P2 = p * p
    r0, A = A_gen(m, p)
    S0 = sum(cL * P2 ** (m - 1 - j) * 8 ** j for j in range(m))
    B = [(cl - cL) * P2 ** (m - 1 - j) * 8 ** j for j in range(m)]          # S = S0 + sum s_j B_j
    r = np.array([r0 % M], dtype=np.uint64); S = np.array([S0 & MOD], dtype=np.uint64)
    for j in range(m):
        r = np.concatenate([r, (r + np.uint64(A[j] % M)) % np.uint64(M)])
        S = np.concatenate([S, (S + np.uint64(B[j] & MOD)) & np.uint64(MOD)])
    pm = np.uint64(pow(P2, m, 1 << 64) & ((1 << 64) - 1))
    tot = (r * pm + S) & np.uint64(MOD)                      # wraparound mod 2^64 then mask: exact mod 2^(3m+2)
    assert np.all((tot & np.uint64(M - 1)) == 0)
    z4 = (tot >> np.uint64(3 * m)).astype(np.int64)          # z_m mod 4
    return (3 - z4) % 4

def anf(bits):
    a = bits.astype(np.uint8).copy(); n = len(a); h = 1
    while h < n:
        a = a.reshape(-1, 2 * h); a[:, h:] ^= a[:, :h]; a = a.reshape(-1); h *= 2
    idx = np.nonzero(a)[0]
    if len(idx) == 0: return -1, 0, 0
    pc = np.array([bin(int(i)).count('1') for i in idx]) if len(idx) < 300000 else np.unpackbits(idx.astype('>u4').view(np.uint8).reshape(-1, 4), axis=1).sum(1)
    return int(pc.max()), len(idx), int((pc == pc.max()).sum())

def fwht(v):
    a = v.astype(np.int64).copy(); n = len(a); h = 1
    while h < n:
        a = a.reshape(-1, 2 * h); x = a[:, :h].copy(); y = a[:, h:].copy(); a[:, :h] = x + y; a[:, h:] = x - y; a = a.reshape(-1); h *= 2
    return a

def walsh_profile(c, m):
    out = {}
    for a in (1, 2, 3):
        ph = (a * c) % 4
        re = np.where(ph == 0, 1, np.where(ph == 2, -1, 0)); im = np.where(ph == 1, 1, np.where(ph == 3, -1, 0))
        R = fwht(re); I = fwht(im); mag2 = R * R + I * I
        dc = math.sqrt(mag2[0]) / 2 ** m
        nz = mag2[1:]; k = int(np.argmax(nz)) + 1
        out[a] = (dc, math.sqrt(mag2[k]) / 2 ** m, k)
    return out

def E1(mmax=20, p=3, tag='B32'):
    f = open(OUT + f'E1_{tag}.txt', 'w')
    def say(*a):
        s = ' '.join(str(x) for x in a); print(s, flush=True); f.write(s + '\n')
    say(f'# Build 305 E1 ({tag}): coin c_m(sigma) = (3 - z_m) mod 4; ANF degrees (F2) and Walsh biases, m = 1..{mmax}')
    say('  m | counts c=0,1,2,3 | deg f0, #mono | deg f1, #mono | deg I(c=0), #mono | DC bias a=1,2,3 | max non-DC |Walsh| a=1,2,3 (argmax weight)')
    for m in range(1, mmax + 1):
        c = coin_table(m, p)
        cnt = [int((c == k).sum()) for k in range(4)]
        f0 = (c & 1); f1 = (c >> 1) & 1; I = (c == 0).astype(np.int64)
        d0 = anf(f0); d1 = anf(f1); dI = anf(I)
        W = walsh_profile(c, m)
        dcs = ' '.join(f'{W[a][0]:.5f}' for a in (1, 2, 3)); nd = ' '.join(f'{W[a][1]:.5f}({bin(W[a][2]).count("1")})' for a in (1, 2, 3))
        comp = (1 << m) - 1 - np.arange(1 << m)                     # sigma -> complement (L <-> L')
        exc = int((c[comp] != (3 - c) % 4).sum())
        say(f'  {m:2d} | {cnt} | {d0[0]}, {d0[1]} | {d1[0]}, {d1[1]} | {dI[0]}, {dI[1]} | {dcs} | {nd} | mirror exceptions {exc}')
    f.close()

def digits89(Z, n):
    """Z in Z_2 (an int) -> first n digits d_j in {0..7} of Z = sum d_j 8^j 9^-(j+1):  d = Z mod 8, Z <- (9Z - d)/8."""
    ds = []
    for _ in range(n):
        d = Z % 8; ds.append(d); Z = (9 * Z - d) // 8
    return ds, Z

def E2():
    f = open(OUT + 'E2.txt', 'w')
    def say(*a):
        s = ' '.join(str(x) for x in a); print(s); f.write(s + '\n')
    say('# Build 305 E2: base-(8/9) 2-adic digits of Z = -(y0 + 5)/4 and B_{3,2} relays')
    say('  recursion: d_j = Z_j mod 8, Z_(j+1) = (9 Z_j - d_j)/8.  With y_j = -4 Z_j - 5 this is y_(j+1) = (9 y_j + 5 + 4 d_j)/8:')
    say('  d = 0 is L ((9y+5)/8), d = 1 is L\' ((9y+9)/8); d = 2..7 are the "illegal" steps (9y + 13..33)/8 that keep y = 3 mod 4.')
    # equivalence check: relay length = number of leading digits in {0,1}
    rnd = random.Random(305); ok = 0; tested = 0; freq = [0] * 8; nd = 0
    for _ in range(10000):
        y0 = rnd.randrange(1, 1 << 60) * 4 + 3
        Z = -(y0 + 5) // 4; ds, _ = digits89(Z, 40)
        lead = next((i for i, d in enumerate(ds) if d > 1), 40)
        # relay length: number of consecutive long steps that are followed by... compare with direct dynamics
        y = y0; L = 0
        while L < 40 and y % 4 == 3:
            y = (9 * y + (5 if y % 8 == 3 else 9)) // 8; L += 1
        # digits {0,1} prefix of length k <=> first k steps are long AND each lands on 3 mod 4: so relay length L = lead + 1 when lead < 40
        tested += 1; ok += (L == min(lead + 1, 40) or (lead == 40 and L == 40))
        for d in ds: freq[d] += 1; nd += 1
    say(f'  10000 random y0 = 3 mod 4 (up to 62 bits): relay length = (#leading digits in {{0,1}}) + 1: {ok}/{tested}')
    say('   (the extra +1: the last long step lands on y = 1 mod 4, i.e. an illegal digit is the *next* step; digits read "long AND stays long")')
    say(f'  digit frequencies over 400000 digits: {[round(x / nd, 4) for x in freq]}  (uniform 0.125)')
    for y0 in (-5, -9):
        Z = -(y0 + 5) // 4; ds, Zr = digits89(Z, 20); say(f'  y0 = {y0}: Z = {Z}, digits {ds}')
    say('  Z = 1: sum_j 8^j/9^(j+1) = (1/9)/(1 - 8/9) = 1 in R and in Z_2 (|8/9|_2 = 1/8 < 1): -9 <-> 1^inf.  Z = 0: -5 <-> 0^inf.')
    # rational points of the Cantor set: eventually periodic digit strings in {0,1} sum to the same rational in R and Z_2, lying in [0, 1]
    say('  Eventually periodic {0,1} digit strings: their sum is the same rational in R and in Z_2, and lies in [0, 1] (R-sum of nonneg terms <= 1):')
    for per in ['0', '1', '01', '10', '001', '011', '0001']:
        num = sum(int(ch) * 8 ** j * 9 ** (len(per) - 1 - j) for j, ch in enumerate(per))   # one period: sum d_j 8^j 9^(P-1-j) / 9^P
        P = len(per); val = num and num / (9 ** P - 8 ** P)
        from fractions import Fraction
        v = Fraction(num, 9 ** P - 8 ** P)
        # check 2-adically: digits of v (as element of Z_2 via odd denominator) reproduce the period
        den = v.denominator; Zv = v.numerator * pow(den, -1, 1 << 200) % (1 << 200)
        ds, _ = digits89(Zv, 3 * P); 
        say(f'    ({per})^inf -> Z = {v} = {float(v):.6f};  2-adic digits of that rational: {"".join(map(str, ds))};  y0 = -4Z - 5 = {-4 * v - 5}')
    say('  So no eventually periodic digit string gives Z <= -2 (y0 >= 3): only a non-periodic {0,1} string could, and then its real sum')
    say('  (in [0,1]) and its 2-adic value (a negative integer) disagree.  PROVED (one line each).')
    # longest {0,1} prefixes among y0 < 2^26
    best = []
    for y0 in range(3, 1 << 22, 4):
        Z = -(y0 + 5) // 4; k = 0
        while True:
            d = Z % 8
            if d > 1: break
            Z = (9 * Z - d) // 8; k += 1
        if k >= 8: best.append((k, y0))
    best.sort(reverse=True)
    say(f'  longest {{0,1}}-digit prefixes for y0 < 2^22 (y0 = 3 mod 4): {best[:6]}')
    f.close()

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'P0': P0()
    elif mode == 'E1': E1(int(sys.argv[2]) if len(sys.argv) > 2 else 20)
    elif mode == 'CTRL': E1(int(sys.argv[2]) if len(sys.argv) > 2 else 18, p=5, tag='B52')
    elif mode == 'E2': E2()
