"""Build 326 E2: check of the 3-adic stationary-phase lemma and of the completion count.
Lemma: N = 3^(2k-1), K(h, c1, c2) = sum_{x unit mod N} e((h x + c1 x^-1 + 3^k c2 x^-2)/N).  If j = v3(c1) < k - 1 then
  K = 0 unless v3(h) = j, and |K| <= 2 * 3^(k+j).    (x = x0 + 3^k y; the y-sum is a complete linear sum mod 3^(k-1).)
Completion: for f depending on x mod N, sum_{A in P_k} e(f(A)/N) = sum_h c_h K_f(h), c_h = N^-1 sum_{1<=A<3^k} e(-hA/N)
  (P_k = units in [1, 3^k)).  We print sum_h |c_h| |K(h)| against the trivial bound #P_k = 2 * 3^(k-1)."""
import random, cmath, math
def e(x): return cmath.exp(2j * math.pi * x)
def v3(x):
    if x == 0: return 99
    c = 0
    while x % 3 == 0: x //= 3; c += 1
    return c
rnd = random.Random(1); worst = 0; tests = 0; zero_ok = 0; zero_n = 0
for k in (2, 3, 4):
    N = 3 ** (2 * k - 1); U = [x for x in range(N) if x % 3]; inv = {x: pow(x, -1, N) for x in U}
    for _ in range(60 if k < 4 else 12):
        j = rnd.randrange(0, k - 1); c1 = 3 ** j * rnd.choice([x for x in range(1, 3 ** (2 * k - 1 - j)) if x % 3]) % N
        c2 = rnd.randrange(N); h = rnd.randrange(N)
        if rnd.random() < 0.5: h = 3 ** j * rnd.choice([1, 2, 4, 5, 7]) % N
        K = sum(e(((h * x + c1 * inv[x] + 3 ** k * c2 * inv[x] * inv[x]) % N) / N) for x in U)
        tests += 1
        if v3(h) != j: zero_n += 1; zero_ok += abs(K) < 1e-6
        else: worst = max(worst, abs(K) / (2 * 3 ** (k + j)))
print(f'lemma: {tests} random (h, c1, c2), k = 2..4: K = 0 whenever v3(h) != v3(c1): {zero_ok} of {zero_n}; max |K| / (2 * 3^(k+j)) = {worst:.4f} (<= 1 required)')
# completion count at k = 4 for one off-diagonal pair phase (alpha, B, B')
k = 4; N = 3 ** (2 * k - 1); inv2 = pow(2, -1, N); U = [x for x in range(N) if x % 3]; inv = {x: pow(x, -1, N) for x in U}
al, B, Bp, b0, b0p = 959, 1 + 9, 3 + 27, 1, 3
c1 = al * (B - Bp) % N; c2 = (-al * inv2 * (b0 * b0 - b0p * b0p)) % N
ch = lambda h: sum(e(-h * A / N) for A in range(1, 3 ** k)) / N
tot = 0
for h in range(N):
    c = ch(h)
    if abs(c) < 1e-12: continue
    K = sum(e(((h * x + c1 * inv[x] + 3 ** k * c2 * inv[x] * inv[x]) % N) / N) for x in U)
    tot += abs(c) * abs(K)
S = sum(e((c1 * inv[A] + 3 ** k * c2 * inv[A] * inv[A]) / N) for A in range(1, 3 ** k) if A % 3)
print(f'completion at k = 4, one pair: |S| = {abs(S):.3f}; trivial bound {2 * 3 ** (k - 1)}; completed bound sum_h |c_h||K(h)| = {tot:.1f}  (ratio to trivial {tot / (2 * 3 ** (k - 1)):.2f})')
