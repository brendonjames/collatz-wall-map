"""Build 484: co-weight 12 top leaves (j, [j]) on shadowray399's split engine (one_co399 / scoeng399 / eng324 imported read-only,
bytecode off; one_co399's own logger is never called, so nothing is written outside coweight12leaves_484).
Change from 399's TREE driver: workers are long-lived (no maxtasksperchild=1), so the engine's side-table cache (keyed by the
split groups, which are the SAME for every top leaf: r = S - 1 free zeros) is built once per worker and shared by all its leaves.
modes:  SWEEP outtag deadline_s j1,j2,...   (SCO=12)      REG outtag k e1,..   (any SCO; one node, for regression)"""
import os, sys, json, time
sys.dont_write_bytecode = True
os.environ.setdefault('SCO', '12')
sys.path.insert(0, '/mnt/project-files/shadowray399/scripts')
import multiprocessing as mp
import one_co399 as O
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
def job(arg):
    k, Ez = arg; t = time.time(); r = O.node(k, tuple(Ez))
    return dict(k=k, E=list(Ez), alive=r['alive'], base=r.get('base'), nalive=r.get('nalive', 0), why=r.get('why', ''),
                classes=r.get('classes'), killed={str(a): b for a, b in r.get('killed', {}).items()}, t=round(time.time() - t, 1), rss=O.rss(), pid=os.getpid())
if __name__ == '__main__':
    mode, tag = sys.argv[1], sys.argv[2]; out = []; t0 = time.time()
    def say(s):
        print(s, flush=True); out.append(s); open(os.path.join(RAW, f'{tag}.txt'), 'w').write('\n'.join(out) + '\n')
    e = O.eng(); say(f'# co-weight s = {O.S}, EFOLD {O.EFOLD}, leaf engine stages {O.leng().stages}, J {O.leng().J}, A {O.leng().A}; ROWS {O.SE.ROWS}')
    if mode == 'REG':
        k = int(sys.argv[3]); Ez = [int(x) for x in sys.argv[4].split(',')]
        r = job((k, Ez)); say(json.dumps(r)); sys.exit()
    dl = float(sys.argv[3]); roots = [int(x) for x in sys.argv[4].split(',')]
    pool = mp.Pool(int(os.environ.get('COPOOL', 3)))
    pend = [(j, pool.apply_async(job, ((j, [j]),))) for j in roots]; done = []
    while pend and time.time() - t0 < dl:
        time.sleep(5)
        for j, a in list(pend):
            if a.ready():
                r = a.get(); pend.remove((j, a)); done.append(r)
                say(f'  leaf ({j}, [{j}]): {"ALIVE" if r["alive"] else "dead"} base {r["base"]} classes {r["classes"]} kills {r["killed"]} [{r["t"]}s, {r["rss"]} MB, worker {r["pid"]}]  ({time.time() - t0:.0f}s)')
    say(f'DEADLINE {dl:.0f}s: {len(done)} leaves finished ({sum(not r["alive"] for r in done)} dead, {sum(r["alive"] for r in done)} alive); unfinished {[j for j, _ in pend]}  [{time.time() - t0:.0f}s]')
    json.dump(dict(done=done, unfinished=[j for j, _ in pend]), open(os.path.join(RAW, f'{tag}.json'), 'w'))
    pool.terminate()
