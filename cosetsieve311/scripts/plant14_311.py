"""Build 311 P0.2b: planted c*2^n weight-14 solutions through the E2 tail pipeline (base 48 -> lift 144 + coset A -> lift 432 + coset B).
Plant: j >= 21, twelve further exponents in (j, 431], X = 1 + 3^j + sum, n = v2(X), c = X / 2^n (odd, prime to every lens prime).
The engine is run with the plant's own n-class (t2 = n mod 2^A, n3 = n), since a plant cannot have n = 0 mod 3^20.
Required: the true residues mod 48 are a base survivor; the true lift mod 144 is in the exact lift list and passes coset A;
the true lift mod 432 passes coset B.  usage: python3 -I plant14_311.py NPLANTS SEED"""
import sys, os, random, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w14tail311 as W
NP, SEED = int(sys.argv[1]), int(sys.argv[2]); rnd = random.Random(SEED)
OUT = []
def log(x): print(x, flush=True); OUT.append(x)
T = W.Tail(14, 1, log=lambda *a: None)
lens = set(T.P) | set(T.ex) | {G for G, _ in T.GA + T.GB}
from mitm285 import base_survivors
ok = 0; draws = 0
while ok < NP:
    draws += 1
    j = rnd.randint(21, 120)
    xs = sorted(rnd.sample(range(j + 1, 432), 12))
    X = 1 + 3 ** j + sum(3 ** x for x in xs)
    n = (X & -X).bit_length() - 1
    if n < 6: continue
    c = X >> n
    if any(c % l == 0 for l in lens): continue
    T.c = c
    cls = (n % 2 ** T.A2, n, T.A2)
    K = 1 + 3 ** j; e = T.e
    k1p = [l for l in e.primes if e.M1 % l == 0]; k2p = [l for l in e.primes if e.M2 % l == 0]
    t1 = W.crt(k1p, e.J, cls, K, c, T.POOL); t2 = W.crt(k2p, 0, cls, K, c, T.POOL)
    t0 = time.time()
    surv, over = base_survivors(e, t1, t2, 12, 300000)
    u = tuple(sorted(x % 48 for x in xs))
    in_base = u in surv
    # true lift mod 144, in the order of u
    order = sorted(range(12), key=lambda i: xs[i] % 48)
    x144 = tuple(xs[i] % 144 for i in order); x432 = [xs[i] % 432 for i in order]
    tx = W.crt(T.ex, 0, cls, K, c, T.POOL)
    lifts = W.lift_solutions(u, 48, 144, tx, 37 * 19)
    in_lift = x144 in set(lifts)
    # coset tests with the plant's exact n class
    m3 = 3 ** W.EFOLD; A = T.A2
    n0 = n % (2 ** A * m3)
    from math import gcd
    Mn = 2 ** A * m3
    tA = [(G, pow(c * pow(2, n0, G) % G, -1, G), o2 // gcd(Mn, o2)) for G, o2 in T.GA]
    tB = [(G, pow(c * pow(2, n0, G) % G, -1, G), o2 // gcd(Mn, o2)) for G, o2 in T.GB]
    kills = {}
    aA = W.alive(K, list(x144), tA, kills); aB = W.alive(K, x432, tB, kills)
    good = in_base and in_lift and aA and aB
    ok += 1
    log(f'plant W=14: j={j} exps={xs} n={n} c ({c.bit_length()} bits): base survivors {len(surv)} (true present {in_base}), '
        f'144-lifts {len(lifts)} (true present {in_lift}), coset A {aA}, coset B {aB}  [{time.time()-t0:.0f}s]')
    assert good, ('PLANT KILLED', kills)
log(f'planted weight-14 tail: {ok}/{ok} survive ({draws} draws)')
open(os.path.join(W.RAW, 'P0_plant_w14.txt'), 'w').write('\n'.join(OUT) + '\n')
