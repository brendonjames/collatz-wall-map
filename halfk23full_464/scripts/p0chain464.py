# Build 464 P0: the birth rooms are one chain.
# Cell-top dynamics (half-open, bottom pinned at 0): letter 0: x -> min(3x, 1)/2; letter 1 (legal iff 3x > 1): x -> (3x - 1)/2.
# If 3x >= 1, letter 0 resets x to 1/2. If 3x < 1, letter 0 gives 3x/2 and letter 1 kills. So every reachable state is
# g_j = the j-th point of the chain from 1/2 that takes letter 1 whenever it is legal: g_{j+1} = (3 g_j - a_j)/2, a_j = [3 g_j > 1].
# Transition rules (exact): from g_j with a_j = 1: letter 0 -> g_0, letter 1 -> g_{j+1}; with a_j = 0: letter 0 -> g_{j+1}, letter 1 dies.
# Counting words from g_0: f_n = 1 + sum_{i<n} a_i f_{n-1-i}; sum_i a_i (2/3)^(i+1) = 1 (the chain unrolled), so by the renewal theorem
#   C(1/2) = lim f_n (2/3)^n = 3 / M,  M = sum_i (i+1) a_i (2/3)^(i+1);   C(g_j) = C(1/2) * sum_{i>=j} a_i (2/3)^(i-j+1).
# Under the measured birth law share(g_j) = (1/3)(2/3)^j, the mean of C over births is exactly 1:
#   sum_j (1/3)(2/3)^j C(g_j) = C(1/2) * M / 3 = 1.
# usage: python3 -I -B p0chain464.py BIRTHS_FILE OUT
import sys
sys.dont_write_bytecode = True
from fractions import Fraction as Fr
from mpmath import mp, mpf
mp.dps = 60
BF, OUT = sys.argv[1], sys.argv[2]
out = []
def say(s): out.append(s); print(s, flush=True)
J = 400
g = [Fr(1, 2)]; a = []
for j in range(J):
    x = g[-1]; aj = 1 if 3 * x > 1 else 0; a.append(aj); g.append((3 * x - aj) / 2)
say('P0.C the chain from 1/2 (letter 1 whenever legal): ' + ', '.join(str(x) for x in g[:14]) + ', ...')
say('   digits a_j: ' + ''.join(map(str, a[:80])))
S = sum(Fr(aj) * Fr(2, 3) ** (i + 1) for i, aj in enumerate(a))
say(f'   sum a_i (2/3)^(i+1) over the first {J} terms = 1 - {float(1 - S):.3e} (the tail is < 3 (2/3)^{J})')
M = mpf(0)
for i, aj in enumerate(a):
    if aj: M += (i + 1) * (mpf(2) / 3) ** (i + 1)
tail = (J + 4) * 3 * (mpf(2) / 3) ** (J + 1)
c0 = 3 / M
say(f'   M = sum (i+1) a_i (2/3)^(i+1) = {mp.nstr(M, 30)}  (tail < {mp.nstr(tail, 3)})')
say(f'   C(1/2) = 3/M = {mp.nstr(c0, 30)}   (334 / 438: c_open = 1.5510452; 438 C2 at depth 50: 1.5510451964)')
# brute-force check of the renewal recursion vs direct word counting
def Nn(x, n, memo={}):
    if n == 0: return 1
    if (x, n) in memo: return memo[(x, n)]
    v = Nn(min(3 * x, Fr(1)) / 2, n - 1)
    if 3 * x > 1: v += Nn((3 * x - 1) / 2, n - 1)
    memo[(x, n)] = v; return v
f = [1]
for n in range(1, 61): f.append(1 + sum(a[i] * f[n - 1 - i] for i in range(n)))
say(f'   renewal recursion f_n = 1 + sum a_i f_(n-1-i) equals direct word counts N_n(1/2) for n <= 60: {all(f[n] == Nn(Fr(1, 2), n) for n in range(61))}')
say(f'   f_60 (2/3)^60 = {float(Fr(f[60]) * Fr(2, 3) ** 60):.10f}')
cj = [c0 * sum(a[i] * (mpf(2) / 3) ** (i - j + 1) for i in range(j, J)) for j in range(30)]
say('   C(g_j) for j = 0..11: ' + ', '.join(mp.nstr(c, 7) for c in cj[:12]))
mean = sum((mpf(1) / 3) * (mpf(2) / 3) ** j * cj[j] for j in range(30)) + 0
say(f'   sum_j (1/3)(2/3)^j C(g_j) (j < 30 only) = {mp.nstr(mean, 12)}; in full it is C(1/2) M / 3 = {mp.nstr(c0 * M / 3, 12)} exactly 1')
# the measured birth law
rows = [l.split() for l in open(BF) if l.startswith('B')]
pos = {x: i for i, x in enumerate(g)}
for W in (13, 16, 19):
    xs = [(int(c), Fr(int(X, 16), 1 << 300)) for w, c, X in [r[1:] for r in rows] if int(w) == W]
    tot = sum(c for c, _ in xs); off = sum(c for c, x in xs if x not in pos)
    dev = max(abs(c / (tot * Fr(1, 3) * Fr(2, 3) ** pos[x]) - 1) for c, x in xs if x in pos and pos[x] <= 8)
    meanC = sum(c * cj[pos[x]] for c, x in xs if pos[x] < 30) / tot
    say(f'   births of weight {W}: {tot}; off-chain births {off}; deepest room j = {max(pos[x] for c, x in xs)}; max |share/((1/3)(2/3)^j) - 1| over j <= 8: {float(dev):.2e}; mean C over births {mp.nstr(meanC, 8)}')
open(OUT, 'w').write('\n'.join(out) + '\n')
