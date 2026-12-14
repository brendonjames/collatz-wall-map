"""Build 399 E2 driver: co-weight s = SCO zeros below D (SCO = 11: wt3(2^n) <= D - 12), on the split-table engine.
Node definitions are copied from floors368/coweight368.py (same groups, same split, same stages, same lenses):
  2^(n+1) + 1 + 2 sum_{z in Z} 3^z = 3^D,  |Z| = s;  node (k, E): trits 0..k known, zeros among them exactly E.
  TAIL: first zero j >= EFOLD + 1 (trits 0..EFOLD all ones pins n = 3^EFOLD - 1 mod 2*3^EFOLD), j taken mod 432.
  TREE: leaves j = 1..EFOLD, branching k -> k+1 with / without a new zero.
  EFOLD defaults to SCO + 10 (20 at s = 10 as in 368; 21 at s = 11 as the brief asks: tail j >= 22, leaves 1..21).
Env: SCO, COLD, EFOLD, COPOOL, ROWS.  RAW output to shadowray399/raw/<tag>.txt/json.
usage: one_co399.py ONE k e1,e2,..  |  TAIL tag lo hi  |  TREE tag  |  NODES tag 'k:e1,e2;k:...' """
import sys, os, json, time, resource
sys.dont_write_bytecode = True
import multiprocessing as mp
sys.path.insert(0, '/mnt/project-files/shadowray399/scripts')
import scoeng399 as SE
if os.environ.get('ROWS'): SE.ROWS = int(os.environ['ROWS'])
E = SE.E
RAW = '/mnt/project-files/shadowray399/raw'
S = int(os.environ.get('SCO', 11)); EFOLD = int(os.environ.get('EFOLD', S + 10))
SPINE = {9: (3, 4, 6, 7, 8, 9, 10, 11, 12), 10: (3, 4, 6, 7, 8, 9, 10, 11, 12, 13), 11: (3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14)}
COLD = bool(os.environ.get('COLD'))
_E = {}
def eng(c=1):
    if c not in _E:
        _E[c] = SE.SplitEngine(q=3, kap=1, stages=(36, 108, 432), J=4, A=4, c=c, maxbits=24) if COLD else \
                SE.SplitEngine(q=3, kap=1, stages=(36, 72, 144, 432), J=4, A=5, c=c, maxbits=59)
    return _E[c]
def leng(c=1):
    key = ('leaf', c)
    if key not in _E:
        _E[key] = SE.SplitEngine(q=3, kap=1, stages=(48, 144, 432), J=5, A=6, c=c, maxbits=50) if COLD else \
                  SE.SplitEngine(q=3, kap=1, stages=(48, 144, 432), J=6, A=7, c=c)
    return _E[key]
def node(k, Ez, c=1, tail=None):
    if tail is not None:
        Ez = (tail,); n_res, n_mod = 3 ** EFOLD - 1, 2 * 3 ** EFOLD
        if c != 1: raise ValueError
    else:
        T = sum(3 ** i for i in range(k + 1) if i not in Ez) * pow(c, -1, 3 ** (k + 1))
        n_res, n_mod = E.dlog2_mod_qpow(T, 3, k)
    r = S - len(Ez)
    if r < 0: return dict(alive=False, why='too many zeros', base=0, killed={})
    if c == 1 and r == 0 and tuple(sorted(Ez)) == SPINE[S]: return dict(alive=False, why='padded 2^8: relay lemma (193, 257)', base=0, killed={})
    fixed = [(-2, z) for z in Ez]; const = -1
    h = (r + 1) // 2; g = r - h
    groups = [(-2, h), (-2, g), (1, 1)]
    return (eng(c) if tail is not None else leng(c)).run(fixed, const, groups, ([(-2, h)], [(-2, g), (1, 1)]), n_res, n_mod)
def rss(): return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024
def tjob(j):
    t = time.time(); res = node(None, None, tail=j)
    return dict(j=j, alive=res['alive'], base=res['base'], nalive=res.get('nalive', 0), killed={str(a): b for a, b in res['killed'].items()}, t=round(time.time() - t, 1), rss=rss())
def njob(args):
    k, Ez = args; t = time.time(); res = node(k, tuple(Ez))
    return dict(k=k, E=list(Ez), alive=res['alive'], base=res.get('base'), nalive=res.get('nalive', 0), why=res.get('why', ''),
                killed={str(a): b for a, b in res.get('killed', {}).items()}, t=round(time.time() - t, 1), rss=rss())
def logger(tag):
    out = []
    def say(*a):
        s = ' '.join(map(str, a)); print(s, flush=True); out.append(s); open(f'{RAW}/{tag}.txt', 'w').write('\n'.join(out) + '\n')
    return say
def header(say):
    e = eng(); maxv3 = max(E.vp(p['o2'], 3) for p in e.pool)
    say(f'# split engine, co-weight s = {S}, {"COLD" if COLD else "HOT"}: tail stages {e.stages}, J = {e.J}, A = {e.A}, maxbits {e.maxbits}; '
        f'EFOLD {EFOLD}; max v3(2-clock) in pool {maxv3}; ROWS {SE.ROWS}')
    assert maxv3 <= EFOLD
if __name__ == '__main__':
    mode = sys.argv[1]; t0 = time.time()
    if mode == 'ONE':
        k = int(sys.argv[2]); Ez = [int(x) for x in sys.argv[3].split(',') if x]
        print(json.dumps(njob((k, Ez)))); sys.exit()
    tag = sys.argv[2]; say = logger(tag); header(say)
    if mode == 'TAIL':
        lo, hi = int(sys.argv[3]), int(sys.argv[4]); step = int(sys.argv[5]) if len(sys.argv) > 5 else 1
        with mp.Pool(int(os.environ.get('COPOOL', 3))) as pool:
            rows = []
            for row in pool.imap(tjob, [432 + rho for rho in range(lo, hi, step)], chunksize=1):
                rows.append(row)
                say(f'  j = {row["j"] - 432} mod 432: {"ALIVE" if row["alive"] else "dead"} base {row["base"]} kills {row["killed"]} [{row["t"]}s, {row["rss"]} MB]  ({len(rows)} done, {time.time()-t0:.0f}s)')
        tot = {}
        for r in rows:
            for a, b in r['killed'].items(): tot[a] = tot.get(a, 0) + b
        say(f'DONE TAIL {lo}..{hi - 1} step {step}: {sum(not r["alive"] for r in rows)}/{len(rows)} dead; base survivors {sum(r["base"] for r in rows)}; '
            f'kills {tot}; max rss {max(r["rss"] for r in rows)} MB  [{time.time()-t0:.0f}s]')
        json.dump(rows, open(f'{RAW}/{tag}.json', 'w'))
    elif mode in ('TREE', 'NODES'):
        if mode == 'TREE': level = [(j, (j,)) for j in range(1, EFOLD + 1)]
        else: level = [(int(a.split(':')[0]), tuple(int(x) for x in a.split(':')[1].split(',') if x)) for a in sys.argv[3].split(';')]
        cert = []; openl = []
        with mp.Pool(int(os.environ.get('COPOOL', 3)), maxtasksperchild=1) as pool:
            while level:
                nxt = []
                for r in pool.imap_unordered(njob, level, chunksize=1):
                    k, Ez = r['k'], tuple(r['E'])
                    say(f'  node ({k}, {list(Ez)}): {"ALIVE" if r["alive"] else "dead"} base {r["base"]} {r["why"]} kills {r["killed"]} [{r["t"]}s, {r["rss"]} MB]')
                    if not r['alive']: cert.append((k, list(Ez), r['why'] or 'lens')); continue
                    if mode == 'NODES' or k >= 30: openl.append((k, list(Ez))); continue
                    nxt.append((k + 1, Ez))
                    if len(Ez) < S: nxt.append((k + 1, Ez + (k + 1,)))
                level = nxt
        say(f'DONE {mode}: {len(cert)} certificates, {len(openl)} open  [{time.time()-t0:.0f}s]')
        json.dump(dict(cert=cert, open=openl), open(f'{RAW}/{tag}.json', 'w'))
