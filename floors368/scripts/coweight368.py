"""Build 368 E1: co-weight s = SCO (default 10: wt3(2^n) <= D - 11; SCO=9 reproduces 338), on Build 324's exact engine (eng324) with a period-36 base.
  2^(n+1) + 1 + 2 sum_{z in Z} 3^z = 3^D,  |Z| = 9 zeros (Z subset of 1..D-1), i.e.  2^(n+1) = -1 - 2 sum 3^z + 3^D.
Node (k, E): trits 0..k known, zeros among them exactly E.  Free: r = 9 - |E| zeros > k and the top D.
HOT : stages (36, 72, 144, 432), base = every catalog prime with 3-clock | 36 and 2-clock | class modulus (5, 7, 13, 19, 37, 73) + 2^4,
      n refined mod 2^5; coset lenses 757, 530713 at 36; 41, 6481, 282429005041 at 72; 17, 97, 193, 257, 577, 769, ... at 144; 432-stage.
COLD: stages (36, 108, 432), n mod 2^4, base capped at 24 bits (drops 73 and 37), different lift path (x3 instead of x2, x2).
The padded 2^8 (D = 13, Z = {3,4,6,7,8,9,10,11,12}) is killed off-anchor by 324's all-padding relay lemma (193, 257) when r = 0.
usage: coweight338.py TAIL tag lo hi | TREE tag | PLANT tag"""
import sys, os, json, time
import multiprocessing as mp
sys.path.insert(0, '/mnt/project-files/axes324/scripts')
import eng324 as E
RAW = '/mnt/project-files/floors368/raw'
EFOLD = 20; S = int(os.environ.get("SCO", 10))
A9 = (3, 4, 6, 7, 8, 9, 10, 11, 12)
A10 = (3, 4, 6, 7, 8, 9, 10, 11, 12, 13)   # 2^8 padded to D = 14
SPINE = {8: A9[:-1], 9: A9, 10: A10}
COLD = bool(os.environ.get('COLD'))
def mkeng(c=1):
    if COLD: return E.Engine(q=3, kap=1, stages=(36, 108, 432), J=4, A=4, c=c, maxbits=24)
    return E.Engine(q=3, kap=1, stages=(36, 72, 144, 432), J=4, A=5, c=c, maxbits=59)
_E = {}
def eng(c=1):
    if c not in _E: _E[c] = mkeng(c)
    return _E[c]
def leng(c=1):
    # leaves (k, E) with small k pin n only mod 2*3^k, so the period-36 base is too thin there (OOM at k = 1);
    # leaves use 324's leaf engine instead: HOT stages (48, 144, 432), J = 6, A = 7; COLD (48, 144, 432), J = 5, A = 6, base capped at 50 bits (a period-72 leaf base would need 87M-row side tables).
    key = ('leaf', c)
    if key not in _E:
        _E[key] = E.Engine(q=3, kap=1, stages=(48, 144, 432), J=5, A=6, c=c, maxbits=50) if COLD else E.Engine(q=3, kap=1, stages=(48, 144, 432), J=6, A=7, c=c)
    return _E[key]
def node(k, Ez, c=1, tail=None):
    if tail is not None:
        j = tail; Ez = (j,); n_res, n_mod = 3 ** EFOLD - 1, 2 * 3 ** EFOLD
        if c != 1: raise ValueError
    else:
        T = sum(3 ** i for i in range(k + 1) if i not in Ez) * pow(c, -1, 3 ** (k + 1))
        n_res, n_mod = E.dlog2_mod_qpow(T, 3, k)
    r = S - len(Ez)
    if r < 0: return dict(alive=False, why='too many zeros', base=0, killed={})
    if c == 1 and r == 0 and tuple(sorted(Ez)) == SPINE[S]: return dict(alive=False, why='padded 2^8: relay lemma (324 P0.1)', base=0, killed={})
    fixed = [(-2, z) for z in Ez]; const = -1
    h = (r + 1) // 2; g = r - h
    groups = [(-2, h), (-2, g), (1, 1)]
    return (eng(c) if tail is not None else leng(c)).run(fixed, const, groups, ([(-2, h)], [(-2, g), (1, 1)]), n_res, n_mod)
def tjob(j):
    t = time.time(); res = node(None, None, tail=j); return dict(j=j, alive=res['alive'], base=res['base'], killed={str(a): b for a, b in res['killed'].items()}, t=round(time.time() - t, 1))
def njob(args):
    k, Ez = args; t = time.time(); res = node(k, tuple(Ez))
    return dict(k=k, E=list(Ez), alive=res['alive'], base=res.get('base'), why=res.get('why', ''), killed={str(a): b for a, b in res.get('killed', {}).items()}, t=round(time.time() - t, 1))
def logger(tag):
    out = []
    def say(*a):
        s = ' '.join(map(str, a)); print(s, flush=True); out.append(s); open(f'{RAW}/{tag}.txt', 'w').write('\n'.join(out) + '\n')
    return say
if __name__ == '__main__':
    mode, tag = sys.argv[1], sys.argv[2]; say = logger(tag); t0 = time.time()
    e = eng(); maxv3 = max(E.vp(p['o2'], 3) for p in e.pool)
    say(f'# co-weight s = {S}, {"COLD" if COLD else "HOT"}: stages {e.stages}, J = {e.J}, A = {e.A}, maxbits {e.maxbits}; max v3(2-clock) in pool {maxv3} <= EFOLD {EFOLD}')
    assert maxv3 <= EFOLD
    if mode == 'TAIL':
        lo, hi = int(sys.argv[3]), int(sys.argv[4])
        with mp.Pool(3) as pool:
            rows = []
            for row in pool.imap(tjob, [432 + rho for rho in range(lo, hi)], chunksize=1):
                rows.append(row)
                if row['alive'] or len(rows) % 24 == 0: say(f'  j = {row["j"] - 432} mod 432: {"ALIVE" if row["alive"] else "dead"} base {row["base"]} kills {row["killed"]} [{row["t"]}s]  ({len(rows)} done, {time.time()-t0:.0f}s)')
        tot = {}
        for r in rows:
            for a, b in r['killed'].items(): tot[a] = tot.get(a, 0) + b
        say(f'DONE TAIL {lo}..{hi - 1}: {sum(not r["alive"] for r in rows)}/{len(rows)} dead; base survivors {sum(r["base"] for r in rows)}; kills {tot}  [{time.time()-t0:.0f}s]')
        json.dump(rows, open(f'{RAW}/{tag}.json', 'w'))
    elif mode == 'TREE':
        level = [(j, (j,)) for j in range(1, 21)]; cert = []; openl = []
        with mp.Pool(int(os.environ.get('COPOOL', 2)), maxtasksperchild=1) as pool:   # co-weight 10 leaves peak at ~6.5 GB each (measured on leaf 1): 2 workers max on 15 GB
            while level:
                res = list(pool.imap_unordered(njob, level, chunksize=1)); nxt = []
                for r in res:
                    k, Ez = r['k'], tuple(r['E'])
                    say(f'  node ({k}, {list(Ez)}): {"ALIVE" if r["alive"] else "dead"} base {r["base"]} {r["why"]} kills {r["killed"]} [{r["t"]}s]')
                    if not r['alive']: cert.append((k, list(Ez), r['why'] or 'lens')); continue
                    if k >= 30: openl.append((k, list(Ez))); continue
                    nxt.append((k + 1, Ez))
                    if len(Ez) < S: nxt.append((k + 1, Ez + (k + 1,)))
                level = nxt
        say(f'DONE TREE: {len(cert)} certificates, {len(openl)} open  [{time.time()-t0:.0f}s]')
        json.dump(dict(cert=cert, open=openl), open(f'{RAW}/{tag}.json', 'w'))
