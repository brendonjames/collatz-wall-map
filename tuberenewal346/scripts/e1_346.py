"""e1_346.py: B_{3,2} fresh-birth cells over three octaves: record ladders and the survival tail P(T > x).
Sources: 2^17..2^18 from lockstep307/raw/fresh_big_partial.txt (plus the record cell [122224,122225] = 2,364,280 from 330's addendum),
2^18..2^19 from windowtube330/raw/E2_B32_octave_262144_524288.txt (plus this build's [454000,454001] result if known),
2^19..2^20 from this build's pass 1 (cap 500,000 then 100,000) and pass 2 (cap 500,000). usage: e1_346.py [T454]"""
import sys, math
def load(fn, kcol, xcol, tcol, lo, hi):
    out = {}
    for l in open(fn):
        p = l.split()
        if len(p) <= tcol or p[tcol - 1] not in ('EXTINCT', 'ALIVE'): continue
        x = int(p[xcol]);
        if lo < x <= hi: out[x] = (p[tcol - 1], int(p[tcol]))
    return out
O1 = load('/mnt/project-files/lockstep307/raw/fresh_big_partial.txt', 0, 1, 4, 131072, 262144)
O1[122224] = ('EXTINCT', 2364280)
O2 = load('/mnt/project-files/windowtube330/raw/E2_B32_octave_262144_524288.txt', 0, 1, 3, 262144, 524288)
if len(sys.argv) > 1: O2[454000] = ('EXTINCT' if not sys.argv[1].startswith('>') else 'ALIVE', int(sys.argv[1].lstrip('>')))
O3 = {}
for fn in ('/tmp/b346/oct20_part1.txt', '/tmp/b346/oct20_part2.txt'):
    O3.update(load(fn, 0, 1, 3, 524288, 1048576))
for l in open('/tmp/b346/oct20_pass2.txt'):
    p = l.split()
    if len(p) >= 4 and p[2] in ('EXTINCT', 'ALIVE'): O3[int(p[1])] = (p[2], int(p[3]) if p[2] == 'EXTINCT' else int(p[3]))
for name, O, lo, hi in (('(2^17, 2^18]', O1, 131072, 262144), ('(2^18, 2^19]', O2, 262144, 524288), ('(2^19, 2^20]', O3, 524288, 1048576)):
    expect = sum(1 for k in range((lo - 4) // 9 + 1, (hi - 4) // 9 + 1) if lo < 9 * k + 4 <= hi)
    T = sorted(v[1] for v in O.values()); alive = sorted((x, v[1]) for x, v in O.items() if v[0] == 'ALIVE')
    print('%s: %d of %d fresh-birth cells on file; %d still alive (lower bounds): %s' % (name, len(O), expect, len(alive), alive[:30]))
    # record ladder over this octave, in increasing xi
    rec = []; best = 0
    for x in sorted(O):
        v = O[x]
        if v[1] > best: best = v[1]; rec.append((x, v[1], v[0]))
    print('  record ladder (xi, T):', ' -> '.join('%d:%d%s' % (x, t, '+' if s == 'ALIVE' else '') for x, t, s in rec[-8:]))
    n = len(T); med = T[n // 2]; mean = sum(T) / n
    print('  median %d, mean %.1f (alive cells counted at their cap)' % (med, mean))
    xs = [10, 30, 100, 300, 1000, 3000, 10000, 30000, 100000]
    S = [sum(1 for t in T if t > x) / n for x in xs]
    print('  P(T > x):', ' '.join('%d:%.5f' % (x, s) for x, s in zip(xs, S)), ' x*P(T>x):', ' '.join('%.1f' % (x * s) for x, s in zip(xs, S)))
    fx = [(math.log(x), math.log(s)) for x, s in zip(xs, S) if 100 <= x <= 100000 and s > 0]
    mx = sum(a for a, b in fx) / len(fx); my = sum(b for a, b in fx) / len(fx)
    sl = sum((a - mx) * (b - my) for a, b in fx) / sum((a - mx) ** 2 for a, b in fx)
    print('  fitted tail exponent over x in [10^2, 10^5]: alpha = %.3f' % (-sl))
