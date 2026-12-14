# Build 380: exact eternal-candidate death step T*(k0) and cell depth T_cell(k0) (prefix rule), pure big-integer arithmetic.
#   k_{t+1} = ceil(3 k_t / 2), eps_t = k_t mod 2, tail tau_t = sum_s eps_{t+s} (2/3)^s.
#   T*(k0)   = first t with tau_t >= 3/2 (half-open)  [ > 3/2 closed ]  -- the eternal candidate eta*(k0) leaves at t.
#   T_cell   = first T such that some tail of the zero-padded prefix eps_0..eps_{T-1} is >= 3/2 (> 3/2 closed) (Build 321/349 depth).
# Resolver (no floating point): with a lookahead to n, L_t = sum_{s=t}^{n-1} eps_s (2/3)^{s-t} and tau_t = L_t + (2/3)^{n-t} tau_n,
#   0 < tau_n < 3 for k0 >= 1 (an all-zero or all-one future is impossible), so L_t < tau_t < L_t + 3 (2/3)^{n-t}.
#   Integer form: R_t = L_t 3^{n-1-t};  L_t >= 3/2  <=>  2 R_t >= 3^{n-t};  L_t + 3(2/3)^{n-t} <= 3/2  <=>  2 R_t + 2^{n-t+1} <= 3^{n-t}.
import sys
def word(k0, n):
    w = []; k = k0
    for _ in range(n):
        e = k & 1; w.append(e); k = (3 * k + e) >> 1
    return w
def tstar(k0, closed=False, n0=96, nmax=1 << 14):
    """exact T*; returns (T, lookahead used). closed and half-open differ only on an exact tie tau_t = 3/2, reported as ('TIE', t)."""
    assert k0 >= 1, "k0 = 0 is the trivial eternal point (all-zero word): refused"
    n = n0
    while n <= nmax:
        w = word(k0, n)
        R = 0; dec = [None] * n; P3 = 1; P2 = 2   # P3 = 3^{n-t}, P2 = 2^{n-t+1}
        for t in range(n - 1, -1, -1):
            P3 *= 3; P2 *= 2
            R = w[t] * (P3 // 3) + 2 * R
            if 2 * R >= P3: dec[t] = 'D'
            elif 2 * R + P2 <= P3: dec[t] = 'A'
            else: dec[t] = '?'
        for t in range(n):
            if dec[t] == 'D': return t, n
            if dec[t] == '?': break
        else:
            n *= 2; continue
        n *= 2
    return ('UNRESOLVED', nmax), nmax
def tcell(k0, closed=False, nmax=4000):
    """Build 321's depth by the prefix rule: first T whose zero-padded prefix has a tail >= 3/2 (closed: > 3/2)."""
    w = word(k0, nmax)
    # tails of prefix of length T: r_t(T) = sum_{s=t}^{T-1} eps_s (2/3)^{s-t}; scaled integer V_t(T) = r_t(T) * 3^{T-1-t}
    V = []   # V[t] for current T
    for T in range(1, nmax):
        e = w[T - 1]
        # extend: r_t(T) = r_t(T-1) + eps_{T-1} (2/3)^{T-1-t}  ->  V_t(T) = 3 V_t(T-1) + eps 2^{T-1-t}
        V = [3 * v + (e << (T - 1 - t)) for t, v in enumerate(V)] + [e]
        # check r_t >= 3/2 <=> 2 V_t >= 3^{T-t}
        P = 1
        for t in range(T - 1, -1, -1):
            P *= 3
            if (2 * V[t] > P) if closed else (2 * V[t] >= P): return T
    return None
RECORDS = [(4, 12, 2), (53, 25, 11), (149, 29, 27), (8101, 39, 34), (690773, 47, 41), (9547742, 58, 56),
           (60983717, 60, 55), (396683704, 75, 73), (5328275054, 77, 71)]
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'records':
        for k0, d321, ts349 in RECORDS:
            to, n = tstar(k0); tc = tstar(k0, closed=True)[0]
            co, cc = tcell(k0), tcell(k0, closed=True)
            print(f"k0={k0}: T*_open={to} T*_closed={tc} (349: {ts349}) | T_cell open={co} closed={cc} (321: {d321}) | gap T_cell-T* = {co - to} | lookahead {n}")
    if mode == 'brute':
        K0, K1 = int(sys.argv[2]), int(sys.argv[3]); viol = 0; gaps = {}; best = (-1, 0)
        hist = {}
        for k0 in range(K0, K1):
            t, _ = tstar(k0); c = tcell(k0)
            if t > c - 2: viol += 1
            gaps[c - t] = gaps.get(c - t, 0) + 1; hist[t] = hist.get(t, 0) + 1
            if t > best[0]: best = (t, k0)
        print(f"[{K0},{K1}) brute: T*_max={best[0]} at k0={best[1]}; violations of T* <= T_cell - 2: {viol}")
        print("T* hist", sorted(hist.items())); print("gap hist", sorted(gaps.items()))
