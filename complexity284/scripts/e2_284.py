"""E2: linear complexity / Hankel rank / subword / LZ profile of W_3(2^n), n = 1..400, with base-5, base-4 and random controls.
E2.3b: direct certification of the annihilator-order floor for small n (complements the E1.2 sieve for large n)."""
import sys, os, random, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common284 import *
import numpy as np

RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
PR = 2147483629  # prime < 2^31

def is_prime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
assert is_prime(PR)

def rank_np(M, p=PR):
    """rank over F_p, numpy int64 (p < 2^31 so products fit)."""
    A = np.array(M, dtype=np.int64) % p
    rows, cols = A.shape; r = 0
    for c in range(cols):
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        piv = r + nz[0]
        if piv != r: A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]), p - 2, p)
        A[r] = (A[r] * inv) % p
        col = A[:, c].copy(); col[r] = 0
        nzr = np.nonzero(col)[0]
        if len(nzr):
            A[nzr] = (A[nzr] - (col[nzr, None] * A[r][None, :]) % p) % p
        r += 1
        if r == rows: break
    return r

def shift_matrix(s, r):
    N = len(s); arr = np.array(s, dtype=np.int64)
    return np.stack([arr[r - i:N - i] for i in range(r + 1)], axis=1)

def ann_order(s, LQ):
    """general annihilator order A_Q = min r with a nonzero Q (deg <= r) killing coefficients r..N-1 of Q f.
    Monotone in r; A_Q <= L_Q (the BM recurrence is one). Certify A_Q = L_Q by full column rank at r = L_Q - 1
    over F_p (rank_Fp <= rank_Q); otherwise scan down with F_p rank (MEASURED lower-bound, flagged)."""
    if LQ == 0: return 0, True
    r = LQ - 1
    if len(s) - r >= r + 1 and rank_np(shift_matrix(s, r)) == r + 1: return LQ, True
    # deficient mod p or matrix too short: walk down
    while r >= 0:
        if len(s) - r >= r + 1 and rank_np(shift_matrix(s, r)) == r + 1: return r + 1, False
        r -= 1
    return 0, False

def profile(s):
    N = len(s)
    LQ, Cq = bm_Q(s); assert check_rec(s, Cq)
    AQ, cert = ann_order(s, LQ)
    LF2 = bm_Fp([x % 2 for x in s], 2)[0]
    LF3 = bm_Fp(s, 3)[0]
    L2ind = bm_Fp([1 if x == 2 else 0 for x in s], 2)[0]
    hr, how = hankel_rank_Q(s)
    hsize = (N - 1) // 2 + 1
    return dict(N=N, LQ=LQ, AQ=AQ, AQcert=cert, LF2=LF2, LF3=LF3, L2ind=L2ind, hank=hr, hsize=hsize,
                p2=subword(s, 2), p3=subword(s, 3), p4=subword(s, 4), lz=lz76(s))

def main():
    t0 = time.time()
    P('=== E2.1 profile of W_b(2^n), n = 1..400 (LSB-first digit strings) ===')
    P('columns: n, N = #digits, L_Q (exact BM over Q), A_Q (general annihilator order), L_F3, L_F2(d mod 2), L_F2(1[d=2]),')
    P('         Hankel rank over Q / size, p_2, p_3, p_4, LZ76 phrases')
    rows = {3: [], 5: [], 4: []}
    rnd = []
    random.seed(284)
    for n in range(1, 401):
        for b in (3, 5, 4):
            s = digits(1 << n, b)
            rows[b].append(dict(n=n, **profile(s)))
        if n % 1 == 0:
            N3 = rows[3][-1]['N']
            rs = [random.randint(0, 2) for _ in range(N3 - 1)] + [random.randint(1, 2)]
            rnd.append(dict(n=n, **profile(rs)))
    for b in (3, 5, 4):
        P(f'--- base {b} ---')
        for r in rows[b]:
            if r['n'] in (1, 2, 3, 5, 8, 10, 20, 50, 100, 150, 200, 250, 300, 350, 400):
                P(f"  n={r['n']:3d} N={r['N']:3d} LQ={r['LQ']:3d} AQ={r['AQ']:3d}{'' if r['AQcert'] else '*'} LF3={r['LF3']:3d} "
                  f"LF2={r['LF2']:3d} L2ind={r['L2ind']:3d} H={r['hank']:3d}/{r['hsize']:3d} p2={r['p2']} p3={r['p3']:2d} p4={r['p4']:2d} LZ={r['lz']}")
    P('--- summary over n = 20..400 ---')
    def summ(rs, name):
        rs = [r for r in rs if r['n'] >= 20]
        devQ = [r['LQ'] - (r['N'] + 1) // 2 for r in rs]
        devA = [r['AQ'] - (r['N'] + 1) // 2 for r in rs]
        dev3 = [r['LF3'] - (r['N'] + 1) // 2 for r in rs]
        dev2 = [r['LF2'] - (r['N'] + 1) // 2 for r in rs]
        hdef = [r['hsize'] - r['hank'] for r in rs]
        P(f'  {name}: L_Q - ceil(N/2) in [{min(devQ)}, {max(devQ)}]; A_Q - ceil(N/2) in [{min(devA)}, {max(devA)}]; '
          f'L_F3 dev [{min(dev3)}, {max(dev3)}]; L_F2 dev [{min(dev2)}, {max(dev2)}]; '
          f'Hankel deficiency in [{min(hdef)}, {max(hdef)}]; p4 min {min(r["p4"] for r in rs)}; '
          f'LZ*log_b(N)/N mean {sum(r["lz"] * math.log(r["N"]) / r["N"] for r in rs) / len(rs):.3f}')
        return dict(devQ=(min(devQ), max(devQ)), devA=(min(devA), max(devA)), hdef=(min(hdef), max(hdef)))
    S = {}
    S[3] = summ(rows[3], 'base 3     '); S[5] = summ(rows[5], 'base 5     '); S['rnd'] = summ(rnd, 'random tern')
    b4 = rows[4]
    P(f'  base 4     : L_Q LSB-first = N for every n (string 0...01 or 0...02): {all(r["LQ"] == r["N"] for r in b4)}; '
      f'A_Q = 1 for every n: {all(r["AQ"] == 1 for r in b4 if r["N"] >= 3)}; Hankel rank <= 1: {all(r["hank"] <= 1 for r in b4)}; '
      f'p_4 = {sorted(set(r["p4"] for r in b4 if r["N"] > 8))}')
    nA = sum(1 for r in rows[3] if not r['AQcert'])
    P(f'  A_Q = L_Q certified (full column rank at L_Q - 1) for {400 - nA} of 400 base-3 strings; uncertified (*): {nA}')
    json.dump(dict(rows={str(k): v for k, v in rows.items()}, rnd=rnd), open(os.path.join(RAW, 'E2_profile.json'), 'w'))
    P(f'time {time.time()-t0:.0f}s')

def direct_floor(R, nmax):
    """E2.3b: for n <= nmax certify A_Q(W_3(2^n)) >= R + 1 by full column rank of the order-R shift matrix over F_p."""
    P(f'=== E2.3b direct floor: A_Q(W_3(2^n)) >= {R+1} for which n <= {nmax}? (rank over F_p is a lower bound for rank over Q) ===')
    bad = []
    for n in range(1, nmax + 1):
        s = trits(1 << n)
        if len(s) - R < R + 1 or rank_np(shift_matrix(s, R)) < R + 1:
            bad.append((n, len(s), bm_Q(s)[0]))
    P(f'  failures (n, N, L_Q): {bad}')
    P(f'  so A_Q(W_3(2^n)) >= {R+1} for every n in ({max(b[0] for b in bad) if bad else 0}, {nmax}]')
    # also C3-restricted floor for small n: only n = 0, 2, 8 are in C3 below 5000
    return bad

if __name__ == '__main__':
    if sys.argv[1] == 'profile':
        main(); dump(os.path.join(RAW, 'E2.txt'))
    else:
        R = int(sys.argv[2]); nmax = int(sys.argv[3])
        direct_floor(R, nmax); dump(os.path.join(RAW, f'E2_3b_R{R}.txt'))
