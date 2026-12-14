"""Build 282 E2: the #406 forbidden-borrow automaton on v = 2^(n-1), 2v = 2^n."""
import sys, os, re, itertools
from fractions import Fraction
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common282 import *
out = []
def log(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)

log('# E2.1 the 18 transitions (b_j, d_(j-1), d_j) -> (b_(j+1), e_j) of 3v - v = 2v')
keep = []
for bj in (0, 1):
    for p in range(3):
        for d in range(3):
            x = p - d - bj; nb = 1 if x < 0 else 0; e = x + 3*nb
            tag = 'KEEP' if e != 2 else 'delete (e=2)'
            log(f'  b={bj} d_prev={p} d={d} -> b\'={nb} e={e}   {tag}')
            if e != 2: keep.append((bj, p, d, nb, e))
log(f'  surviving pairs from b=0: {sum(1 for k in keep if k[0]==0)} of 9; from b=1: {sum(1 for k in keep if k[0]==1)} of 9')
st = [(s, p) for s in (0, 1) for p in range(3)]
Mx = np.zeros((6, 6), dtype=np.int64)
for (bj, p, d, nb, e) in keep: Mx[st.index((nb, d)), st.index((bj, p))] += 1
ev = max(abs(np.linalg.eigvals(Mx.astype(float))))
log(f'  6x6 transfer matrix on (borrow, previous trit):\n{Mx}\n  spectral radius = {ev:.12f}')
assert abs(ev - 2) < 1e-9
# exact: characteristic polynomial
import sympy as sp
x = sp.symbols('x'); cp = sp.Matrix(Mx.tolist()).charpoly(x).as_expr()
log(f'  characteristic polynomial: {sp.factor(cp)}  -> largest root exactly 2')

log('# E2.1b the language read off the surviving transitions')
log('  from b=0: plateau (d=p) and step down by 1 are allowed; step up by 1 is forbidden; only up-step allowed is 0 -> 2 (turns borrow ON).')
log('  from b=1: plateau forbidden, up impossible from 2, so the borrow switches OFF at once: every borrow run has length exactly 1.')
log('  => 2^n is in C3  <=>  2^(n-1), written MSB-first with a leading 0, splits into blocks "0" and "0 1^a 2" (a >= 0).')
pat = re.compile(r'^(0|01*2)*$')
def inL(v): return bool(pat.match('0' + ''.join(str(t) for t in reversed(digits(v, 3)))))
def inC3(v): return all(t < 2 for t in digits(v, 3))
cnt = 0
for v in range(1, 3**12):
    assert inL(v) == inC3(2*v); cnt += 1
log(f'  checked: v in language <=> 2v has only trits 0,1, for every v < 3^12 ({cnt} values)')
for n in range(1, 3001):
    assert inL(2**(n-1)) == inC3(2**n)
    if inC3(2**n):
        v = 2**(n-1); twos = digits(v, 3).count(2)
        assert B(v, 3) == twos and S(2**n, 3) == 2*twos
        log(f'  n={n}: 2^(n-1) = {"".join(str(t) for t in reversed(digits(v,3)))}_3, #2s = {twos} = B3, weight(2^n) = {S(2**n,3)}')
log('  For 2^n in C3: B3(2^(n-1)) = number of 2s in 2^(n-1), and weight(2^n) = 2*(number of 2s). (n <= 3000)')
log('  Counting: blocks of length 1 and a+2 give 1/(1 - z - z^2/(1-z)) with pole at z = 1/2: growth exactly 2. Matches lambda = 2.')
log('  Build 281 weight floor >= 8 for n > 8  =>  2^(n-1) must carry at least 4 twos, each one an isolated borrow (0 below it, then 1s or a 0 above).')

log('# E2.2 k halvings back: v = 2^(n-k) with 2^k v in C3 (exact automata by product construction)')
# state after reading low trits of v: the carry state of the multiplication by 2^k  (carry < 2^k)
for k in range(1, 7):
    m = 2**k
    # carry automaton: (carry c, trit d) -> out = (m d + c) % 3, carry' = (m d + c)//3; keep out in {0,1}
    carries = range(m)
    T = np.zeros((m, m), dtype=object)
    for c in carries:
        for d in range(3):
            o = (m*d + c) % 3; c2 = (m*d + c)//3
            if o < 2: T[c2, c] += 1
    Tf = np.array(T, dtype=float); lam = max(abs(np.linalg.eigvals(Tf)))
    # count v < 3^D with 2^k v in C3, compare 2^D / 2^k ... exact brute for small D
    D = 11
    brute = sum(1 for v in range(1, 3**D) if inC3(m*v))
    # same count from the automaton: run D trits then flush carries with zero trits
    vec = np.zeros(m, dtype=object); vec[0] = 1
    for _ in range(D): vec = T.dot(vec)
    tot = 0
    for c in range(m):
        cc = c; ok = True
        while cc:
            if cc % 3 == 2: ok = False; break
            cc //= 3
        if ok: tot += vec[c]
    assert tot - 1 == brute
    log(f'  k={k}: carry states {m}, growth {lam:.9f}; #(v < 3^{D}: 2^{k} v in C3) = {brute}  (2^{D}={2**D}; ratio {brute/2**D:.4f})')
log('  Growth stays exactly 2 for every k: going further back only thins the set by a bounded factor, it never changes the exponent.')
open(os.path.join(os.path.dirname(__file__), '..', 'raw', 'E2.txt'), 'w').write('\n'.join(out) + '\n')
