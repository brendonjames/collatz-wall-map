"""Build 575: split-on-timeout driver for the co-weight 12 hot leaf (3, [3]).
Same split rule as 399/524/546: a node (k, E) is covered by its children (k+1, E) and (k+1, E + [k+1]) (the latter only while |E| < S).
Covering does not depend on the parent's verdict, so a node that does not finish inside its per-node wall is SPLIT instead of waited on.
The root (3, [3]) itself is never searched (546: > 5,800 s); the walk starts at its two children.  A sub-cone is CLOSED when its node is
searched completely by the 524 engine (leaves575.node, = leaves524.node) and comes back dead.  Each node runs in its own process (4 at a time);
every finished node is appended at once to raw/<tag>.jsonl, and a restart never repeats a finished node.
usage: SCO=12 python3 -I -B subcone575.py TAG GLOBAL_DEADLINE_S NODE_WALL_S WORKERS"""
import os, sys, json, time, multiprocessing as mp
sys.dont_write_bytecode = True
os.environ.setdefault('SCO', '12')
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); sys.path.insert(0, HERE)
def work(k, E, q):
    import leaves575 as LV
    t = time.time(); r = LV.node(k, tuple(E)); q.put(dict(k=k, E=list(E), **LV.fmt(r), t=round(time.time() - t, 1)))
if __name__ == '__main__':
    tag, GD, NW, NWK = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    import leaves575 as LV; S = LV.O.S
    jl = os.path.join(RAW, f'{tag}.jsonl'); done = {}
    if os.path.exists(jl):
        for ln in open(jl):
            if ln.strip(): r = json.loads(ln); done[(r['k'], tuple(r['E']))] = r
    log = open(os.path.join(RAW, f'{tag}.log'), 'a'); T0 = time.time()
    def say(s): print(s, flush=True); log.write(s + '\n'); log.flush()
    def kids(k, E): return [(k + 1, E)] + ([(k + 1, E + (k + 1,))] if len(E) < S else [])
    say(f'# {time.strftime("%Y-%m-%d %H:%M:%S")} co-weight s = {S}; root (3, [3]) split, not searched; global wall {GD:.0f} s, node wall {NW:.0f} s, {NWK} workers; resumed {len(done)}')
    queue = kids(3, (3,)); running = {}; openl = []; ctx = mp.get_context('fork')
    def rec(r):
        with open(jl, 'a') as f: f.write(json.dumps(r) + '\n'); f.flush(); os.fsync(f.fileno())
    while queue or running:
        while queue and len(running) < NWK:
            k, E = queue.pop(0)
            if (k, E) in done:
                r = done[(k, E)]
                if r.get('split'): queue.extend(kids(k, E))
                elif r['alive']: queue.extend(kids(k, E))
                continue
            if time.time() - T0 > GD: openl.append([k, list(E)]); continue
            q = ctx.Queue(); p = ctx.Process(target=work, args=(k, E, q)); p.start(); running[(k, E)] = (p, q, time.time())
        time.sleep(0.5)
        for key, (p, q, ts) in list(running.items()):
            k, E = key
            if not q.empty():
                r = q.get(); p.join(); del running[key]; done[key] = r; rec(r)
                say(f'  node ({k}, {list(E)}): {"ALIVE" if r["alive"] else "dead"} base {r["base"]} classes {r["classes"]} kills {r["killed"]} [{r["t"]}s]  ({time.time() - T0:.0f}s)')
                if r['alive']: queue.extend(kids(k, E))
            elif time.time() - ts > NW or time.time() - T0 > GD + NW:
                p.terminate(); p.join(); del running[key]
                if time.time() - T0 > GD:
                    openl.append([k, list(E)]); say(f'  node ({k}, {list(E)}): OPEN (global wall)')
                else:
                    r = dict(k=k, E=list(E), split=True, t=round(time.time() - ts, 1)); done[key] = r; rec(r); queue.extend(kids(k, E))
                    say(f'  node ({k}, {list(E)}): no verdict in {NW:.0f} s, SPLIT into its children  ({time.time() - T0:.0f}s)')
    openl += [[k, list(E)] for k, E in queue]
    nd = sum(1 for r in done.values() if not r.get('split') and not r['alive'])
    say(f'DONE: {nd} sub-cones closed dead, {sum(1 for r in done.values() if r.get("split"))} split on time, open frontier {len(openl)}: {openl}  [{time.time() - T0:.0f}s]')
    json.dump(dict(open=openl, closed=nd), open(os.path.join(RAW, f'{tag}_summary.json'), 'w'), indent=1)
