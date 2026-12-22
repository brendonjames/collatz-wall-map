"""Build 581: seven-bit weight 3, a >= 1 branch, STAGE B.
    1 + 2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c,  1 <= f < g < ... < k,  1 <= a <= b <= c.
550 closed stage A (all six bits >= 18).  So every solution has f <= 17.  Stage B: f <= 17 fixed, the other FIVE bits free and >= 18:
    E = 1 + 2^f,   3^a + 3^b + 3^c - E = 2^g + ... + 2^k   (five powers, exponents >= 18).
Pins (PROVED by hand, re-derived by brute force in the verifier):
  mod 8: powers of 3 are 1 (even exponent) or 3 (odd) mod 8, so the right side is 3 + 2 o3 mod 8 (o3 = odd trit count);
         the left side is 1 + 2^f mod 8 (free bits >= 18 vanish): f = 1 -> 3 -> o3 = 0; f = 2 -> 5 -> o3 = 1; f >= 3 -> 1 -> o3 = 3.
         With o3 = 3 two trits are odd (cells: odd pairs, CP = 1); with o3 in {0, 1} two trits are even (cells: even pairs, CP = 0).
         A cell is an unordered pair of two of the three trits mod 2^16; the third is forced by the 2-adic log, so one parity class suffices.
  mod 3 (a >= 1): the right side is 0; 2^x = (-1)^x, so 1 + (#even - #odd) over the six non-zero bits = 7 - 2 #odd = 0 mod 3,
         i.e. #odd in {2, 5}; with q = f mod 2 the free odd count n must have q + n in {2, 5}  (the sieve MASK).
Each slice goes through sieve581 (= 550's sieve, verbatim: locks 65537, 257, 5, 17, 41, 193; clock 480; 97 + 414721; 23041; 241).
Every state that passes 241 goes to the cheap-teeth killer (550's straggler method): primes whose 2- and 3-clocks nearly divide the
state's clocks (480 for bits, 135 * 2^16 for trits), so each exponent has <= 8 lifts; a state with 0 lift tuples at a prime is dead.
usage: stageB581.py BIN OUTDIR [slices, default 1..17]"""
import sys, os, subprocess, time, itertools, math, json
sys.dont_write_bytecode = True
from sympy import primerange, n_order
BIN = sys.argv[1]; OUT = sys.argv[2]; FS = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else list(range(1, 18))
MM = 5 * 17 * 257 * 65537; T = 18; NF = 5; X = 480; M = 135 * 2 ** 16
os.makedirs(OUT, exist_ok=True)
log = []; say = lambda s: (log.append(s), print(s, flush=True))
def mask_for(f): return sum(1 << n for n in range(NF + 1) if ((f & 1) + n) in (2, 5))
def cp_for(f): return 0 if f in (1, 2) else 1
def line(tag, E, m): return f'{tag} {m} {E % (1 << T)} {E % MM} {E % 41} {E % 193} {E % 97} {E % 414721} {E % 23041} {E % 241}\n'
res = {'jobs': {}, 'states': []}
T0 = time.time()
if os.environ.get('TEETH_ONLY') == '1':   # resume: slices already in the JSON, only the teeth step is redone
    res = json.load(open(os.path.join(OUT, 'E1_stageB_slices.json'))); res['jobs'] = {int(k): v for k, v in res['jobs'].items()}; res['states'] = []
    log = open(os.path.join(OUT, 'E1_stageB_slices.txt')).read().rstrip('\n').split('\n')
for cp in ((1, 0) if os.environ.get('TEETH_ONLY') != '1' else ()):
    fs = [f for f in FS if cp_for(f) == cp]
    if not fs: continue
    for f in fs:   # one process per slice so a capped run keeps every finished slice
        E = 1 + 2 ** f; m = mask_for(f); t0 = time.time()
        r = subprocess.run([BIN, '3', str(NF), str(T), '0', str(cp), 'batch'], input=line(f'F{f}', E, m), capture_output=True, text=True, check=True).stdout
        J = [l for l in r.splitlines() if l.startswith('JOB')][0]; S = [l for l in r.splitlines() if 'STATE' in l]
        res['jobs'][f] = dict(E=E, mask=m, cp=cp, job=J, states=S, t=round(time.time() - t0, 1))
        say(f'slice f = {f:2d}: E = 1 + 2^{f}, mask {m}, cells {"odd" if cp else "even"} pairs; {J}; {len(S)} states past 241  [{time.time() - t0:.0f}s]')
        json.dump(res, open(os.path.join(OUT, 'E1_stageB_slices.json'), 'w'), indent=1)
        open(os.path.join(OUT, 'E1_stageB_slices.txt'), 'w').write('\n'.join(log) + '\n')
# cheap teeth on every state
cand = []
for p in primerange(7, 3 * 10 ** 7):
    if pow(2, X * 840, p) != 1: continue
    o2 = n_order(2, p); L2 = X * o2 // math.gcd(X, o2); m2 = L2 // X
    if m2 > 8: continue
    o3 = n_order(3, p); L3 = M * o3 // math.gcd(M, o3); m3 = L3 // M
    if m3 > 8: continue
    cand.append((m2 ** NF * m3 ** 3, p, o2, o3))
cand.sort()
def survivors(bits, trits, E, p, o2, o3):
    L2 = X * o2 // math.gcd(X, o2); L3 = M * o3 // math.gcd(M, o3)
    bl = [[pow(2, x + X * t, p) for t in range(L2 // X)] for x in bits]; tl = [[pow(3, e + M * t, p) for t in range(L3 // M)] for e in trits]
    right = {}
    for combo in itertools.product(*tl):
        v = sum(combo) % p; right[v] = right.get(v, 0) + 1
    return sum(right.get((E + sum(combo)) % p, 0) for combo in itertools.product(*bl))
seen = set()
for f, j in sorted(res['jobs'].items()):
    for l in j['states']:
        t = l.split(); t = t[t.index('STATE'):]   # batch lines carry the slice tag first
        e = tuple(sorted(int(v) for v in t[1].split('=')[1].split(','))); x = tuple(int(v) for v in t[3].split('=')[1].split(','))
        assert int(t[2].split('=')[1]) == M
        key = (f, e, x)
        if key in seen: continue
        seen.add(key); trail = []; alive = True
        for c in cand:
            if c[0] > 3 * 10 ** 6: break
            n = survivors(x, e, j['E'], c[1], c[2], c[3]); trail.append(f'{c[1]}:{n}')
            if n == 0: alive = False; break
        res['states'].append(dict(f=f, e=e, x=x, alive=alive, trail=trail))
        say(f'  state f = {f} e = {e} x = {x}: {"ALIVE" if alive else "DEAD"} after {len(trail)} primes ({" ".join(trail[-3:])})')
say(f'stage B: {len(res["jobs"])} slices, {sum(len(j["states"]) for j in res["jobs"].values())} state lines past 241, {len(seen)} distinct states, alive after the cheap teeth: {sum(s["alive"] for s in res["states"])}; wall {time.time() - T0:.0f}s')
json.dump(res, open(os.path.join(OUT, 'E1_stageB_slices.json'), 'w'), indent=1)
open(os.path.join(OUT, 'E1_stageB_slices.txt'), 'w').write('\n'.join(log) + '\n')
