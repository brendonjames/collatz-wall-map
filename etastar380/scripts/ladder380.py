# Build 380 E1: exact T*_max ladder per decade [10^(d-1), 10^d) using the cell-depth sieve as a pruning filter.
# Exactness rule (PROVED in build380.md): T*(k0) <= T_cell(k0) - 2. The sieve emits every cell with T_cell >= THR (and every
# cell it could not finish in 128 bits, 'OVF'); Python computes T* exactly for all of them. If the best T* found is >= THR - 2,
# then no unseen cell can beat or tie it, so the champion (max T*, least k0) is exact. Otherwise THR is lowered and the decade rerun.
import sys, os, subprocess, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tstar380 import tstar, tcell, word
SIEVE = sys.argv[1]; d0, d1 = int(sys.argv[2]), int(sys.argv[3]); out = sys.argv[4]
res = {}
if os.path.exists(out): res = json.load(open(out))
for d in range(d0, d1 + 1):
    if str(d) in res: continue
    K0, K1 = 10 ** (d - 1), 10 ** d - 1
    THR = max(2, int(7.7 * d) - 14)
    while True:
        t0 = time.time()
        p = subprocess.run([SIEVE, str(K0), str(K1), '0', str(THR)], capture_output=True, text=True)
        cands = {}; ovf = []
        for line in p.stdout.split('\n'):
            f = line.split()
            if f and f[0] == 'CAND': cands[int(f[1])] = int(f[2])
            if f and f[0] == 'range': tmax_engine = int(f[6]); ovf_count = int(f[8])
        for line in p.stderr.split('\n'):
            f = line.split()
            if f and f[0] == 'OVF': ovf.append(int(f[1]))
        for k in ovf: cands[k] = tcell(k)          # exact fallback for cells past 128 bits
        rows = []
        for k, tc in cands.items():
            ts, n = tstar(k)
            rows.append((ts, -k, k, tc))
        rows.sort(reverse=True)
        best = rows[0] if rows else None
        if best and best[0] >= THR - 2:
            champs = [r for r in rows if r[0] == best[0]]
            k = min(r[2] for r in champs); tc = cands[k]
            tcmax = max(cands.values())
            res[str(d)] = dict(THR=THR, ncand=len(cands), novf=len(ovf), tstar_max=best[0], champion=k, champ_tcell=tc,
                               tcell_max=tcmax, tcell_champ=min(kk for kk, v in cands.items() if v == tcmax),
                               ties=len(champs), secs=round(time.time() - t0, 1),
                               cand=[(k2, tc2, ts2) for (ts2, _, k2, tc2) in rows[:400]])
            json.dump(res, open(out, 'w'))
            print(f"d={d}: THR={THR} cands={len(cands)} ovf={len(ovf)} T*_max={best[0]} at {k} (T_cell {tc}, gap {tc - best[0]}); "
                  f"T_cell_max={tcmax}; {time.time() - t0:.1f}s", flush=True)
            break
        THR -= 8
        print(f"d={d}: lowering THR to {THR}", flush=True)
