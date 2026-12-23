"""Build 609 copy of coweight12spine597/scripts/subcone597.py: the engine module is leaves609 (library /tmp/b609_w/leafjoin609.so) and the default SCO is 13.
Original docstring:
Build 597: split-on-timeout driver, taken from coweight12_575/scripts/subcone575.py (same split rule, same engine) with three changes:
  (1) the start node is an argument (ROOTK ROOTE): the walk starts AT that node (575 started at the children of (3, [3]));
  (2) every finished node is also written as its own file raw/subcones/<tag>__k<k>_E<e1-e2-..>.json (fine-grained checkpoint), besides the
      append-only raw/<tag>.jsonl; a restart reads both and never repeats a finished node;
  (3) library path /tmp/b597_w/leafjoin597.so (leaves597.py).
Split rule (399/524): a node (k, E) is covered by (k+1, E) and (k+1, E + [k+1]) (the latter only while |E| < S). Covering does not depend on the
parent's verdict, so a node without a verdict inside the node wall is SPLIT. A sub-cone is CLOSED when its node is searched completely and dead.
usage: SCO=12 python3 -I -B subcone597.py TAG ROOTK ROOTE(comma list) GLOBAL_DEADLINE_S NODE_WALL_S WORKERS"""
import os, sys, json, time, glob, multiprocessing as mp
sys.dont_write_bytecode = True
os.environ.setdefault('SCO', '13')
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); sys.path.insert(0, HERE)
def work(k, E, q):
    import leaves609 as LV
    t = time.time(); r = LV.node(k, tuple(E)); q.put(dict(k=k, E=list(E), **LV.fmt(r), t=round(time.time() - t, 1)))
if __name__ == '__main__':
    tag, RK, RE, GD, NW, NWK = sys.argv[1], int(sys.argv[2]), tuple(int(v) for v in sys.argv[3].split(',')), float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6])
    import leaves609 as LV; S = LV.O.S
    os.makedirs(os.path.join(RAW, 'subcones'), exist_ok=True)
    jl = os.path.join(RAW, f'{tag}.jsonl'); done = {}
    if os.path.exists(jl):
        for ln in open(jl):
            if ln.strip(): r = json.loads(ln); done[(r['k'], tuple(r['E']))] = r
    for fn in glob.glob(os.path.join(RAW, 'subcones', f'{tag}__*.json')):
        r = json.load(open(fn)); done.setdefault((r['k'], tuple(r['E'])), r)
    log = open(os.path.join(RAW, f'{tag}.log'), 'a'); T0 = time.time()
    def say(s): print(s, flush=True); log.write(s + '\n'); log.flush()
    def kids(k, E): return [(k + 1, E)] + ([(k + 1, E + (k + 1,))] if len(E) < S else [])
    say(f'# {time.strftime("%Y-%m-%d %H:%M:%S")} co-weight s = {S}; start node ({RK}, {list(RE)}); global wall {GD:.0f} s, node wall {NW:.0f} s, {NWK} workers; resumed {len(done)}')
    queue = [(RK, RE)]; running = {}; openl = []; ctx = mp.get_context('fork')
    def rec(r):
        with open(jl, 'a') as f: f.write(json.dumps(r) + '\n'); f.flush(); os.fsync(f.fileno())
        fn = os.path.join(RAW, 'subcones', f'{tag}__k{r["k"]}_E{"-".join(map(str, r["E"]))}.json')
        with open(fn, 'w') as f: json.dump(r, f); f.flush(); os.fsync(f.fileno())
    while queue or running:
        while queue and len(running) < NWK:
            k, E = queue.pop(0)
            if (k, E) in done:
                r = done[(k, E)]
                if r.get('split') or r['alive']: queue.extend(kids(k, E))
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
    na = sum(1 for r in done.values() if not r.get('split') and r['alive'])
    say(f'DONE: {nd} sub-cones closed dead, {na} alive verdicts, {sum(1 for r in done.values() if r.get("split"))} split on time, open frontier {len(openl)}: {openl}  [{time.time() - T0:.0f}s]')
    json.dump(dict(start=[RK, list(RE)], open=openl, closed=nd, alive=na), open(os.path.join(RAW, f'{tag}_summary.json'), 'w'), indent=1)
