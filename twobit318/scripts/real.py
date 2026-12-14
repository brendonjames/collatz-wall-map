import sys, time, json; sys.path.insert(0, '/tmp/b318')
import lens318 as L
jobs = [('odd', -1, w, 6) for w in (3, 5, 7)] + [('w4', -2 ** i, 4, max(6, i + 1)) for i in range(1, 10)]
out = {}
for tag, C, w, J in jobs:
    Lz = L.Lens(C, w, J, log=lambda s: print('   ', s, flush=True)); r = Lz.run(2, 16, 1500)
    key = f'{tag} C={C} w={w} JMIN={J}'; out[key] = dict(cert=r['cert'], open=r['open'], sols=r['sols'], secs=r['secs'], certs=Lz.cert)
    print(key, 'cert', r['cert'], 'open', len(r['open']), 'sols', r['sols'], r['secs'], 's', flush=True)
json.dump(out, open('/mnt/project-files/twobit318/raw/E1E2_lens.json', 'w'), indent=0)
