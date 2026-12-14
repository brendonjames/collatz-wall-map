"""Build 312 E1b (b-variant: adds the carry-wrap theorem's own seeds 2^W*R_m(b) and the -5/-9 drain seeds to the pool, capped dense range from W >= 15):
Build 312 E1b: Build 298's exact cutting-plane Farkas engine (fullcollatz298.run_family, unchanged), pushed to new windows.
usage: python3 -I runlp312.py MACHINE R LAM(0/1) WLO WHI TAG"""
import sys, io, random, time, json
sys.path.insert(0, '/mnt/project-files/fullcollatz298/scripts')
import fullcollatz298 as F
F._out = io.StringIO()
mach, r, lam, wlo, whi, tag = sys.argv[1], int(sys.argv[2]), bool(int(sys.argv[3])), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
rng = random.Random(312)
_orig_pool = F.seed_pool
def theorem_seeds(W):
    T = set()
    for L in (1, 2, 3):
        N = 6 ** L - 1
        for b in range(1, N):
            for m in range(1, 9):
                T.add(2 ** W * b * (6 ** (L * m) - 1) // N)        # exact halving seed 2^W R_m(b) -> R_m(b)
    for a in range(W + 1, 3 * W + 60):
        for c in (5, 9, 17, 1, 3):
            T.add(2 ** a - c); T.add(3 * 2 ** a - c); T.add(4 * 9 ** (a // 3) - 9)
    return sorted(y for y in T if y > max(2 ** W, 1024))
def capped_pool(W, top=2**14):
    # Build 298's pool takes every y in (2^W, 2^(W+4)); for W > 15 that is millions of rows. Keep its structured seeds,
    # and replace the dense range by 60,000 random y from it (any y > max(2^W, 1024) is a valid seed, so this only narrows the pool).
    if W <= 14: return _orig_pool(W, top) + theorem_seeds(W)
    S = set(y for y in _orig_pool.__wrapped__(W) ) if hasattr(_orig_pool, '__wrapped__') else None
    r2 = random.Random(W)
    dense = {r2.randrange(2 ** W + 1, 2 ** (W + 4)) for _ in range(60000)}
    struct = set()
    for L in range(2, 3 * W + 42):
        for M in range(1, 30):
            for c in (-17, -9, -5, -1, 0, 1):
                y = M * 6 ** L + c
                if y > 2 ** W: struct.add(y)
        if L < 30:
            for d in range(1, 6):
                for e in range(0, 8):
                    struct.add((2 ** e) * d * (6 ** L - 1) // 5); struct.add((3 ** e) * d * (6 ** L - 1) // 5)
    for a in range(1, 45):
        for y in (2 ** a, 3 ** a, 6 ** a, 2 ** a * 6 ** (a + 3), 3 ** a * 6 ** 5, 2 ** a - 1, 3 ** a - 1):
            if y > 2 ** W: struct.add(y)
    return sorted(y for y in dense | struct | set(theorem_seeds(W)) if y > max(2 ** W, 1024))
F.seed_pool = capped_pool
out = []; rows = []
for W in range(wlo, whi + 1):
    t0 = time.time(); res = F.run_family(mach, W, r, lam, rng)
    fam = f'K{r}' + ('L' if lam else '')
    if res['status'] == 'DEAD':
        c = res['cert']
        s = f'{mach:5s} W={W:2d} {fam}: DEAD after {res["iters"]} rounds ({res["rows"]} rows); certificate {len(c) if c else None} seeds, verified {res["verified"]}  [{time.time()-t0:.0f}s]'
        rows.append(dict(W=W, status='DEAD', verified=res['verified'], cert={str(k): v for k, v in (c or {}).items()}))
    else:
        s = f'{mach:5s} W={W:2d} {fam}: {res["status"]} eps* = {res.get("eps", 0):.4f} after {res["iters"]} rounds ({res["rows"]} rows)  [{time.time()-t0:.0f}s]'
        rows.append(dict(W=W, status=res['status'], eps=res.get('eps')))
    print(s, flush=True); out.append(s)
    open(f'/mnt/project-files/carrymix312/raw/E1b_{tag}.txt', 'w').write('\n'.join(out) + '\n')
    json.dump(rows, open(f'/mnt/project-files/carrymix312/raw/E1b_{tag}.json', 'w'), indent=1)
