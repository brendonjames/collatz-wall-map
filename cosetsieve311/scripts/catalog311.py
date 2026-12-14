"""Build 311 P0.1: the cyclotomic coset-lens catalog.
For every d dividing 432 or 576, factor Phi_d(3) far enough to list every prime factor G < 2^62:
  (1) trial division by the candidates G = 1 + d*t (any prime factor G not dividing d has G = 1 mod d) up to TRIAL,
  (2) full sympy factorint when the cofactor is small, otherwise ECM with a time budget.
Then verify the law: every prime G | Phi_d(3) with G not dividing d has ord_G(3) = d exactly and G = 1 (mod d).
For each G record ord_G(2) with its 2- and 3-valuations.
usage: python3 -I catalog311.py OUTFILE BUDGET_PER_D_SECONDS"""
import sys, time, json, signal
from sympy import cyclotomic_poly, divisors, isprime, factorint, totient
from sympy.abc import x
from sympy.ntheory import ecm
from sympy.ntheory.residue_ntheory import n_order

OUT, BUD = sys.argv[1], float(sys.argv[2])
LIM = 2 ** 62
lines = []
def log(s):
    print(s, flush=True); lines.append(s)
    open(OUT, 'w').write('\n'.join(lines) + '\n')
def vp(n, p):
    c = 0
    while n % p == 0: n //= p; c += 1
    return c

class TO(Exception): pass
def handler(sig, frm): raise TO()
signal.signal(signal.SIGALRM, handler)

ds = sorted(set(divisors(432)) | set(divisors(576)))
catalog = {}
for d in ds:
    N = int(cyclotomic_poly(d, x).subs(x, 3)); assert N == int(cyclotomic_poly(d, 3))
    t0 = time.time(); found = {}; rest = N
    # exceptional primes: those dividing d (only 2 can occur, at d = 2^j)
    for q in (2, 3):
        while rest % q == 0: found[q] = found.get(q, 0) + 1; rest //= q
    # (1) trial division along the progression 1 + d t
    TRIAL = 10 ** 7 if d >= 16 else 10 ** 6
    G = 1 + d
    while G <= TRIAL and rest > 1:
        if rest % G == 0:
            while rest % G == 0: found[G] = found.get(G, 0) + 1; rest //= G
        G += d
    status = 'complete'
    # (2) the cofactor
    stack = [rest] if rest > 1 else []; cur = 1
    signal.alarm(int(BUD))
    try:
        while stack:
            m = stack.pop(); cur = m
            if m == 1: continue
            if isprime(m): found[m] = found.get(m, 0) + 1; continue
            if m.bit_length() <= 130:
                for p, e in factorint(m).items(): found[p] = found.get(p, 0) + e
                continue
            cur = m
            fs = ecm(m, B1=50000, B2=5000000, max_curve=400, seed=d)
            fs = sorted(fs)
            # ecm returns the set of prime factors it found; peel them
            mm = m
            for p in fs:
                while mm % p == 0: found[p] = found.get(p, 0) + 1; mm //= p
            if mm > 1: stack.append(mm)
            cur = 1
    except TO:
        status = 'partial'
        stack_left = [m for m in stack] + ([cur] if cur not in stack else [])
    except ValueError:
        status = 'partial'
        stack_left = stack + [cur]
    signal.alarm(0)
    left = [] if status == 'complete' else [m for m in stack_left if m > 1]
    # verify the law and tabulate
    rows = []
    for G in sorted(found):
        if G in (2, 3):
            rows.append(dict(G=G, exp=found[G], exceptional=True)); continue
        assert isprime(G)
        o3 = int(n_order(3, G)); assert o3 == d, (d, G, o3)
        assert (G - 1) % d == 0
        if G < LIM:
            o2 = int(n_order(2, G))
            rows.append(dict(G=G, exp=found[G], o3=o3, o2=o2, v2=vp(o2, 2), v3=vp(o2, 3),
                             v3G1=vp(G - 1, 3), smooth23=(o2 == 2 ** vp(o2, 2) * 3 ** vp(o2, 3))))
        else:
            rows.append(dict(G=G, exp=found[G], o3=o3, big=True, digits=len(str(G)), v3G1=vp(G - 1, 3)))
    # product check
    prod = 1
    for G, e in found.items(): prod *= G ** e
    for m in left: prod *= m
    assert prod == N
    catalog[d] = dict(phi=int(totient(d)), digits=len(str(N)), v3_Phi=vp(N, 3), status=status,
                      unfactored=[dict(digits=len(str(m)), composite=not isprime(m)) for m in left], primes=rows)
    small = [r for r in rows if not r.get('exceptional') and not r.get('big')]
    log(f'd={d:3d} phi={int(totient(d)):3d} Phi_d(3) has {len(str(N))} digits, v3={vp(N,3)}, {status} '
        f'({time.time()-t0:.1f}s){" unfactored cofactor digits " + str([len(str(m)) for m in left]) if left else ""}')
    for r in rows:
        if r.get('exceptional'): log(f'      exceptional prime {r["G"]}^{r["exp"]} (divides d)')
        elif r.get('big'): log(f'      G ({r["digits"]} digits) > 2^62, ord_3 = {d}')
        else: log(f'      G = {r["G"]}  ord_3 = {r["o3"]}  ord_2 = {r["o2"]}  v2 = {r["v2"]}  v3 = {r["v3"]}  v3(G-1) = {r["v3G1"]}'
                  f'{"  {2,3}-smooth" if r["smooth23"] else ""}')
json.dump({str(k): v for k, v in catalog.items()}, open(OUT.replace('.txt', '.json'), 'w'), indent=1, default=str)
log('LAW: every prime G | Phi_d(3) with G not dividing d has ord_G(3) = d and G = 1 mod d -- asserted on every prime found.')
