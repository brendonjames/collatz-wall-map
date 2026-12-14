"""Build 326 E2: the pair structure of Z_pinned(2) at a given alpha.
W[A, B] = e(alpha (A^-1 B - 2^-1 3^k A^-2 B0^2) / N),  A in P_k = {1 <= A < 3^k, 3 does not divide A},  B = B0 + 3^(k-1) B1 in D_(2k-1).
S = W^H W (the pair sums S(B,B') = sum_A conj(W[A,B]) W[A,B']),  Z2 = sum_{B,B'} S = sum_A |sum_B W[A,B]|^2.
Reports: Z2 / 12^k;  the B0-diagonal block (B0 = B0') / 12^k (PROVED = 1/6);  the full diagonal B = B' / 12^k (= 1/3);
         sum over pairs of |S(B,B')| / 12^k (the ceiling of any pair-by-pair bound) and its growth;  rms |S| / 3^(k/2) off the diagonal;
         the shell table j = v3(B - B') for B0 != B0': number of pairs, rms |S|, max |S|.
usage: python3 -I gram326.py k alpha [alpha ...]"""
import sys, itertools, json
import numpy as np
def run(k, al):
    N = 3 ** (2 * k - 1); inv2 = pow(2, -1, N)
    Ps = [A for A in range(1, 3 ** k) if A % 3]
    D = lambda m: [sum(e * 3 ** i for i, e in enumerate(b)) for b in itertools.product((0, 1), repeat=m)]
    B0s, B1s = D(k - 1), D(k)
    Bs = [(b0, b1, b0 + 3 ** (k - 1) * b1) for b1 in B1s for b0 in B0s]
    Ainv = np.array([pow(A, -1, N) for A in Ps], dtype=object)
    ph = np.zeros((len(Ps), len(Bs)), dtype=np.int64)
    for j, (b0, b1, B) in enumerate(Bs):
        col = [(al * (ai * B - inv2 * 3 ** k * ai * ai * b0 * b0)) % N for ai in Ainv]
        ph[:, j] = np.array(col, dtype=np.int64)
    W = np.exp(2j * np.pi * ph / N)
    S = W.conj().T @ W
    Z2 = S.sum().real
    b0 = np.array([b[0] for b in Bs]); Bv = np.array([b[2] for b in Bs])
    same0 = b0[:, None] == b0[None, :]
    blk = S[same0].sum().real
    diag = np.trace(S).real
    off = ~np.eye(len(Bs), dtype=bool)
    sabs = np.abs(S)[off].sum()
    rms = np.sqrt((np.abs(S)[off] ** 2).mean())
    shells = {}
    dif = np.abs(Bv[:, None] - Bv[None, :])
    m = off & ~same0
    vals = np.abs(S)[m]; dd = dif[m]
    v3 = np.zeros(len(dd), dtype=int); x = dd.copy()
    while True:
        sel = (x % 3 == 0) & (x > 0)
        if not sel.any(): break
        v3[sel] += 1; x[sel] //= 3
    for j in sorted(set(v3.tolist())):
        s = vals[v3 == j]
        shells[j] = (len(s), float(np.sqrt((s ** 2).mean())), float(s.max()))
    return dict(k=k, alpha=al, Z2_12=Z2 / 12 ** k, block_B0_12=blk / 12 ** k, diag_12=diag / 12 ** k,
                pairsum_12=sabs / 12 ** k, pairsum=sabs, rms_off_over_sqrt3k=rms / 3 ** (k / 2), nP=len(Ps), shells=shells)
if __name__ == '__main__':
    k = int(sys.argv[1])
    for al in map(int, sys.argv[2:]):
        r = run(k, al)
        print(json.dumps(r))
