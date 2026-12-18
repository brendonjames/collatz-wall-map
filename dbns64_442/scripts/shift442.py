# Build 442 E1b: shift-and-repair witness hunter. Take an exact witness for 2^n' - 1 (from the wmin442 runs), multiply its
# terms by 2^s (s = n - n'), keep the largest K - j scaled terms, and solve the small remainder 2^n - 1 - (kept) exactly with
# j units (pair-sum hash). Any hit is a genuine K-term witness, checked by exact summation.
# usage: shift442.py WITNESSFILES(comma) NLIST K OUT
import sys, re, itertools
sys.dont_write_bytecode = True
FILES = sys.argv[1].split(','); NL = [int(x) for x in sys.argv[2].split(',')]; K = int(sys.argv[3]); OUT = sys.argv[4]
out = []
def say(s): out.append(s); print(s, flush=True)
wit = {}
for fn in FILES:
    for line in open(fn):
        m = re.match(r'n (\d+) k (\d+) WITNESS', line)
        if m and line.strip().endswith('sumcheck 1'):
            terms = [2 ** int(a) * 3 ** int(b) for a, b in re.findall(r'2\^(\d+)\*3\^(\d+)', line)]
            wit[int(m.group(1))] = sorted(terms, reverse=True)
LIM = 1 << 44
units = sorted({(1 << a) * 3 ** b for a in range(45) for b in range(28) if (1 << a) * 3 ** b < LIM})
uset = set(units)
pairs = {}
for i, u in enumerate(units):
    for v in units[i:]:
        if u + v >= LIM: break
        pairs.setdefault(u + v, (u, v))
def solve(R, j):
    if R <= 0: return None
    if j >= 1 and R in uset: return [R]
    if j >= 2 and R in pairs: return list(pairs[R])
    if j >= 3:
        for u in units:
            if u >= R: break
            r = R - u
            if r in pairs: return [u] + list(pairs[r])
    if j >= 4:
        for (s, pr) in pairs.items():
            if s < R and (R - s) in pairs: return list(pr) + list(pairs[R - s])
    return None
say(f'sources: {sorted(wit)}; units below 2^44: {len(units)}; pair sums: {len(pairs)}')
for n in NL:
    found = None
    for n0 in sorted(wit, reverse=True):
        s = n - n0
        if s < 1: continue
        W = [u << s for u in wit[n0]]
        for j in (2, 3, 4):
            keep = W[:K - j] if K - j <= len(W) else W
            R = 2 ** n - 1 - sum(keep)
            if R <= 0 or R >= LIM: continue
            tail = solve(R, j)
            if tail:
                terms = keep + tail
                assert sum(terms) + 1 == 2 ** n and all(t > 0 for t in terms)
                found = (n0, s, j, terms); break
        if found: break
    if found:
        n0, s, j, terms = found
        def fmt(u):
            a = 0
            while u % 2 == 0: u //= 2; a += 1
            b = 0
            while u % 3 == 0: u //= 3; b += 1
            return f'2^{a}*3^{b}'
        say(f'n {n}: {len(terms)}-term witness from n = {n0} shifted by 2^{s}, last {j} terms repaired: ' + ' '.join(fmt(u) for u in sorted(terms, reverse=True)) + f'; exact sum 1 + ... = 2^{n}: True; distinct terms {len(set(terms)) == len(terms)}')
    else:
        say(f'n {n}: no {K}-term witness from shift-and-repair')
open(OUT, 'w').write('\n'.join(out) + '\n')
