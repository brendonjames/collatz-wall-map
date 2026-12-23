"""Build 613: STAGE D probe driver = 611's stageC611.py with THREE fixed low bits f < g < h <= 17 (680 slices) and NF = 3 free bits >= 18.
E = 1 + 2^f + 2^g + 2^h; MASK: q + n in {2, 5} with q = odd count among f, g, h; CP from o3 = (E - 3)/2 mod 4 as in stage C.
Original docstring (611):
Build 611: seven-bit weight 3, a >= 1 branch, STAGE C (stageB581.py generalised from one fixed low bit to two).
    1 + 2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c,  1 <= f < g < h < i < j < k,  1 <= a <= b <= c.
550 closed stage A (all six bits >= 18) and 581 stage B (exactly one bit <= 17).  Stage C: f < g <= 17 fixed, the other FOUR bits free and >= 18:
    E = 1 + 2^f + 2^g,   3^a + 3^b + 3^c - E = 2^h + 2^i + 2^j + 2^k   (four powers, exponents >= 18).
Pins (same hand proofs as 581, one more fixed bit):
  mod 8: the right side is 3 + 2 o3 mod 8 (o3 = odd trit count), the left side is E mod 8, so o3 = (E - 3)/2 mod 4;
         o3 in {2, 3}: two trits are odd (cells: odd pairs, CP = 1); o3 in {0, 1}: two trits are even (even pairs, CP = 0).
  mod 3 (a >= 1): 1 + sum over the six non-zero bits of (-1)^x = 0 mod 3, i.e. #odd bits in {2, 5};
         with q = (f mod 2) + (g mod 2), the free odd count n must have q + n in {2, 5}  (the sieve MASK).
Each slice (f, g) goes through sieve611 (= sieve581.c = 550's sieve, byte for byte) with NF = 4; one JSON line per finished slice is appended to
OUT/stageC.jsonl and a restart skips finished slices.  States past 241 go to the cheap teeth (581's method); 286721 is tried FIRST
(596: its 2-clock reaches 2^7 and it killed the shadow ghosts of 177153 = 3 + 3 + 3^11 at stage B).
usage: stageC611.py BIN OUT.jsonl SLICE_LO SLICE_HI WALL_S     (slices numbered 0..135 in (f, g) lexicographic order)"""
import sys, os, subprocess, time, itertools, math, json
sys.dont_write_bytecode = True
from sympy import primerange, n_order
BIN, OUTJ, LO, HI, WALL = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
MM = 5 * 17 * 257 * 65537; T = 18; NF = 3; X = 480; M = 135 * 2 ** 16
SLICES = [(f, g, h) for f in range(1, 18) for g in range(f + 1, 18) for h in range(g + 1, 18)]; assert len(SLICES) == 680
def mask_for(f, g, h): q = (f & 1) + (g & 1) + (h & 1); return sum(1 << n for n in range(NF + 1) if (q + n) in (2, 5))
def cp_for(E): o3 = ((E - 3) // 2) % 4; return 1 if o3 >= 2 else 0
def line(tag, E, m): return f'{tag} {m} {E % (1 << T)} {E % MM} {E % 41} {E % 193} {E % 97} {E % 414721} {E % 23041} {E % 241}\n'
cand = []
for p in primerange(7, 3 * 10 ** 7):
    if pow(2, X * 840, p) != 1: continue
    o2 = n_order(2, p); L2 = X * o2 // math.gcd(X, o2); m2 = L2 // X
    if m2 > 8: continue
    o3 = n_order(3, p); L3 = M * o3 // math.gcd(M, o3); m3 = L3 // M
    if m3 > 8: continue
    cand.append((m2 ** NF * m3 ** 3, p, o2, o3))
cand.sort(); cand = [c for c in cand if c[1] == 286721] + [c for c in cand if c[1] != 286721]
def survivors(bits, trits, E, p, o2, o3):
    L2 = X * o2 // math.gcd(X, o2); L3 = M * o3 // math.gcd(M, o3)
    bl = [[pow(2, x + X * t, p) for t in range(L2 // X)] for x in bits]; tl = [[pow(3, e + M * t, p) for t in range(L3 // M)] for e in trits]
    right = {}
    for combo in itertools.product(*tl):
        v = sum(combo) % p; right[v] = right.get(v, 0) + 1
    return sum(right.get((E + sum(combo)) % p, 0) for combo in itertools.product(*bl))
done = set()
if os.path.exists(OUTJ):
    for l in open(OUTJ):
        if l.strip(): done.add(json.loads(l)['slice'])
T0 = time.time()
for si in range(LO, min(HI, 679) + 1):
    if si in done: continue
    if time.time() - T0 > WALL: print(f'WALL before slice {si}', flush=True); break
    f, g, h = SLICES[si]; E = 1 + 2 ** f + 2 ** g + 2 ** h; m = mask_for(f, g, h); cp = cp_for(E); t0 = time.time()
    r = subprocess.run([BIN, '3', str(NF), str(T), '0', str(cp), 'batch'], input=line(f'S{si}', E, m), capture_output=True, text=True, check=True).stdout
    J = [l for l in r.splitlines() if l.startswith('JOB')][0]; S = [l for l in r.splitlines() if 'STATE' in l]; ts = time.time() - t0
    states = []
    for l in S:
        t = l.split(); t = t[t.index('STATE'):]
        e = tuple(sorted(int(v) for v in t[1].split('=')[1].split(','))); x = tuple(int(v) for v in t[3].split('=')[1].split(','))
        assert int(t[2].split('=')[1]) == M
        trail = []; alive = True
        for c in cand:
            if c[0] > 3 * 10 ** 6: break
            n = survivors(x, e, E, c[1], c[2], c[3]); trail.append(f'{c[1]}:{n}')
            if n == 0: alive = False; break
        states.append(dict(e=e, x=x, alive=alive, trail=trail[-3:], ntried=len(trail)))
    rec = dict(slice=si, f=f, g=g, h=h, E=E, mask=m, cp=cp, job=J, nstates=len(S), states=states, alive=sum(s['alive'] for s in states), t_sieve=round(ts, 1), t=round(time.time() - t0, 1))
    with open(OUTJ, 'a') as fo: fo.write(json.dumps(rec) + '\n'); fo.flush(); os.fsync(fo.fileno())
    print(f'slice {si:3d} (f, g, h) = ({f:2d}, {g:2d}, {h:2d}): E = {E}, mask {m}, cp {cp}; {len(S)} states past 241, alive after teeth {rec["alive"]}  [{ts:.0f}s sieve, {rec["t"]:.0f}s total]', flush=True)
