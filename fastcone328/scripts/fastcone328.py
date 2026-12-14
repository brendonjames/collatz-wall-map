"""Build 328 companion (exact Python big ints).
  BRUTE K     : independent re-implementation of the pure cone tree (3^U >= 2^Kb tested on Python ints) for weight <= K;
                prints per-weight counts and Emax to compare with fastcone328.c.
  DEEP FILE   : reads the deepest word from a fastcone328 output, rebuilds r_W, and checks at every prefix t = 1..Emax:
                the letter is the true B_{3,2} letter of y_t, R^t(r_W) == (3^U_t r_W + C_t)/2^K_t, 3^U_t >= 2^K_t, and R^t(r_W) >= r_W;
                then checks that every child of the deepest node at weight <= K leaves the cone, and that r_W >= 2^32.
  TABLE FILE  : growth ratios, Emax, K/Emax against the saddles 3.5524196 and 0.183828."""
import sys
sys.setrecursionlimit(10000)
def letter(y):
    if y % 2 == 0: return 'H'
    if y % 4 == 1: return 'S'
    return 'L' if y % 8 == 3 else 'l'
def R(y):
    c = letter(y)
    return {'H': y // 2, 'S': (3 * y + 1) // 4, 'L': (9 * y + 5) // 8, 'l': (9 * y + 9) // 8}[c]
SH = {'H': (1, 0), 'S': (2, 1), 'L': (3, 2), 'l': (3, 2)}
def children(z, U, Kb):
    """yield (letter, b, z') for the 4 letters: b = the unique block with z + 3^U b in the letter's class"""
    p = 3 ** U
    for c in 'HSLl':
        sh, dU = SH[c]
        for b in range(1 << sh):
            y = z + p * b
            if letter(y) == c: yield c, b, R(y), sh, dU; break
def brute(K):
    cnt = [0] * (K + 1); emax = [0] * (K + 1)
    stack = [(0, 0, 0, 0, 0)]   # z, U, Kb, w, m
    while stack:
        z, U, Kb, w, m = stack.pop()
        cnt[w] += 1; emax[w] = max(emax[w], m)
        for c, b, z2, sh, dU in children(z, U, Kb):
            w2 = w + bin(b).count('1')
            if w2 > K: continue
            if 3 ** (U + dU) < 2 ** (Kb + sh): continue
            stack.append((z2, U + dU, Kb + sh, w2, m + 1))
    cum = 0; em = 0
    for w in range(K + 1):
        cum += cnt[w]; em = max(em, emax[w]); print(f'W {w} {cnt[w]} {cum} {em}')
def deep(fn):
    line = [l for l in open(fn) if l.startswith('deepest')][0].split()
    m = int(line[3]); K = int(line[5]); word = line[7] if len(line) > 7 else ''
    assert len(word) == m
    r = 0; z = 0; U = 0; Kb = 0; w = 0
    for c in word:                      # rebuild r_W: choose the block b for letter c
        sh, dU = SH[c]
        for b in range(1 << sh):
            if letter(z + 3 ** U * b) == c: break
        r += b << Kb; w += bin(b).count('1'); z = R(z + 3 ** U * b); U += dU; Kb += sh
    assert w == K, (w, K)
    print(f'deepest word: m = {m}, weight S2(r_W) = {w}, consumed bits K = {Kb}, U = {U}, r_W has {r.bit_length()} bits (>= 2^32: {r >= 2**32})')
    y = r; U = 0; Kb = 0; C = 0; ok = 0
    for t, c in enumerate(word, 1):
        assert letter(y) == c, (t, c, letter(y))
        sh, dU = SH[c]; cst = {'H': 0, 'S': 1, 'L': 5, 'l': 9}[c]
        C = (3 if c == 'S' else 9 if c in 'Ll' else 1) * C + cst * 2 ** Kb   # y_t = (3^U r + C)/2^Kb
        y = R(y); U += dU; Kb += sh
        assert y * 2 ** Kb == 3 ** U * r + C
        assert 3 ** U >= 2 ** Kb and y >= r
        ok += 1
    print(f'  all {ok} prefixes: true letters, exact affine form, 3^U_t >= 2^K_t and R^t(r_W) >= r_W: OK')
    print(f'  final: U = {U}, K = {Kb}, slack U log2 3 - K = {U * 1.584962500721156 - Kb:.6f} bits; y_m / r_W = {y / r:.6f}')
    # every child of the deepest node at weight <= K must leave the cone (otherwise it would be deeper)
    zz = (3 ** U * (r % 2 ** Kb) + C) // 2 ** Kb   # node state for the residue itself
    assert zz == y
    bad = 0
    for c, b, z2, sh, dU in children(y, U, Kb):
        if w + bin(b).count('1') <= K and 3 ** (U + dU) >= 2 ** (Kb + sh): bad += 1
    print(f'  children of the deepest node inside the cone at weight <= {K}: {bad} (must be 0)')
    assert bad == 0
def table(fn):
    W = {}
    for l in open(fn):
        if l.startswith('W '):
            _, k, a, cum, em = l.split(); W[int(k)] = (int(a), int(cum), int(em))
    print('K | nodes w = K | nodes <= K | ratio |E<=K|/|E<=K-1| | share w = K | share w in {K-1,K} | Emax(K) | K/Emax')
    for k in sorted(W):
        if k < 15: continue
        a, cum, em = W[k]; prev = W[k - 1][1]
        print(f'{k} | {a:,} | {cum:,} | {cum / prev:.4f} | {a / cum:.4f} | {(a + W[k-1][0]) / cum:.4f} | {em} | {k / em:.4f}')
    print('saddles (Build 316): growth 1/x* = 3.5524196, c_e* = 0.183828')
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'BRUTE': brute(int(sys.argv[2]))
    elif mode == 'DEEP': deep(sys.argv[2])
    else: table(sys.argv[2])
