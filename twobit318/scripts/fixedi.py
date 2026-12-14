import sys, time, json; sys.path.insert(0, '/tmp/b318')
import lens318 as L
t0 = time.time(); res = {}; worst = 0
for i in range(10, 301):
    Lz = L.Lens(-2 ** i, 4, i + 1, log=lambda s: None); r = Lz.run(2, 18, 300)
    res[i] = dict(cert=r['cert'], open=r['open'], sols=r['sols'], secs=r['secs'])
    if r['open'] or r['sols']: print('i', i, r, flush=True)
    worst = max(worst, r['cert'])
print('i = 10..300 done in', round(time.time() - t0), 's; all closed:', all(not v['open'] and not v['sols'] for v in res.values()), '; max certificates per i:', worst)
json.dump(res, open('/mnt/project-files/twobit318/raw/E2_fixed_i_10_300.json', 'w'))
