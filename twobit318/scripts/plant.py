import sys, time, random; sys.path.insert(0, '/tmp/b318')
import lens318 as L
random.seed(318)
for w, j in [(3, 61), (4, 97), (5, 150), (6, 200), (7, 333)]:
    E = sorted(random.sample(range(0, int(j * 0.63)), w))
    C = 2 ** j - sum(3 ** a for a in E)
    t = time.time(); Lz = L.Lens(C, w, 6, log=lambda s: None); r = Lz.run(2, max(E) + 2, 900)
    print('planted w', w, 'j', j, 'E', E, '-> found', (j, E) in [(a, b) for a, b in r['sols']], 'sols', r['sols'], 'cert', r['cert'], 'open', len(r['open']), r['secs'], 's', flush=True)
