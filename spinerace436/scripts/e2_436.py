"""E2 for spinerace436: base-3/2 digits {0, 1, 2} and their pair statistics.
Digits of N: d = 2N mod 3, N <- (2N - d)/3, until N = 0 (384's expansion, read low digit first; the leading digit is 2).
 (1) spine values: by 384, k_t's digits are a leading 2 and then its own past parities eps_(t-1) .. eps_0, so the pooled digit
     law along the spine is the parity word's law: checked directly on k_t for t <= 3000, then measured on the word to 200,000.
 (2) powers of 2: 2^n, n = 1 .. NMAX: digit shares, adjacent-pair shares against 1/9, transition matrix, lag correlations.
usage: e2_436.py NMAX"""
import sys, math
sys.dont_write_bytecode = True
NMAX = int(sys.argv[1]); R = '/mnt/project-files/spinerace436/raw/'
def digits(N):
    out = []
    while N:
        d = (2 * N) % 3; out.append(d); N = (2 * N - d) // 3
    return out  # low digit first; last entry is the leading digit
eps = [int(c) for c in open(R + 'spine_word.txt').read().strip()]
k = 1; bad = 0
for t in range(3001):
    ds = digits(k)
    if ds[-1] != 2 or ds[:-1][::-1] != eps[:t]: bad += 1
    k = (3 * k + 1) >> 1 if k & 1 else (3 * k) >> 1
print(f'(1) spine values k_t, t <= 3000: digits read from the top = 2, eps_0, eps_1, .., eps_(t-1): {3001 - bad} of 3001 (mismatches {bad})')
def pairstats(seqs, alph):
    c1 = {a: 0 for a in alph}; c2 = {(a, b): 0 for a in alph for b in alph}; n1 = n2 = 0
    for s in seqs:
        for x in s: c1[x] += 1; n1 += 1
        for x, y in zip(s, s[1:]): c2[(x, y)] += 1; n2 += 1
    return {a: c1[a] / n1 for a in alph}, {ab: c2[ab] / n2 for ab in c2}, n1, n2
p1, p2, n1, n2 = pairstats([eps], (0, 1))
print(f'    parity word, {n1} letters: shares 0/1 = {p1[0]:.5f}/{p1[1]:.5f}; pairs 00 01 10 11 = ' + ' '.join(f'{p2[(a, b)]:.5f}' for a in (0, 1) for b in (0, 1)) + ' (fair: 0.25 each)')
m = sum(eps) / len(eps); v = m * (1 - m)
print('    lag correlations s = 1..10: ' + ' '.join(f'{sum((eps[i]-m)*(eps[i+s]-m) for i in range(len(eps)-s))/(len(eps)-s)/v:+.4f}' for s in range(1, 11)) + f'   (2 sd {2/math.sqrt(len(eps)):.4f})')
seqs = []
for n in range(1, NMAX + 1):
    ds = digits(1 << n)[:-1]                     # drop the leading 2
    seqs.append(ds[::-1])                         # read from the top, as a word
q1, q2, m1, m2 = pairstats(seqs, (0, 1, 2))
print(f'(2) powers of 2, n = 1..{NMAX}: {m1} internal digits')
print('    digit shares 0/1/2: ' + ' / '.join(f'{q1[a]:.5f}' for a in (0, 1, 2)) + f'   (1/3 = 0.33333; sd of a share ~ {math.sqrt(2/9/m1):.5f})')
print('    adjacent pairs (share x 9; 1 = independent fair digits):')
for a in (0, 1, 2): print('      ' + '  '.join(f'{a}{b}: {9*q2[(a, b)]:.4f}' for b in (0, 1, 2)))
print('    transition matrix P(next | this): ' + '; '.join(f'{a}->' + ','.join(f'{q2[(a, b)]/sum(q2[(a, c)] for c in (0, 1, 2)):.4f}' for b in (0, 1, 2)) for a in (0, 1, 2)))
allv = [x for s in seqs for x in s]; mu = sum(allv) / len(allv); var = sum((x - mu) ** 2 for x in allv) / len(allv)
for s_ in (1, 2, 3, 5):
    num = 0; cnt = 0
    for sq in seqs:
        for i in range(len(sq) - s_): num += (sq[i] - mu) * (sq[i + s_] - mu); cnt += 1
    print(f'    lag-{s_} correlation of digit values: {num/cnt/var:+.5f}  (2 sd {2/math.sqrt(cnt):.5f})')
# per-n share of 2s: spread vs binomial
sh = [s.count(2) / len(s) for s in seqs if len(s) > 200]
mm = sum(sh) / len(sh); sd = math.sqrt(sum((x - mm) ** 2 for x in sh) / len(sh))
print(f'    per-power share of 2s (n with > 200 digits): mean {mm:.5f}, sd {sd:.5f}; mean of sd predicted by fair dice {sum(math.sqrt(2/9/len(s)) for s in seqs if len(s) > 200)/len(sh):.5f}')
# where 2^n has its fewest internal 2s, relative to length
low = sorted(((s.count(2) / len(s), n + 1, len(s)) for n, s in enumerate(seqs) if len(s) >= 20))[:5]
print('    fewest internal 2s relative to length (share, n, digits): ' + ', '.join(f'({a:.3f}, {b}, {c})' for a, b, c in low))
