"""Build 338: planted c != 1 co-weight 9 solutions  c 2^(n+1) + 1 + 2 sum_{z in Z} 3^z = 3^D  (|Z| = 9), run on the leaf (j, [j]) of their
first zero j (unfolded, with their own n-class).  Each must stay ALIVE.  Also: the real 2^8 padded to D = 13 walks its spine alive."""
import sys, time, random
sys.path.insert(0, '/mnt/project-files/floors338/scripts')
import coweight338 as C
out = []
def say(s): print(s, flush=True); out.append(s)
for seed in range(1, 7):
    rnd = random.Random(seed)
    lo = 2 if seed <= 3 else 21
    while True:
        D = rnd.randint(lo + 12, lo + 40); Z = sorted(rnd.sample(range(lo, D), 9))
        X = 3 ** D - 1 - 2 * sum(3 ** z for z in Z); v = C.E.vp(X, 2)
        if v >= 6: break
    c = X >> v; n = v - 1; j = Z[0]
    t = time.time(); r = C.node(j, (j,), c=c)
    say(f'plant {seed}: c = {c}, n = {n}, D = {D}, zeros {Z}; leaf ({j}, [{j}]): {"ALIVE" if r["alive"] else "DEAD"} base {r["base"]} [{time.time()-t:.1f}s]')
# 2^8 padded to D = 13: zeros A9; walk its spine (k, zeros <= k)
for k in range(3, 13):
    Ez = tuple(z for z in C.A9 if z <= k); t = time.time(); r = C.node(k, Ez)
    say(f'2^8 spine node ({k}, {list(Ez)}): {"ALIVE" if r["alive"] else "dead"} {r.get("why", "")} base {r.get("base")}  [{time.time()-t:.1f}s]')
open(f'/mnt/project-files/floors338/raw/E1_planted_{"cold" if C.COLD else "hot"}.txt', 'w').write('\n'.join(out) + '\n')
