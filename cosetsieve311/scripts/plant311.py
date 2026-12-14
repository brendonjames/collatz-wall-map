"""Build 311 P0.2a: planted co-weight solutions must survive every stage of co311 (base fiber, coset lens A, lifts B and C).
A plant: pick D and zeros z_1 < ... < z_s < D, set X = 3^D - 1 - 2 sum 3^z, n + 1 = v2(X), c = X / 2^(n+1) (odd).
Then c * 2^(n+1) + 1 + 2 sum 3^z = 3^D exactly.  Keep plants with n + 1 >= 6, D > k and c prime to every lens prime.
We run the engine on the plant's own pattern E = {z <= k} and its true n-class, and require: the true residues appear as a
base survivor AND survivor_fate(...) is None (alive).  usage: python3 -I plant311.py s k NPLANTS SEED"""
import sys, os, random, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import co311
s, k, NP, SEED = map(int, sys.argv[1:5]); NMIN = int(sys.argv[5]) if len(sys.argv) > 5 else 6
rnd = random.Random(SEED); RAW = co311.RAW
OUT = []
def log(x): print(x, flush=True); OUT.append(x)
eng0 = co311.Engine(s, k, 1, log=lambda *a: None)
lens = set(eng0.bp) | {G for G, _ in eng0.GA + eng0.GB + eng0.GC}
ok = 0; tried = 0; rows = []
while ok < NP:
    tried += 1
    D = rnd.randint(k + 2, 90)
    zs = sorted(rnd.sample(range(1, D), s))
    X = 3 ** D - 1 - 2 * sum(3 ** z for z in zs)
    if X <= 0: continue
    n1 = (X & -X).bit_length() - 1
    if n1 < NMIN: continue
    c = X >> n1
    if any(c % l == 0 for l in lens) or c % 3 == 0: continue
    n = n1 - 1
    E = {z for z in zs if z <= k}; free = [z for z in zs if z > k]
    eng = co311.Engine(s, k, c, log=lambda *a: None); eng.side = eng0.side
    cls_true = (n % 2 ** eng.A, n % (2 * 3 ** k))
    assert cls_true in eng.classes(E), (cls_true, eng.classes(E)[:3])
    surv, over = eng.base_survivors(E, len(free), cls_true)
    key = (D % 144, tuple(sorted(z % 144 for z in free)))
    in_base = key in set(surv)
    kills = {}
    fate = eng.survivor_fate(E, cls_true, key[0], key[1], kills) if in_base else 'missing'
    good = in_base and fate is None
    ok += 1
    rows.append(dict(D=D, zs=zs, n=n, c_bits=c.bit_length(), base_survivors=len(surv), in_base=in_base, fate=fate, ok=good))
    log(f'plant s={s}: D={D} zeros={zs} n={n} c ({c.bit_length()} bits): base survivors {len(surv)}, true residue present {in_base}, '
        f'coset/lift fate {"ALIVE (correct)" if fate is None else fate}')
    assert good, 'PLANT KILLED -- lens unsound'
log(f'planted co-weight s={s}: {sum(r["ok"] for r in rows)}/{len(rows)} survive ({tried} draws)')
open(os.path.join(RAW, f'P0_plant_co_s{s}.txt'), 'w').write('\n'.join(OUT) + '\n')
