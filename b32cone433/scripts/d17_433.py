"""E2: decade 17 [10^16, 10^17) T* sweep in nine sub-ranges with 380's sieve (read-only source, compiled to /tmp/sieve433) and
380's exact T* library (tstar380, imported read-only with bytecode writing off).  Exactness rule (PROVED in 380): T* <= T_cell - 2,
so with sieve threshold THR every cell with T* >= THR - 2... is a candidate; a sub-range max >= THR - 2 is exact.
Writes one JSON line per finished sub-range (partial certificate if the time cap hits)."""
import sys, os, subprocess, json, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/etastar380/scripts')
from tstar380 import tstar, tcell
THR = int(sys.argv[1]); out = sys.argv[2]
done = set()
if os.path.exists(out): done = {json.loads(l)['sub'] for l in open(out)}
for sub in range(1, 10):
    if sub in done: continue
    K0, K1 = sub * 10 ** 16, (sub + 1) * 10 ** 16 - 1
    t0 = time.time()
    p = subprocess.run(['/tmp/sieve433', str(K0), str(K1), '0', str(THR)], capture_output=True, text=True)
    cands = {}; ovf = []
    for line in p.stdout.split('\n'):
        f = line.split()
        if f and f[0] == 'CAND': cands[int(f[1])] = int(f[2])
    for line in p.stderr.split('\n'):
        f = line.split()
        if f and f[0] == 'OVF': ovf.append(int(f[1]))
    for k in ovf: cands[k] = tcell(k)
    rows = sorted(((tstar(k)[0], -k, k, tc) for k, tc in cands.items()), reverse=True)
    best = rows[0] if rows else (None, 0, None, None)
    tcmax = max(cands.values()) if cands else None
    rec = dict(sub=sub, K0=K0, K1=K1, THR=THR, ncand=len(cands), novf=len(ovf), tstar_max=best[0], champion=best[2], champ_tcell=best[3],
               exact=bool(best[0] is not None and best[0] >= THR - 2), tcell_max=tcmax,
               tcell_champ=min((k for k, v in cands.items() if v == tcmax), default=None), secs=round(time.time() - t0, 1),
               top=[(r[2], r[3], r[0]) for r in rows[:30]])
    open(out, 'a').write(json.dumps(rec) + '\n')
