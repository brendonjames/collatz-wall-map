"""Build 368 E2 driver: weight 20 (NFREE = 19); NFREE=17 env reproduces weight 18.   TAIL tag   |  TREE tag   |  VERIFY tag   (COLD=1 env for the cold configuration)."""
import sys, os, json, time
import multiprocessing as mp
sys.path.insert(0, '/mnt/project-files/floors368/scripts')
import wengine368 as W
RAW = '/mnt/project-files/floors368/raw'
def job(node):
    k, E = node; t = time.time(); st = W.Leaf(k, list(E)).run(); st['t'] = round(time.time() - t, 2)
    st['kills'] = {str(a): b for a, b in st['kills'].items()}; return st
def logger(tag):
    out = []
    def say(*a):
        s = ' '.join(map(str, a)); print(s, flush=True); out.append(s)
        open(f'{RAW}/{tag}.txt', 'w').write('\n'.join(out) + '\n')
    return say
if __name__ == '__main__':
    mode, tag = sys.argv[1], sys.argv[2]; say = logger(tag); t0 = time.time()
    lensv3 = max(W.vp(o2, 3) for G, o2 in W.CFG.S36 + W.CFG.S72 + W.CFG.S144 + [(757, 756)])
    say(f'# weight {W.NFREE + 1}, {"COLD" if W.COLD else "HOT"} config: base 18 on {W.CFG.P} + 2^{W.CFG.J}, prefilter {W.CFG.PRE}; stage 36 {W.CFG.S36} + 2^{W.CFG.J36};'
        f' stage 72 {[G for G, _ in W.CFG.S72]}; stage 144 {[G for G, _ in W.CFG.S144]}; n refined mod 2^{W.CFG.A}; max v3(2-clock) = {lensv3} <= EFOLD = {W.EFOLD}')
    assert lensv3 <= W.EFOLD
    with mp.Pool(3) as pool:
        if mode == 'TAIL':
            nodes = [(432 + rho, (432 + rho,)) for rho in range(144)]
            res = pool.map(job, nodes, chunksize=2); tot = {}
            for rho, st in enumerate(res):
                for a, b in st['kills'].items(): tot[a] = tot.get(a, 0) + b
                if st['alive'] or rho < 3: say(f'  j = {rho} mod 144: {"ALIVE" if st["alive"] else "dead"}  base {st["base"]} pre {st["pre"]} s36 {st["s36"]} s72 {st["s72"]} kills {st["kills"]}')
            say(f'DONE TAIL: {sum(not s["alive"] for s in res)}/144 residues of j mod 144 dead (covers j mod 72 twice); base pairs {sum(s["base"] for s in res)};'
                f' after 757 {sum(s["pre"] for s in res)}; alive at 36: {sum(s["s36"] for s in res)}; kills {tot}  [{time.time()-t0:.0f}s]')
            json.dump(res, open(f'{RAW}/{tag}.json', 'w'))
        elif mode == 'TREE':
            level = [(6, tuple(e for e in range(1, 7) if m >> (e - 1) & 1)) for m in range(1, 64)] + [(j, (j,)) for j in range(7, 21)]
            cert = []; openl = []; allst = []
            while level:
                res = pool.map(job, level, chunksize=1); nxt = []
                for (k, E), st in zip(level, res):
                    allst.append(st)
                    if not st['alive']: cert.append((k, list(E))); continue
                    say(f'  ALIVE ({k}, {list(E)}): base {st["base"]} pre {st["pre"]} s36 {st["s36"]} s72 {st["s72"]} ex {st.get("alive_examples", [[]])[0][:1]}')
                    if k >= 30: openl.append((k, list(E))); continue
                    nxt += [(k + 1, E), (k + 1, E + (k + 1,))]
                say(f'  level pass: {len(level)} nodes, {sum(s["alive"] for s in res)} alive  [{time.time()-t0:.0f}s]')
                level = nxt
            tot = {}
            for st in allst:
                for a, b in st['kills'].items(): tot[a] = tot.get(a, 0) + b
            say(f'DONE TREE: {len(cert)} certificates, {len(openl)} open; base pairs {sum(s["base"] for s in allst)}, after 757 {sum(s["pre"] for s in allst)},'
                f' alive at 36 {sum(s["s36"] for s in allst)}, at 72 {sum(s["s72"] for s in allst)}; kills {tot}  [{time.time()-t0:.0f}s]')
            json.dump(dict(cert=cert, open=openl), open(f'{RAW}/{tag}.json', 'w'))
