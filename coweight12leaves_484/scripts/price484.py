# Build 484: price list.  For every top leaf (j, [j]) count the n-classes the leaf engine must scan (the base search is per class),
# at co-weight 11 (where Build 399's wall times are known) and 12; the side tables are the same for every leaf of one co-weight.
import os, sys, json, subprocess
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) > 1 and sys.argv[1] == 'one':
    sys.path.insert(0, '/mnt/project-files/shadowray399/scripts')
    import one_co399 as O
    e = O.leng(); out = {}
    for j in range(1, O.EFOLD + 1):
        T = sum(3 ** i for i in range(j + 1) if i != j); n_res, n_mod = O.E.dlog2_mod_qpow(T, 3, j)
        out[j] = len(e.classes(n_res, n_mod))
    print(json.dumps(out)); sys.exit()
res = {}
for S in (11, 12):
    r = subprocess.run([sys.executable, '-I', '-B', __file__, 'one'], capture_output=True, text=True, env=dict(os.environ, SCO=str(S)))
    res[S] = json.loads(r.stdout.strip().splitlines()[-1])
print(json.dumps(res))
json.dump(res, open(os.path.join(HERE, '..', 'raw', 'P0_classes_per_leaf.json'), 'w'), indent=1)
