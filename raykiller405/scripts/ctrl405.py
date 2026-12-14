"""Build 405 controls."""
import random, json, math
R = '/mnt/project-files/raykiller405/raw/'
out = open(R + 'CTRL.txt', 'w')
def say(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n')
def s3(x):
    s = 0
    while x: x, r = divmod(x, 3); s += r
    return s
def rep(Y, M):
    Y %= M
    return M if Y == 0 else Y
random.seed(4051)
# C1: planted {0,1} numbers: weight >= wt(K) + S3(rep(X - K)) for L = 45, 60, 90 (carry-drop with [1, M] representative)
for L in (45, 60, 90):
    M = 3**L - 1; viol = 0; eq = 0
    for _ in range(4000):
        D = random.randint(14, 400); X = sum(random.getrandbits(1) * 3**i for i in range(D)); K = X % 3**13
        if X - K <= 0: continue
        b = s3(K) + s3(rep(X - K, M)); w = s3(X)
        viol += b > w; eq += b == w
    say(f'C1 planted {{0,1}} numbers, L = {L}: weight bound never exceeds the true weight: {viol} violations in 4000 ({eq} equalities)')
# C2: zero-residue plant (the [1, M] representative is sharp)
for L in (60, 90):
    for K in (256, 4, 1):
        X = K + 3**13 * (3**(2 * L) - 1) // 2; assert all(d in (0, 1) for d in map(int, __import__('numpy').base_repr(X, 3)))
        say(f'C2 zero-residue plant L = {L}, K = {K}: X - K = 0 mod 3^L - 1, true weight {s3(X)} = wt(K) + 2L = {s3(K) + 2 * L}: {s3(X) == s3(K) + 2 * L}')
# C3: true 2^8 and padded 2^8 escape the padding lemma; base-4 control
say(f'C3 true 2^8: n = 8, 2^(n-8) - 1 = 0, so the lemma equation reads 0 = 3^(13+k)(3^m - 1): only m = 0, i.e. no padding: 256 = 100111_3, weight 4, D = 6.')
say(f'C3b padded 2^8 is the e-shadow of every residue map: 2^8 mod 3^L - 1 = 256 for all L >= 6; the ray n = 8 mod R sees exactly that, which is why no map can kill it.')
w4 = [sum(int(d) for d in __import__('numpy').base_repr(4**m % (4**L - 1) or (4**L - 1), 4)) for m in range(1, 200) for L in (6, 12)]
say(f'C4 base-4 control: 4^m (weight 1 in base 4) under the base-4 carry-drop map mod 4^L - 1 (L = 6, 12): min bound {min(w4)}, max {max(w4)} -> floor 1, no false floor.')
# C5: 5x+1 analogue sanity: 2^n in base 5 has no {0,1}-shadow ray structure; the padding equation 2^9(2^k - 1) = 5^a (5^m - 1) is checked for small sizes
hits = [(k, a, m) for k in range(1, 200) for a in range(1, 30) for m in range(1, 60) if 2**9 * (2**k - 1) == 5**a * (5**m - 1)]
say(f'C5 base-5 analogue of the padding equation, k < 200, a < 30, m < 60: solutions {hits}')
