# P0.1: the critical (3/2) tube  {(3/2)^t x} not in (1/3, 2/3)  (closed retention [0,1/3] u [2/3,1] mod 1), exact Fractions.
# (a) the odd-integer relay u -> (3u-1)/2 (u = 1 mod 4), (3u+1)/2 (u = 3 mod 4) keeps every odd integer odd;
# (b) xi(u0) = lim (2/3)^t u_t satisfies {(3/2)^t xi/4} in [0,1/3] u [2/3,1] for all t (checked exactly to depth T with an
#     enclosing interval: the tail is bounded by |sum| <= (2/3)^T);
# (c) the exact interval engine on x in [4,8] and [8,16]: piece count N_t and total width W_t (in x_0 units).
from fractions import Fraction as F
import math, sys
def relay(u, T):
    out = [u]
    for _ in range(T):
        u = (3*u - 1)//2 if u % 4 == 1 else (3*u + 1)//2
        assert u % 2 == 1
        out.append(u)
    return out
def xi_bounds(u0, T):
    # xi = u0 + sum_{t>=0} (2/3)^(t+1) e_t / 2, e_t = -1 (u_t = 1 mod 4), +1 (u_t = 3 mod 4); tail after T terms in [-(2/3)^T, (2/3)^T]
    us = relay(u0, T); s = F(u0)
    for t in range(T):
        e = -1 if us[t] % 4 == 1 else 1
        s += F(2, 3)**(t + 1) * F(e, 2)
    tail = F(2, 3)**T
    return s - tail, s + tail, us
def check_survivor(u0, T=60):
    lo, hi, us = xi_bounds(u0, T)
    # for t < T - 10 the enclosing interval of (3/2)^t xi / 4 must sit inside one retained piece
    ok = True
    for t in range(T - 12):
        a, b = lo * F(3, 2)**t / 4, hi * F(3, 2)**t / 4
        fa = a - math.floor(a); fb = b - math.floor(b)
        if math.floor(a) != math.floor(b): ok = ok and (fa >= F(2, 3) and fb <= F(1, 3))
        else: ok = ok and (fb <= F(1, 3) or fa >= F(2, 3))
    return ok, lo, hi
def tube(A, B, T, gaplo=F(1, 3), gaphi=F(2, 3), lam=F(3, 2), log_at=()):
    P = [(F(A), F(B))]; rows = []
    for t in range(T + 1):
        Q = []
        for a, b in P:
            k0, k1 = math.floor(a) - 1, math.floor(b) + 1
            for k in range(k0, k1 + 1):
                for lo, hi in ((k - 1 + gaphi, k + gaplo),):
                    c, d = max(a, lo), min(b, hi)
                    if c <= d: Q.append((c, d))
        # merge touching pieces
        Q.sort(); M = []
        for c, d in Q:
            if M and c <= M[-1][1]: M[-1] = (M[-1][0], max(M[-1][1], d))
            else: M.append((c, d))
        W = sum(d - c for c, d in M) * (1 / lam)**t
        if t in log_at or not M: rows.append((t, len(M), float(W), sum(1 for c, d in M if c == d)))
        if not M: break
        P = [(c * lam, d * lam) for c, d in M]
    return rows, [(c / lam**T, d / lam**T) for c, d in M] if M else []
if __name__ == '__main__':
    print('(a) odd stays odd: checked all odd u in [-10001, 10001] one step:', all(((3*u - 1)//2 if u % 4 == 1 else (3*u + 1)//2) % 2 == 1 for u in range(-10001, 10002, 2)))
    print('    relay of 3:', relay(3, 12))
    print('(b) xi(u0) survives (enclosure to depth 48) for u0 = 3..99 odd:', all(check_survivor(u)[0] for u in range(3, 100, 2)))
    for u in (3, 5, 7, 9, 11):
        ok, lo, hi = check_survivor(u); print(f'    u0 = {u}: xi in [{float(lo):.12f}, {float(hi):.12f}]  ({u-1} <= xi <= {u+1}: {u-1 <= lo and hi <= u+1})')
    for A, B in ((4, 8), (8, 16)):
        rows, fin = tube(A, B, 500, log_at=(0, 1, 2, 5, 10, 20, 50, 100, 200, 300, 400, 500))
        print(f'(c) tube on x in [{A},{B}] (x = xi/4): t, pieces N_t, width W_t (x_0 units), point pieces')
        for r in rows: print('   ', r)
        print('    surviving pieces at t = 500 (x_0 coordinates, as xi = 4x):', [(round(4*float(c), 9), round(4*float(d), 9)) for c, d in fin][:40])
