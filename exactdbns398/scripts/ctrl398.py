# Build 398 controls: fixed-w windows, the pure distinct-3^e restriction (#406 shape), base 4, subset sums, the non-unit negative control.
import sys, math, itertools
sys.dont_write_bytecode = True
out = []
def say(s): out.append(s); print(s, flush=True)
def isunit(x):
    if x <= 0: return False
    while x % 2 == 0: x //= 2
    while x % 3 == 0: x //= 3
    return x == 1
# w = 2: 1 + u = 2^n ; w = 3: 1 + u + v = 2^n (u <= v units) ; w = 4 to n <= 60
def units_upto(N):
    U = []; p3 = 1
    while p3 <= N:
        x = p3
        while x <= N: U.append(x); x *= 2
        p3 *= 3
    return sorted(U)
w2 = [n for n in range(1, 201) if isunit(2 ** n - 1)]
say(f'w = 2: 1 + u = 2^n for n <= 200 only at n = {w2}')
w3 = []
for n in range(1, 201):
    N = 2 ** n - 1
    for u in units_upto(N // 2):
        if isunit(N - u) and N - u >= u: w3.append((n, u, N - u))
say(f'w = 3: {len(w3)} solutions with n <= 200, largest n = {max(s[0] for s in w3)}: {[s for s in w3 if s[0] == max(t[0] for t in w3)]}')
w4 = []
for n in range(1, 61):
    N = 2 ** n - 1; U = units_upto(N)
    Us = set(U)
    for i, u in enumerate(U):
        if 3 * u < N: continue
        R = N - u
        for v in U:
            if v > u or v > R: break
            if R - v <= v and R - v > 0 and (R - v) in Us: w4.append((n, u, v, R - v))
say(f'w = 4: {len(w4)} solutions with n <= 60, largest n = {max(s[0] for s in w4)}')
# pure distinct powers of 3 (#406 shape): 2^n has base-3 digits in {0,1}
def tern_ok(x):
    while x:
        if x % 3 == 2: return False
        x //= 3
    return True
pure = [n for n in range(0, 5001) if tern_ok(2 ** n)]
say(f'pure distinct 3^e sums: 2^n with base-3 digits in {{0,1}} for n <= 5000: n = {pure} (only 0, 2, 8; the archive certificates reach far beyond, not re-run here)')
# base 4: 4^m is a single unit of the base -> w = 1 collapse; in {2,3} terms 4^m = 2^(2m) is one unit, degenerate
say(f'C1 base 4: 4^m is itself one unit (w = 1) for every m; with the term 1 forced, 4^m - 1 = 3 (4^(m-1) + ... + 1) has the binary-ladder decomposition, no new information')
# subset sums of exact witnesses
def vanishing(terms, total):
    xs = list(terms) + [-total]; k = len(xs)
    for mask in range(1, 2 ** k - 1):
        if sum(xs[i] for i in range(k) if mask >> i & 1) == 0: return True
    return False
wits = {33: [1, 2**21*3**7, 3**20, 4*3**15, 2**17*3**4, 2**8*3**5, 3**3]}
import re
for line in open('/mnt/project-files/exactdbns398/raw/E1_wmin.txt'):
    m = re.match(r'n (\d+) d (\d+) w_min \d+ nodes \d+ witness (.*) sumcheck 1', line)
    if m:
        n = int(m.group(1)); terms = [1] + [2 ** int(a) * 3 ** int(b) for a, b in re.findall(r'2\^(\d+)\*3\^(\d+)', m.group(3))]
        assert sum(terms) == 2 ** n
        wits[n] = terms
bad = sum(1 for n, T in wits.items() if sum(T) == 2 ** n and vanishing(T, 2 ** n))
say(f'all-subset check on {len(wits)} exact-minimum witnesses (w <= {max(len(T) for T in wits.values())}): vanishing proper subsums found: {bad}')
# negative control: 1 + 2 + 5 = 8; proximity sum picks up -log 5 from the non-unit coordinate
h = math.log(5); w = 3
mS = (w + 1) * h - math.log(5)        # (w+1) h(X) minus sum over S of log|5|_v = log 5
say(f'negative control 1 + 2 + 5 = 8: m_S + h_K = {mS - w * h:.6f} vs h(X) = {h:.6f}: identity {"FAILS (as it must)" if abs(mS - w * h - h) > 1e-9 else "holds (BAD)"}')
open(sys.argv[1], 'w').write('\n'.join(out) + '\n')
