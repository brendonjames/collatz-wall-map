"""Build 408 floors: best certified life per weight K over every 408 run (3x+1) against 374's best floors (raw/BEST_floors.txt there).
Writes raw/BEST_floors408.txt in verify345's input format (one line per K, the best x), so verify345.py certifies it directly."""
import glob, ast
old = {}
for l in open('/mnt/project-files/foresight374/raw/BEST_floors.txt'):
    if l.startswith('K '): p = l.split(); old[int(p[1])] = int(p[3])
new = {}
for f in sorted(glob.glob('/mnt/project-files/lineage408/raw/lin_*.txt')):
    for l in open(f):
        if not l.startswith('K '): continue
        p = l.split(); K = int(p[1]); L = int(p[3]); bits = ast.literal_eval(l[l.index('bits') + 5:].strip())
        if K not in new or L > new[K][0]: new[K] = (L, f.split('/')[-1], bits)
out = open('/mnt/project-files/lineage408/raw/BEST_floors408.txt', 'w'); up = []
for K in sorted(new):
    L, f, bits = new[K]
    if L > old.get(K, -1): up.append((K, old.get(K), L, f))
    out.write(f'K {K} L {L} run {f} bits {bits}\n')
out.close()
print('levels where a 408 run beats 374\'s best floor:', len(up))
for r in up: print('  K %d: %s -> %d (%s)' % r)
