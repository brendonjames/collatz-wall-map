"""Build 546: checkpointed split-tree driver for the co-weight 12 hot leaves (j, [j]), j = 3, 2, 1.
The node engine is coweight12c_524's CEngine (leaves524.node), imported read-only with bytecode off; its 399/324 dependencies are
imported read-only the same way.  Nothing here changes a verdict rule: a node (k, E) is searched completely by the 524 engine.
Split rule (399/524): an ALIVE node (k, E) has children (k+1, E) and (k+1, E + [k+1]) (the latter only while |E| < S); together they cover it.
A leaf is CLOSED when every terminal node of its tree is dead.
Checkpointing: every finished node is appended at once to raw/<tag>.jsonl; a restart reads that file and never repeats a node.
usage: SCO=12 python3 -I -B tree546.py TAG DEADLINE_S ROOT_K ROOT_E   (ROOT_E comma list; the root itself is searched first)"""
import os, sys, json, time
sys.dont_write_bytecode = True
os.environ.setdefault('SCO', '12')
sys.path.insert(0, '/mnt/project-files/coweight12c_524/scripts')
import leaves524 as LV
O = LV.O
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
tag, dl, k0 = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); E0 = tuple(int(x) for x in sys.argv[4].split(','))
jl = os.path.join(RAW, f'{tag}.jsonl'); T0 = time.time()
done = {}
if os.path.exists(jl):
    for ln in open(jl):
        if ln.strip():
            r = json.loads(ln); done[(r['k'], tuple(r['E']))] = r
log = open(os.path.join(RAW, f'{tag}.log'), 'a')
def say(s): print(s, flush=True); log.write(s + '\n'); log.flush()
say(f'# {time.strftime("%Y-%m-%d %H:%M:%S")} co-weight s = {O.S}; root ({k0}, {list(E0)}); deadline {dl:.0f} s; resumed {len(done)} finished nodes from {os.path.basename(jl)}')
level = [(k0, E0)]; openl = []
while level:
    nxt = []
    for k, Ez in level:
        if (k, Ez) in done:
            r = done[(k, Ez)]
        else:
            if time.time() - T0 > dl: openl.append([k, list(Ez)]); continue
            t = time.time(); res = LV.node(k, Ez); r = dict(k=k, E=list(Ez), **LV.fmt(res), t=round(time.time() - t, 1))
            with open(jl, 'a') as f: f.write(json.dumps(r) + '\n'); f.flush(); os.fsync(f.fileno())
            done[(k, Ez)] = r
            say(f'  node ({k}, {list(Ez)}): {"ALIVE" if r["alive"] else "dead"} base {r["base"]} nalive {r["nalive"]} kills {r["killed"]} [{r["t"]}s]  ({time.time() - T0:.0f}s)')
        if r['alive']:
            nxt.append((k + 1, Ez))
            if len(Ez) < O.S: nxt.append((k + 1, Ez + (k + 1,)))
    level = nxt
nodes = [r for r in done.values()]
say(f'DONE TREE {tag}: {sum(not r["alive"] for r in nodes)} dead, {sum(r["alive"] for r in nodes)} alive, open frontier {len(openl)} {openl[:20]}  [{time.time() - T0:.0f}s]')
json.dump(dict(root=[k0, list(E0)], open=openl, closed=not openl), open(os.path.join(RAW, f'{tag}_summary.json'), 'w'), indent=1)
