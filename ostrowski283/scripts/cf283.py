"""Build 283 shared: the exact continued fraction of theta = log_3 2 by integer comparisons only."""
def below(p, q):
    """True iff p/q < log_3 2  <=>  3^p < 2^q  (exact)"""
    return 3**p < (1 << q)

def exact_cf(qmax):
    """partial quotients a_0, a_1, ... and convergents p_k/q_k with q_k <= qmax, using only 3^p vs 2^q.
    a_(k+1) = largest m with (p_(k-1) + m p_k)/(q_(k-1) + m q_k) still on the same side as p_(k-1)/q_(k-1)."""
    a = [0]; P = [0, 1]; Q = [1, 1]          # p_0/q_0 = 0/1 (below), p_1/q_1 = 1/1 (above), a_1 = 1
    a.append(1)
    while True:
        pm, qm, pk, qk = P[-2], Q[-2], P[-1], Q[-1]
        side = below(pm, qm)
        m = 0
        # gallop then bisect on m
        lo, hi = 0, 1
        while qm + hi * qk <= qmax * 4 and below(pm + hi * pk, qm + hi * qk) == side: lo = hi; hi *= 2
        if qm + hi * qk > qmax * 4 and below(pm + hi * pk, qm + hi * qk) == side: break
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if below(pm + mid * pk, qm + mid * qk) == side: lo = mid
            else: hi = mid
        m = lo
        if qm + m * qk > qmax: break
        a.append(m); P.append(pm + m * pk); Q.append(qm + m * qk)
        if Q[-1] > qmax: break
    return a, P, Q

def trits(x):
    t = []
    while x: t.append(x % 3); x //= 3
    return t
