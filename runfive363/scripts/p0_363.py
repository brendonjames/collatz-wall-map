# Build 363 P0.1 driver: reproduces 337's E = 3840 kill and its controls with the C port r4min363.
import subprocess, random, sys, os, time
B = '/tmp/b361/r4min363'; RAW = '/mnt/project-files/runfive363/raw/'
P768 = '5,7,13,17,97,193,257,769'
P3840 = '5,7,11,13,17,31,41,61,97,193,241,257,641,769,7681,15361'
def run(*args):
    r = subprocess.run([B] + [str(x) for x in args], capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS='1'))
    return r.stdout.strip()
def alive(out):
    for ln in out.splitlines():
        if ln.strip().startswith('alive a:'): return [int(t) for t in ln.split(':')[1].split()]
    return []
def main(which):
    out = []; say = lambda s: (out.append(s), print(s, flush=True))
    if which == 'depth':
        for k2 in (0, 9, 10):
            o = run(768, k2, 1, 1, 512, 'step:6', P768); say(f'[E=768 k2={k2}] {o}')
            al = sorted(set(a % 768 for a in alive(o)))
            if al:
                o2 = run(3840, k2, 1, 1, 512, 'step:6:mod:768:' + ','.join(map(str, al)), P3840)
                say(f'[E=3840 k2={k2}, a prefiltered by the E=768 k2={k2} verdict {al}] {o2}')
            else: say(f'[E=3840 k2={k2}] nothing to run: E=768 already empty')
    if which == 'anchor':
        o = run(3840, 10, 0, 1, 512, 'list:0', P3840, '0,7,0,9,0'); say(f'[anchor a=0 exactly, honest 2-adic side] {o}')
    if which == 'planted':
        rng = random.Random(363); hit = 0
        for i in range(20):
            a = rng.randrange(1, 400); a3, c1, a4, c2 = (rng.randrange(0, 400) for _ in range(4)); c1 += 1; c2 += 1
            K = 2 ** (a + 9) - 3 ** a3 * (3 ** c1 - 1) - 3 ** a4 * (3 ** c2 - 1)
            tup = f'{a % 3840},{a3 % 3840},{c1 % 3840},{a4 % 3840},{c2 % 3840}'
            o = run(3840, 10, 1, 1, K, f'list:{a % 3840}', P3840, tup); ok = 'FOUND' in o; hit += ok
            say(f'plant {i}: (a,a3,c1,a4,c2)=({a},{a3},{c1},{a4},{c2}) K has {len(str(abs(K)))} digits: {"FOUND" if ok else "MISSED"}')
        say(f'planted: {hit}/20 found')
        for m_ in (11, 13):
            x = 2 * 2423 * 2 ** m_; tr = []; y = x // 2
            while y: tr.append(y % 3); y //= 3
            assert all(t in (0, 1) for t in tr)
            runs = []; i = 0
            while i < len(tr):
                if tr[i] == 1:
                    j = i
                    while j < len(tr) and tr[j] == 1: j += 1
                    runs.append((i, j)); i = j
                else: i += 1
            (a3, b3), (a4, b4) = runs[-2], runs[-1]
            K = x - (3 ** b3 - 3 ** a3) - (3 ** b4 - 3 ** a4); a = m_ + 1 - 9
            assert 2423 * 2 ** (a + 9) - K == 3 ** a3 * (3 ** (b3 - a3) - 1) + 3 ** a4 * (3 ** (b4 - a4) - 1)
            o = run(3840, 10, 1, 2423, K, f'list:{a}', P3840, f'{a},{a3},{b3 - a3},{a4},{b4 - a4}')
            say(f'planted 2423*2^{m_}: runs {runs}, K = {K}, a+9 = {a + 9}: {o}')
    open(RAW + f'P0_{which}.txt', 'w').write('\n'.join(out) + '\n')
if __name__ == '__main__': main(sys.argv[1])
