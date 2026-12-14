"""Build 317 driver: sub-cell sharding of one tube cell across worker processes, with periodic re-dealing.
SHARD A B T0 SEG TMAX WORK NW : run the cell [A, B] to step T0 in one process, deal the pieces round-robin into
NW shards, run each shard SEG steps in its own process (shardedtube317, exact), merge survivors, re-deal, repeat.
The cell is extinct at max over shards of their extinction steps (pieces never interact: the cuts are pointwise)."""
import sys, os, subprocess, time
ENG = '/tmp/b317/shardedtube317'
def run_seg(A, B, tend, resume, ck, every, log):
    env = dict(os.environ, OMP_NUM_THREADS='1', CKPT=ck, CKEVERY=str(every))
    if resume: env['RESUME'] = resume
    if os.path.exists(ck): os.remove(ck)
    return subprocess.Popen([ENG, '9', '3', '4', str(A), str(B), str(tend), str(log)], env=env, stdout=subprocess.PIPE, text=True)
def read_ck(fn):
    with open(fn) as f:
        T, t, n, pk = f.readline().split(); return int(t), int(pk), [l for l in f]
def write_ck(fn, t, pieces, pk):
    with open(fn, 'w') as f:
        f.write(f'T {t} {len(pieces)} {pk}\n'); f.writelines(pieces)
def shard(A, B, T0, SEG, TMAX, WORK, NW, LOG):
    os.makedirs(WORK, exist_ok=True); t0 = time.time()
    if os.path.exists(f'{WORK}/merged.ck'):
        t, pk, pieces = read_ck(f'{WORK}/merged.ck'); print('RESUMING from merged checkpoint', flush=True)
    else:
        p = run_seg(A, B, T0, None, f'{WORK}/c0.ck', T0, 0); out = p.communicate()[0]
        if 'EXTINCT' in out: print(out); return
        t, pk, pieces = read_ck(f'{WORK}/c0.ck')
    print(f'START t={t} pieces={len(pieces)}', flush=True); peak_tot = len(pieces); ext = {}
    while pieces and t < TMAX:
        tend = min(t + SEG, TMAX); procs = []
        for w in range(NW):
            sub = pieces[w::NW]
            if not sub: continue
            write_ck(f'{WORK}/in{w}.ck', t, sub, len(sub))
            procs.append((w, run_seg(A, B, tend, f'{WORK}/in{w}.ck', f'{WORK}/out{w}.ck', tend, 0)))
        new = []; deaths = []
        for w, pr in procs:
            o = pr.communicate()[0]
            if pr.returncode != 0: print('WORKER FAIL', w, pr.returncode, o[-500:]); sys.exit(1)
            for line in o.splitlines():
                if line.startswith('EXTINCT'): deaths.append((int(line.split()[1]), w, o))
            if os.path.exists(f'{WORK}/out{w}.ck'):
                _, _, pc = read_ck(f'{WORK}/out{w}.ck'); new += pc
        if not new:
            tx, w, o = max(deaths)
            print(f'EXTINCT {tx} (last shard {w}); wall {time.time() - t0:.0f}s')
            print('\n'.join(l for l in o.splitlines() if l.startswith('LAST')))
            return
        pieces = new; t = tend; peak_tot = max(peak_tot, len(pieces))
        write_ck(f'{WORK}/merged.ck', t, pieces, peak_tot)
        print(f'SEG t={t} pieces={len(pieces)} dead_shards={len(deaths)} wall={time.time() - t0:.0f}s', flush=True)
    print(f'ALIVE t={t} pieces={len(pieces)} wall {time.time() - t0:.0f}s')
if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'SHARD': shard(int(a[2]), int(a[3]), int(a[4]), int(a[5]), int(a[6]), a[7], int(a[8]), 0)
