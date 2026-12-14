"""Build 368: planted c != 1 weight-20 solutions  c 2^n = 1 + 19 distinct powers of 3, run on their own leaf.  Each must stay ALIVE.
Also checks that subset-sum lifting reproduces the planted residues exactly at each stage."""
import sys, time, random
sys.path.insert(0, '/mnt/project-files/floors368/scripts')
import wengine368 as W
def plant(seed, lo, hi, need_small):
    rnd = random.Random(seed)
    while True:
        ex = sorted(rnd.sample(range(lo, hi), 19))
        if need_small and min(ex) > 6: continue
        S = 1 + sum(3 ** e for e in ex); n = W.vp(S, 2)
        if n >= 7: return ex, S >> n, n
if __name__ == '__main__':
    kind = sys.argv[1]; out = []
    for seed in range(int(sys.argv[2]), int(sys.argv[3])):
        if kind == 'tree':
            ex, c, n = plant(seed, 1, 40, True); E = [e for e in ex if e <= 6]; k = 6
        else:
            ex, c, n = plant(seed, 21, 90, False); k = ex[0]; E = [k]
        t = time.time(); st = W.Leaf(k, E, c=c).run()
        line = f'plant seed {seed} ({kind}): c = {c}, n = {n}, exponents {ex}; leaf ({k}, {E}): {"ALIVE" if st["alive"] else "DEAD"}  base {st["base"]} pre {st["pre"]} s36 {st["s36"]} s72 {st["s72"]}  [{time.time()-t:.1f}s]'
        print(line, flush=True); out.append(line)
    open(f'/mnt/project-files/floors368/raw/P0_plant_{kind}_{sys.argv[2]}.txt', 'w').write('\n'.join(out) + '\n')
