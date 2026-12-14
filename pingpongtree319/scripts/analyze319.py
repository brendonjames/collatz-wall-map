# Tabulate E1 (B_{3,2}, K = 2..Kmax) and E2 (B5) from macrotree outputs. w_hand is turned into the ">= h" form by suffix minima.
import sys, glob, re, os
R = '/mnt/project-files/pingpongtree319/raw/'
def load(path):
    d = {}
    for line in open(path):
        p = line.split()
        if not p: continue
        if p[0] == 'K': d['K'] = int(p[1]); d['nodes'] = int(p[3]); d['M'] = int(p[5]); d['capped'] = int(p[7])
        elif p[0] in ('smin', 'count', 'bywt', 'zr_by_j', 'w_hand'): d[p[0]] = list(map(int, p[1:]))
        elif p[0] == 'zrun': d['zrun'] = int(p[2]); d['zstart'] = int(p[4])
        elif p[0] == 'hmax': d['hmax'] = int(p[1])
        elif p[0] == 'deep' and p[1] == 'w': d['deepw'] = int(p[2]); d['digits'] = list(map(int, p[4:]))
        elif p[0] == 'deep' and p[1] == 'letters': d['letters'] = p[2]; d['deeph'] = int(p[4])
        elif p[0] == 'wall': d['wall'] = float(p[1])
    if 'w_hand' in d:
        wh = d['w_hand'][:]
        for h in range(len(wh) - 2, -1, -1): wh[h] = min(wh[h], wh[h + 1])
        d['wh'] = wh
    return d
def table(prefix, Ks, name):
    T = {K: load(f'{R}{prefix}{K}.txt') for K in Ks if os.path.exists(f'{R}{prefix}{K}.txt')}
    out = [f'== {name}: per-K summary ==', 'K | nodes | M(K) | Hmax(K) | deepest record: w, handoffs | L_max (longest b=0 desert) | wall s']
    for K, d in sorted(T.items()):
        out.append(f"{K} | {d['nodes']:,} | {d['M']} | {d['hmax']} | {d['deepw']}, {d['deeph']} | {d['zrun']} | {d.get('wall', '')}")
    Kt = max(T); d = T[Kt]
    out.append(f'\n== {name}: s_min(m) from K = {Kt} (exact for every m <= M({Kt}) = {d["M"]}) ==')
    out.append(' '.join(f'{m}:{w}' for m, w in enumerate(d['smin'], 1)))
    out.append('ratio s_min(m)/m at m = ' + ', '.join(f'{m}: {d["smin"][m-1]/m:.4f}' for m in range(10, d['M'] + 1, 10)) + f', {d["M"]}: {d["smin"][-1]/d["M"]:.4f}')
    # w_hand(h) is exact for every h whose value is <= Kt (beyond that it is only a lower bound > Kt)
    wh = d['wh']
    out.append(f'\n== {name}: w_hand(h) = least weight of a word with >= h handoffs, exact for h <= Hmax({Kt}) = {d["hmax"]} ==')
    out.append(' '.join(f'{h}:{w}' for h, w in enumerate(wh)))
    out.append('ratio w_hand(h)/h at h = ' + ', '.join(f'{h}: {wh[h]/h:.4f}' for h in range(5, len(wh), 5)) + f', {len(wh)-1}: {wh[-1]/(len(wh)-1):.4f}')
    out.append(f'\ngrowth |T_<=K| ratio: ' + ', '.join(f'{K}: {T[K]["nodes"]/T[K-1]["nodes"]:.4f}' for K in sorted(T) if K - 1 in T and K >= Kt - 8))
    out.append('M(K) increments: ' + ' '.join(f'{K}:{T[K]["M"]}' for K in sorted(T)))
    out.append('Hmax(K): ' + ' '.join(f'{K}:{T[K]["hmax"]}' for K in sorted(T)))
    return T, '\n'.join(out)
if __name__ == '__main__':
    T3, s3 = table('tree_K', range(2, 60), 'B_{3,2}')
    T5, s5 = table('B5_K', range(2, 40), 'B5')
    open(R + 'E1_tables.txt', 'w').write(s3 + '\n'); open(R + 'E2_B5_tables.txt', 'w').write(s5 + '\n')
    print(s3); print(); print(s5)
