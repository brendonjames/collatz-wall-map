"""Build 368 P0.1: shadow census.  Every n <= NMAX with S3(2^n) <= 22, the weight-20 relaxed anchors (2^n = 1 + 19 powers 3^e, e >= 1, repeats
allowed) and the even n with S3 <= 20, with the position of their lowest 2-trit."""
import sys
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
out = []
def trits(x):
    t = []
    while x: t.append(x % 3); x //= 3
    return t
rows = []
for n in range(NMAX + 1):
    t = trits(2 ** n); s = sum(t)
    if s <= 22: rows.append((n, s, ''.join(map(str, reversed(t))), (t.index(2) if 2 in t else None)))
out.append(f'n <= {NMAX} with S3(2^n) <= 22: {len(rows)}; max n {max(r[0] for r in rows)}; S3 <= 20: max n {max(r[0] for r in rows if r[1] <= 20)}; S3 <= 18: max n {max(r[0] for r in rows if r[1] <= 18)}')
for n, s, tr, lo in rows: out.append(f'  n = {n:4d}  S3 = {s:2d}  lowest 2 at trit {lo}  trits {tr}')
ev = [(n, s, lo) for n, s, tr, lo in rows if n % 2 == 0 and n >= 6 and s <= 20]
out.append(f'even n >= 6 with S3 <= 20: {[(n, "S3=%d" % s, "lowest 2 at %s" % lo) for n, s, lo in ev]}')
out.append(f'  S3 exactly 20 and even: {[n for n, s, lo in ev if s == 20]}')
out.append(f'  no 2 in trits 1..6: {[n for n, s, lo in ev if all(d != 2 for d in trits(2 ** n)[1:7])]}')
anc = []
for n in range(2, NMAX + 1, 2):
    s1 = sum(trits(2 ** n - 1))
    if s1 <= 19 and (19 - s1) % 2 == 0 and (2 ** n - 1) // 3 >= 19:
        t = trits(2 ** n); anc.append((n, s1 + 1, t.index(2) if 2 in t else None))
out.append(f'weight-20 relaxed anchors (2^n = 1 + 19 powers of 3, e >= 1, repeats): {[(n, "S3=%d" % s, "lowest 2 at trit %s" % lo) for n, s, lo in anc]}')
ok6 = [n for n, s, lo in anc if all(d != 2 for d in trits(2 ** n)[1:7])]
out.append(f'  of these, trits 1..6 free of 2 (can appear at a level-6 leaf): {ok6}')
print('\n'.join(out)); open('/mnt/project-files/floors368/raw/P0_1_census.txt', 'w').write('\n'.join(out) + '\n')
