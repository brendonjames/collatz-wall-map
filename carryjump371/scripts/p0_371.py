"""Build 371 P0: (1) the multiple lemma S3(k (3^L - 1)) >= 2L for k >= 1, exhaustive k <= 10^4 at L = 2, 4, 6, 18, with the equality count;
(2) every class c mod 2*3^12 with K_c a literal power of 2 (2^c < 3^13 and 2^c in C3): only c = 0, 2, 8; N' = 2^n - K_c > 0 for every n > 8;
(3) anchors n = 0, 2, 8 and relaxed anchors 20, 24, 26, 36 against the corrected rule; (4) the zero-residue control: a {0,1}-digit number X with
X - K == 0 mod 3^72 - 1 and X > K has weight >= wt(K) + 144, met with equality by K + 3^13 (3^144 - 1)/2; (5) planted c * 2^n in C3 (c odd > 1):
the corrected bound never exceeds the true weight."""
import random
def S3(x):
    s = 0
    while x: x, d = divmod(x, 3); s += d
    return s
def isC3(x):
    while x:
        x, d = divmod(x, 3)
        if d == 2: return False
    return True
def rep(N, M):          # carry-drop representative in [1, M] for N > 0
    r = N % M; return M if r == 0 else r
out = []
for L in (2, 4, 6, 18):
    M = 3**L - 1; mn = min(S3(k * M) for k in range(1, 10001)); eq = sum(1 for k in range(1, 10001) if S3(k * M) == 2 * L)
    out.append(f'(1) L = {L}: min over k = 1..10000 of S3(k (3^L - 1)) = {mn} (2L = {2*L}); k with equality: {eq}; exceptions below 2L: {sum(1 for k in range(1,10001) if S3(k*M) < 2*L)}')
pw = [c for c in range(0, 21) if 2**c < 3**13 and isC3(2**c)]
out.append(f'(2) c <= 20 with 2^c < 3^13 and 2^c in C3: {pw}; for every other admissible class K_c < 3^13 < 2^n once 2^n has >= 14 trits; '
           f'for c in {pw} and n > 8: 2^n >= 512 > 256 >= K_c, so N\' > 0')
L = 72; M = 3**L - 1
for n in (0, 2, 8, 20, 24, 26, 36):
    x = 2**n; K = x % 3**13; Np = x - K
    if not isC3(K): out.append(f'(3) n = {n}: low 13 trits of 2^n not 0/1 (not on a node)'); continue
    b = S3(K) + (0 if Np == 0 else S3(rep(Np, M)))
    out.append(f'(3) n = {n}: wt3(2^n) = {S3(x)}, in C3: {isC3(x)}, N\' = {"0" if Np == 0 else ">0"}, corrected bound {b} <= wt: {b <= S3(x)}')
for K in (256, 4, 1):
    X = K + 3**13 * (3**144 - 1) // 2
    out.append(f'(4) K = {K}: X = K + 3^13 (3^144-1)/2 is 0/1: {isC3(X)}, (X - K) % M == 0: {(X-K) % M == 0}, weight {S3(X)} = wt(K) + 144 = {S3(K)+144}; '
               f'corrected bound {S3(K) + S3(rep(X-K, M))}; old (341) rule would give {S3(K)}')
rnd = random.Random(371); found = 0; viol = 0; tries = 0
while found < 2000 and tries < 10**7:
    tries += 1; w = rnd.randint(4, 40); E = rnd.sample(range(0, 120), w); X = sum(3**e for e in E)
    v = (X & -X).bit_length() - 1
    if v < 9: continue
    c = X >> v
    if c == 1: continue
    K = X % 3**13; b = S3(K) + S3(rep(X - K, M)) if X > K else S3(K)
    found += 1; viol += (b > S3(X))
out.append(f'(5) planted c*2^n in C3 with n >= 9, c odd > 1: {found} found in {tries} draws; corrected bound > true weight: {viol}')
open('/mnt/project-files/carryjump371/raw/P0.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
