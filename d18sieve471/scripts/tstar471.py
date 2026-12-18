# Build 471: exact T* and T_cell for both signs, big integers only (380's integer bracket, with a mirror flag).
#   word: k_{t+1} = ceil(3 k_t / 2) on m >= 1; lower tube letter eps = m_t mod 2; mirror (k0 = -1 - m) letter eps = 1 - m_t mod 2.
#   T*     = first t with tau_t = sum_s eps_{t+s} (2/3)^s >= 3/2 (half-open).
#   T_cell = first T such that some tail of the zero-padded prefix eps_0..eps_{T-1} 0^inf is >= 3/2.
# The bracket 0 < tau_n < 3 needs a future that is neither all 0 nor all 1, true for every m >= 1 in both tubes.
# usage as a tool: tstar471.py FILE MIR THR  (FILE = engine stdout+stderr: CAND / OVF lines) -> summary
import sys
sys.dont_write_bytecode = True
def word(m, n, mir):
    w = []; k = m
    for _ in range(n):
        par = k & 1; w.append(1 - par if mir else par); k = (3 * k + par) >> 1
    return w
def tstar(m, mir, n0=128, nmax=1 << 15):
    n = n0
    while n <= nmax:
        w = word(m, n, mir); R = 0; dec = [None] * n; P3 = 1; P2 = 2
        for t in range(n - 1, -1, -1):
            P3 *= 3; P2 *= 2
            R = w[t] * (P3 // 3) + 2 * R
            if 2 * R >= P3: dec[t] = 'D'
            elif 2 * R + P2 <= P3: dec[t] = 'A'
            else: dec[t] = '?'
        for t in range(n):
            if dec[t] == 'D': return t
            if dec[t] == '?': break
        n *= 2
    raise RuntimeError('unresolved')
def tcell(m, mir, nmax=4096):
    # first T such that some tail of eps_0..eps_{T-1} (zero padded) reaches 3/2; integer form: track all tails as R_s = tail * 3^(T-1-s)
    w = word(m, nmax, mir)
    tails = []  # exact rationals as (num, 3^len) -> use integer scaled sums
    # S_s(T) = sum_{j=s}^{T-1} eps_j (2/3)^{j-s}; S_s(T+1) = S_s(T) + eps_T (2/3)^{T-s}. Compare 2 * S >= 3 via integers scaled by 3^(T-s).
    vals = []   # vals[s] = S_s(T) * 3^(T-s) as integer (denominator 3^(T-s))
    for T in range(nmax):
        e = w[T]
        # extend: each S_s gains eps_T 2^(T-s) / 3^(T-s); rescale numerators to 3^(T+1-s)
        nv = []
        for s, v in enumerate(vals):
            nv.append(3 * v + 3 * e * 2 ** (T - s))
        nv.append(3 * e)   # S_T(T+1) = eps_T, scaled by 3^1
        vals = nv
        L = T + 1
        for s, v in enumerate(vals):
            # S_s = v / 3^(L - s)
            if 2 * v >= 3 * 3 ** (L - s): return L
    raise RuntimeError('tcell unresolved')
if __name__ == '__main__':
    F, MIR, THR = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    cands = []; ovf = []
    for line in open(F):
        w = line.split()
        if w and w[0] == 'CAND': cands.append((int(w[1]), int(w[2])))
        if w and w[0] == 'OVF': ovf.append(int(w[1]))
    best = (-1, None, None)
    for m, tc in cands:
        ts = tstar(m, MIR)
        if ts > best[0] or (ts == best[0] and m < best[1]): best = (ts, m, tc)
    bc = max([(tc, -m) for m, tc in cands], default=(-1, 0))
    for m in ovf:
        tc = tcell(m, MIR); ts = tstar(m, MIR)
        if ts > best[0] or (ts == best[0] and m < best[1]): best = (ts, m, tc)
        if (tc, -m) > bc: bc = (tc, -m)
    print(f'cands {len(cands)} ovf {len(ovf)} Tstar_best {best[0]} at m {best[1]} (T_cell {best[2]}) exact {best[0] >= THR - 2} Tcell_best {bc[0]} at m {-bc[1]}')
