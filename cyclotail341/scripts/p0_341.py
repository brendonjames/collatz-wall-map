"""Build 341 P0.
P0.1 cyclic carry-drop lemma: N = sum of w powers of 3 (repeats allowed), X = N mod (3^L - 1) taken in [1, 3^L - 1] (N > 0):
     S3(X) <= w and S3(X) = w mod 2.  10,000 random multisets, plus the exhaustive check for small L, w.
P0.2 tail divisibility, factorizations of 3^L - 1 (L = 18, 36, 54, 72, 108), 2-clocks, the 757 / 530713 coupling."""
import sys, os, random, json, itertools
sys.path.insert(0, os.path.dirname(__file__)); from lib341 import *
R = '/mnt/project-files/cyclotail341/raw/'
out = open(R + 'P0.txt', 'w')
def say(s=''): print(s, flush=True); out.write(s + '\n')
def canon(N, L):
    M = 3**L - 1; X = N % M
    return M if X == 0 else X
say('## P0.1 cyclic carry-drop lemma')
say('  Proof. Write N = sum_r 3^(e_r). Mod M = 3^L - 1, 3^e = 3^(e mod L), so N = sum_i c_i 3^i (i < L) with sum c_i = w, c_i >= 0.')
say('  While some c_i >= 3, replace 3 copies of 3^i by one copy of 3^((i+1) mod L): this preserves the value mod M (3*3^(L-1) = 3^L = 1)')
say('  and lowers sum c_i by exactly 2.  It stops (sum c_i strictly drops), leaving digits c_i in {0,1,2}: an integer Y in [0, M] with')
say('  Y = N mod M and S3(Y) = w - 2(#carries).  Y = 0 is impossible for N > 0 (sum c_i stays >= 1 when w >= 1, and Y = 0 needs all c_i = 0);')
say('  Y = M = 22..2 is the canonical value when M | N.  So X = Y, S3(X) <= w and S3(X) = w mod 2.  (PROVED)  Digits 2 in N are two copies.')
random.seed(341); fails = 0
for t in range(10000):
    L = random.choice([2, 3, 5, 7, 12, 18, 36, 72]); w = random.randint(1, 60)
    es = [random.randint(0, 5 * L) for _ in range(w)]
    N = sum(3**e for e in es); X = canon(N, L); s = S3(X)
    if not (s <= w and (s - w) % 2 == 0): fails += 1
say(f'  10,000 random multisets (L in 2..72, w <= 60, repeats allowed): {fails} failures')
fails = 0; cnt = 0
for L in (2, 3, 4):
    for w in range(1, 7):
        for es in itertools.combinations_with_replacement(range(3 * L), w):
            cnt += 1; X = canon(sum(3**e for e in es), L); s = S3(X)
            if not (s <= w and (s - w) % 2 == 0): fails += 1
say(f'  exhaustive L = 2..4, w = 1..6, exponents < 3L: {cnt} multisets, {fails} failures')
say('  Corollary (PROVED): for every n >= 1, S3(2^n mod (3^L - 1)) <= S3(2^n) with equal parity; for 2^n in C3 (digits 0/1), S3(2^n) = wt3(2^n).')
say()
say('## P0.2 tail divisibility (PROVED)')
say('  ord_(3^k)(2) = 2*3^(k-1) (2 is a primitive root mod 9, hence mod every 3^k).')
say('  (m, []):  2^n = 1 mod 3^(m+1)  <=>  2*3^m | n.')
say('  (j, [j]): 2^n = 1 + 3^j mod 3^(j+1)  =>  2^n = 1 mod 3^j and != 1 mod 3^(j+1)  =>  2*3^(j-1) | n and v3(n) = j - 1 exactly.')
say('            n mod 4 is NOT forced: n = 2*3^(j-1)*t, t odd gives n = 2 mod 4, t even gives 0 mod 4; both are kept below.')
bad = 0
for j in range(2, 12):
    M = 3**(j + 1)
    ns = [n for n in range(1, 2 * 3**j + 1) if (pow(2, n, M) - 1 - 3**j) % M == 0]
    for n in ns:
        if n % (2 * 3**(j - 1)) or v3(n) != j - 1: bad += 1
    say(f'  j = {j}: n in [1, 2*3^j] with 2^n = 1 + 3^j mod 3^(j+1): {ns[:4]}{"..." if len(ns) > 4 else ""}  (count {len(ns)}; mod 4: {sorted(set(x % 4 for x in ns))})')
say(f'  violations of 2*3^(j-1) | n, v3(n) = j-1: {bad}')
say()
say('## P0.2 factorizations of 3^L - 1 (each cyclotomic piece factored, product re-multiplied and checked)')
FACT = {}
for L in (18, 36, 54, 72, 108):
    F = factor_3L(L); o, per = ord2(F); FACT[L] = F
    say(f'  3^{L} - 1 = ' + ' * '.join(f'{p}^{e}' if e > 1 else str(p) for p, e in F.items()))
    say(f'     2-clocks: ' + ', '.join(f'{p}:{per[p]}' for p in per) + f';  ord of 2 mod odd part = {o} = 2^{(o & -o).bit_length()-1} * 3^{v3(o)} * {o // ((o & -o) * 3**v3(o))}')
json.dump({L: {str(p): e for p, e in F.items()} for L, F in FACT.items()}, open(R + 'P0_factorizations.json', 'w'), indent=1)
from sympy import n_order
say(f'  ord_757(2) = {n_order(2, 757)}, ord_530713(2) = {n_order(2, 530713)}, gcd = {gcd(n_order(2, 757), n_order(2, 530713))} = 27*7: the 7 is shared (coupling through n mod 7)')
# compare with 311 catalog
try:
    cat = json.load(open('/mnt/project-files/cosetsieve311/raw/P0_catalog.json'))
    say(f'  311 catalog loaded: keys {list(cat)[:6]} ...')
except Exception as e: say(f'  311 catalog: {e}')
