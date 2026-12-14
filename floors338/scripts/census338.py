"""Build 338 P0.2: shadow census.  Every n <= NMAX with S3(2^n) <= 20, the weight-18 relaxed anchors, and their lowest 2-trit."""
import sys
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
out = []
def trits(x):
    t = []
    while x: t.append(x % 3); x //= 3
    return t
rows = []
for n in range(NMAX + 1):
    t = trits(2 ** n); s = sum(t)
    if s <= 20: rows.append((n, s, ''.join(map(str, reversed(t))), (t.index(2) if 2 in t else None), (len(t) - 1 - t[::-1].index(2) if 2 in t else None)))
out.append(f'n <= {NMAX} with S3(2^n) <= 20: {len(rows)}')
for n, s, tr, lo, hi in rows: out.append(f'  n = {n:4d}  S3 = {s:2d}  lowest 2 at trit {lo}  highest 2 at trit {hi}  trits {tr}')
out.append(f'max n with S3 <= 20: {max(r[0] for r in rows)};  max n with S3 <= 18: {max(r[0] for r in rows if r[1] <= 18)}')
# weight-18 relaxed anchors: 2^n = 1 + 17 powers 3^e (e >= 1, repeats allowed): n even, S3(2^n - 1) <= 17 with parity of 17, (2^n - 1)/3 >= 17
anc = []
for n in range(2, NMAX + 1, 2):
    s1 = sum(trits(2 ** n - 1))
    if s1 <= 17 and (17 - s1) % 2 == 0 and (2 ** n - 1) // 3 >= 17:
        t = trits(2 ** n); anc.append((n, s1 + 1, t.index(2) if 2 in t else None))
out.append(f'weight-18 relaxed anchors (2^n = 1 + 17 powers of 3, e >= 1, repeats allowed): {[(n, "S3=%d" % s, "lowest 2 at trit %s" % lo) for n, s, lo in anc]}')
# which can sit under a level-6 leaf (trits 1..6 free of 2)
ok6 = [n for n, s, lo in anc if all(d != 2 for d in trits(2 ** n)[1:7])]
out.append(f'  of these, trits 1..6 have no 2 (can appear at a level-6 leaf): {ok6}')
print('\n'.join(out)); open('/mnt/project-files/floors338/raw/P0_2_census.txt', 'w').write('\n'.join(out) + '\n')
