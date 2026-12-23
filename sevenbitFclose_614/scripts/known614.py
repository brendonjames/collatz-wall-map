"""Build 614: positive lethal control for stages E and F.  For each of the 14 census solutions with a >= 1 that have one or two
bits >= 18 (613's trit census), run the FULL slice that contains it (its bits <= 17 fixed, NF = number of bits >= 18 free, every
cell of the pinned parity) through 581's sieve, then 611's cheap teeth with 286721 first.  A genuine solution must come out of 241
as a state (trits mod 135 * 2^16, bits mod 480) and stay ALIVE through every tooth.  Also records every other state the slice lets out.
usage: known614.py BIN CENSUS.json OUT.jsonl"""
import sys, os, json, subprocess, itertools, math, time
sys.dont_write_bytecode = True
from sympy import primerange, n_order
BIN, CJ, OUT = sys.argv[1:4]
MM = 5 * 17 * 257 * 65537; T = 18; X = 480; M = 135 * 2 ** 16
def line(tag, E, m): return f'{tag} {m} {E % (1 << T)} {E % MM} {E % 41} {E % 193} {E % 97} {E % 414721} {E % 23041} {E % 241}\n'
def mask_for(fixed, NF): q = sum(x & 1 for x in fixed); return sum(1 << n for n in range(NF + 1) if (q + n) in (2, 5))
def cp_for(E): return 1 if ((E - 3) // 2) % 4 >= 2 else 0
def cands(NF):
    c = []
    for p in primerange(7, 3 * 10 ** 7):
        if pow(2, X * 840, p) != 1: continue
        o2 = n_order(2, p); m2 = (X * o2 // math.gcd(X, o2)) // X
        if m2 > 8: continue
        o3 = n_order(3, p); m3 = (M * o3 // math.gcd(M, o3)) // M
        if m3 > 8: continue
        c.append((m2 ** NF * m3 ** 3, p, o2, o3))
    c.sort(); return [x for x in c if x[1] == 286721] + [x for x in c if x[1] != 286721]
def survivors(bits, trits, E, p, o2, o3):
    L2 = X * o2 // math.gcd(X, o2); L3 = M * o3 // math.gcd(M, o3)
    bl = [[pow(2, x + X * t, p) for t in range(L2 // X)] for x in bits]; tl = [[pow(3, e + M * t, p) for t in range(L3 // M)] for e in trits]
    right = {}
    for combo in itertools.product(*tl):
        v = sum(combo) % p; right[v] = right.get(v, 0) + 1
    return sum(right.get((E + sum(combo)) % p, 0) for combo in itertools.product(*bl))
C = {1: cands(1), 2: cands(2)}
sols = [r for r in json.load(open(CJ))['solutions'] if r['a'] >= 1 and r['hi'] in (1, 2)]
done = set()
if os.path.exists(OUT): done = {json.loads(l)['N'] for l in open(OUT) if l.strip()}
for r in sols:
    if r['N'] in done: continue
    fixed = [x for x in r['bits'] if x < 18]; free = [x for x in r['bits'] if x >= 18]; NF = len(free)
    E = 1 + sum(2 ** x for x in fixed); m = mask_for(fixed, NF); cp = cp_for(E); t0 = time.time()
    out = subprocess.run([BIN, '3', str(NF), str(T), '0', str(cp), 'batch'], input=line(f'N{r["N"]}', E, m), capture_output=True, text=True, check=True).stdout
    J = [l for l in out.splitlines() if l.startswith('JOB')][0]; S = [l for l in out.splitlines() if 'STATE' in l]
    want_e = sorted(t % M for t in (r['a'], r['b'], r['c'])); want_x = sorted(x % X for x in free)
    states = []; own = False
    for l in S:
        t = l.split(); t = t[t.index('STATE'):]
        e = sorted(int(v) for v in t[1].split('=')[1].split(',')); x = sorted(int(v) for v in t[3].split('=')[1].split(','))
        trail = []; alive = True
        for c in C[NF]:
            if c[0] > 3 * 10 ** 6: break
            n = survivors(x, e, E, c[1], c[2], c[3]); trail.append(f'{c[1]}:{n}')
            if n == 0: alive = False; break
        is_own = e == want_e and x == want_x; own |= is_own and alive
        states.append(dict(e=e, x=x, alive=alive, own=is_own, ntried=len(trail), last=trail[-1:]))
    rec = dict(N=r['N'], abc=[r['a'], r['b'], r['c']], bits=r['bits'], stage=r['stage'], E=E, NF=NF, mask=m, cp=cp, job=J, nstates=len(S), states=states, own_alive=own,
               others_alive=sum(s['alive'] and not s['own'] for s in states), t=round(time.time() - t0, 1))
    with open(OUT, 'a') as fo: fo.write(json.dumps(rec) + '\n')
    print(f'{r["stage"]} N = {r["N"]} = 3^{r["a"]} + 3^{r["b"]} + 3^{r["c"]}, bits {r["bits"]}: slice E = {E}, NF {NF}; {len(S)} states past 241; own state alive: {own}; other states alive: {rec["others_alive"]}  [{rec["t"]}s]', flush=True)
