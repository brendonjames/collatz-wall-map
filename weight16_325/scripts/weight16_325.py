"""Build 325 driver.  Modes:
  PLANT TAG seeds kind      planted c*2^n = 1 + 15 powers; kind = tree (some exponents <= 6) or tail (all exponents >= 21)
  TAIL TAG 'rho list'       tail leaves (j,[j]), j = 72*? + rho: j = 432 + rho for rho in 0..71 (verdict depends on j mod 72)
  TREE TAG 'leaf list' KMAX leaves [[k, E], ...]; alive leaves refined (k,E) -> (k+1,E), (k+1,E+[k+1]) up to KMAX
Raw output: weight16_325/raw/TAG.txt / .json (rewritten after every leaf)."""
import sys, os, time, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w16engine as W
RAW = '/mnt/project-files/weight16_325/raw'
def logger(tag):
    out = []
    def say(*a):
        s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)
        open(f'{RAW}/{tag}.txt', 'w').write('\n'.join(out) + '\n')
    return say
def vp2(x):
    c = 0
    while x % 2 == 0: x //= 2; c += 1
    return c
def short(st):
    return {k: v for k, v in st.items() if k not in ('alive_examples',)}

def mode_PLANT():
    TAG, seeds, kind = sys.argv[2], json.loads(sys.argv[3]), sys.argv[4]
    say = logger(TAG); rows = []
    for sd in seeds:
        rnd = random.Random(sd)
        while True:
            if kind == 'tree': es = sorted(rnd.sample(range(1, 40), 15)); ok = es[0] <= 6
            else: es = sorted(rnd.sample(range(21, 90), 15)); ok = True
            V = 1 + sum(3 ** e for e in es); n = vp2(V); c = V >> n
            if ok and n >= 7 and c > 1: break
        if kind == 'tree': k = 6; E = [e for e in es if e <= 6]
        else: k = es[0]; E = [es[0]]
        t = time.time(); st = W.Leaf(k, E, c=c).run()
        say(f'seed {sd} ({kind}): exponents {es}; c = {c}, n = {n}; leaf (k = {k}, E = {E}), r = {st["r"]}: '
            f'{"ALIVE" if st["alive"] else "DEAD  <-- control FAILED"}  base pairs {st["base"]}, after 757/530713 {st["pre"]}, '
            f'distinct survivors {st.get("survivors_pre")}, lifts tested {st["lift"]}  [{time.time() - t:.0f}s]')
        rows.append(dict(seed=sd, es=es, c=c, n=n, alive=st['alive']))
        json.dump(rows, open(f'{RAW}/{TAG}.json', 'w'), indent=1)

def mode_TAIL():
    TAG, rhos = sys.argv[2], json.loads(sys.argv[3])
    say = logger(TAG); rows = []; t0 = time.time()
    lf = W.Leaf(432, [432])
    say(f'# weight-16 tail (j,[j]), j >= 21, folded onto j mod 72; n = 0 mod 2*3^{W.EFOLD}; base L0 = {W.L0}, primes {W.P} + 2^{W.J}; '
        f'prefilter {W.PRE}; 72-lens {[g for g, _, _ in lf.L72]}; max v3(2-clock) = {lf.maxv3} <= {W.EFOLD}')
    for rho in rhos:
        j = 432 + rho; t = time.time()
        st = W.Leaf(j, [j]).run()
        rows.append(dict(rho=rho, **short(st)))
        say(f'  j = {rho} mod 72: {"ALIVE" if st["alive"] else "dead"}  base pairs {st["base"]}, after prefilter {st["pre"]}, '
            f'survivors {st.get("survivors_pre")}, lifts {st["lift"]}, kills {st["kills"]}  [{time.time() - t:.0f}s]')
        json.dump(rows, open(f'{RAW}/{TAG}.json', 'w'), indent=1)
    say(f'DONE {TAG}: {sum(not r["alive"] for r in rows)}/{len(rows)} dead  [{time.time() - t0:.0f}s]')

def mode_TREE():
    TAG, leaves, KMAX = sys.argv[2], json.loads(sys.argv[3]), int(sys.argv[4])
    say = logger(TAG); cert = []; openl = []; t0 = time.time()
    stack = [(k, tuple(E)) for k, E in leaves]
    while stack:
        k, E = stack.pop(0)
        if len(E) > 15: cert.append(dict(k=k, E=list(E), why='too many')); continue
        t = time.time(); st = W.Leaf(k, list(E)).run()
        say(f'  node (k = {k}, E = {list(E)}), r = {st["r"]}: {"ALIVE" if st["alive"] else "DEAD"}  base pairs {st["base"]}, '
            f'after prefilter {st["pre"]}, survivors {st.get("survivors_pre")}, lifts {st["lift"]}, kills {st["kills"]}'
            f'{"  e.g. " + str(st["alive_examples"][:2]) if st["alive"] else ""}  [{time.time() - t:.0f}s]')
        if not st['alive']: cert.append(dict(k=k, E=list(E), base=st['base'], pre=st['pre'], kills={str(a): b for a, b in st['kills'].items()}))
        elif k >= KMAX: openl.append(dict(k=k, E=list(E), examples=st['alive_examples']))
        else:
            stack.append((k + 1, E)); stack.append((k + 1, E + (k + 1,)))
        json.dump(dict(cert=cert, open=openl), open(f'{RAW}/{TAG}.json', 'w'), indent=1)
    say(f'DONE {TAG}: {len(cert)} certificates, {len(openl)} open  [{time.time() - t0:.0f}s]')

if __name__ == '__main__':
    globals()['mode_' + sys.argv[1]]()
