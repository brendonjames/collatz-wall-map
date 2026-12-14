"""Build 402 controls.  C2: the full 3/2 relay u -> (3u + s)/2 (s = +-1 making the output odd) is injective on Z_2
(3(u - v) = s' - s in {0, +-2} forces u = v), so its affine states never merge: U = 2^t (checked t <= 16 on odd prefixes).
C4: the 5x+1 cycle points 13, 17 and the runaway 7: how many r < 2^20 share their depth-20 affine state (k, c)?
Merge-point lemma (378): T(a) = T(b), a != b forces a = p b + 1 (a even, b odd); checked exhaustively for x < 2^16, p = 3, 5, 7, 9, 17."""
import sys
sys.dont_write_bytecode = True
RAW = '/mnt/project-files/adjmerge402/raw'
out = []; say = lambda s: (out.append(s), print(s, flush=True))
def T(x, p): return (p * x + 1) // 2 if x & 1 else x // 2
def c2(u):
    a = (3 * u - 1) // 2
    return a if a % 2 else a + 1
for t in (8, 12, 16):
    st = set()
    for r in range(1, 2 ** t, 2):
        x, path = r, []
        for _ in range(t):
            y = c2(x); path.append(y - (3 * x - 1) // 2); x = y
        st.add((tuple(path), x % 2 ** 0))
    say(f'C2 t = {t}: {len(st)} distinct letter words over {2 ** (t - 1)} odd prefixes (injective: no merging)')
for p in (3, 5, 7, 9, 17):
    pre = {}
    for b in range(1, 2 ** 16, 2):
        pre.setdefault(T(b, p), []).append(b)
    bad = 0
    for a in range(0, 2 ** 17, 2):
        v = T(a, p)
        for b in pre.get(v, []):
            bad += a != p * b + 1
    say(f'merge-point lemma p = {p}: every even a with T(a) = T(b), b odd < 2^16: a = p b + 1 ({bad} exceptions); merge values v = (p + 1)/2 mod p')
t = 20; p = 5; table = {}
for r in range(2 ** t):
    x, k = r, 0
    for _ in range(t):
        if x & 1: k += 1
        x = T(x, p)
    table.setdefault((k, x), []).append(r)
for s in (7, 13, 17, 31):
    x, k = s, 0
    for _ in range(t):
        if x & 1: k += 1
        x = T(x, p)
    say(f'C4 5x+1, depth 20: prefix r = {s} has state (k = {k}, c = {x}); prefixes sharing it: {len(table[(k, x)])} {table[(k, x)][:6]}')
mult = sum(1 for v in table.values() if len(v) > 1)
say(f'C4: {len(table)} states at depth 20, {mult} of them shared; fraction of prefixes in shared states {sum(len(v) for v in table.values() if len(v) > 1) / 2 ** t:.4f}')
open(f'{RAW}/CTRL.txt', 'w').write('\n'.join(out) + '\n')
