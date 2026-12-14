"""Build 399: planted c != 1 co-weight s solutions  c 2^(n+1) + 1 + 2 sum_{z in Z} 3^z = 3^D  (|Z| = s), each run on the leaf (j, [j]) of its
first zero j with its own c (the engine works on c 2^(n+1)).  Each must stay ALIVE.  Then the real 2^8 padded to D = s + 4 walks its spine:
nodes (k, A_s cap [0, k]) for k = 3..s+3; all alive except the last (r = 0), which the all-padding relay lemma (193, 257) kills off-anchor."""
import sys, time, random, os
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/shadowray399/scripts')
import one_co399 as C
RAW = '/mnt/project-files/shadowray399/raw'
out = []
def say(s): print(s, flush=True); out.append(s)
S = C.S; tag = os.environ.get('TAG', 'hot')
for seed in range(1, 7):
    rnd = random.Random(399 + seed); lo = 2 if seed <= 3 else 14
    while True:
        D = rnd.randint(lo + S + 2, lo + S + 30); Z = sorted(rnd.sample(range(lo, D), S))
        X = 3 ** D - 1 - 2 * sum(3 ** z for z in Z); v = C.E.vp(X, 2)
        if v >= 6 and Z[0] <= C.EFOLD: break
    c = X >> v; n = v - 1; j = Z[0]
    assert c * 2 ** (n + 1) + 1 + 2 * sum(3 ** z for z in Z) == 3 ** D and c > 1
    t = time.time(); r = C.node(j, (j,), c=c)
    say(f'plant {seed}: c = {c}, n = {n}, D = {D}, zeros {Z}; leaf ({j}, [{j}]): {"ALIVE" if r["alive"] else "DEAD"} base {r["base"]} [{time.time()-t:.1f}s]')
if os.environ.get('SPINE', '1') == '1':
    A = C.SPINE[S]
    for k in range(3, S + 4):
        Ez = tuple(z for z in A if z <= k); t = time.time(); r = C.node(k, Ez)
        say(f'2^8 spine node ({k}, {list(Ez)}): {"ALIVE" if r["alive"] else "dead"} {r.get("why", "")} base {r.get("base")}  [{time.time()-t:.1f}s]')
open(f'{RAW}/E2_planted_{tag}.txt', 'w').write('\n'.join(out) + '\n')
