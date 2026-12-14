import sys, time; sys.path.insert(0, '/tmp/b318')
import lens318 as L
for i in (1, 2):
    t=time.time(); Lz = L.Lens(-2 ** i, 6, max(6, i + 1), log=lambda s: None); r = Lz.run(2, 18, 3000)
    print('w6 i', i, 'cert', r['cert'], 'open', r['open'][:5], len(r['open']), 'sols', r['sols'], r['secs'], 's', flush=True)
