"""Build 326: interval re-check (mpmath.iv) of the float engine at k = 2, 3: Z2_pinned and the triangle at the engine's argmax alphas."""
import itertools, sys
from mpmath import iv, mpf
iv.dps = 30
def run(k, al_z2, al_tri):
    N = 3 ** (2 * k - 1); inv2 = pow(2, -1, N)
    D = lambda m: [sum(e * 3 ** i for i, e in enumerate(b)) for b in itertools.product((0, 1), repeat=m)]
    B0s, B1s = D(k - 1), D(k)
    def H(al, A):
        ai = pow(A, -1, N); re = iv.mpf(0); im = iv.mpf(0)
        for b0 in B0s:
            for b1 in B1s:
                B = b0 + 3 ** (k - 1) * b1
                ph = (al * (ai * B - inv2 * 3 ** k * ai * ai * b0 * b0)) % N
                th = 2 * iv.pi * ph / N; re += iv.cos(th); im += iv.sin(th)
        return re * re + im * im          # |Q G|^2 as an interval
    Z2 = sum(H(al_z2, A) for A in range(1, 3 ** k) if A % 3)
    C = [1 + sum(e * 3 ** i for i, e in enumerate(b, start=1)) for b in itertools.product((0, 1), repeat=k - 1)]
    tri = sum(iv.sqrt(H(al_tri, A)) for A in C) / 2 ** (3 * k - 2)
    return Z2, tri
for k, a1, a2 in ((2, 19, 19), (3, 122, 163)):
    Z2, tri = run(k, a1, a2)
    print(f'k = {k}: Z2_pinned(alpha={a1}) in {Z2}; triangle(alpha={a2}) in {tri}')
