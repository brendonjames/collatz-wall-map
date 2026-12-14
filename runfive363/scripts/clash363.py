# Build 363 P0.2: shrink both sides of the two-clock clash for the R = 4 ghost.
#   side 768 : which lens primes (with mod 1024, 6 | a) still force 128 | a ?
#   side 1280: which lens primes (with mod 1024, a even) still forbid 128 | a ?
import subprocess, os, sys
B = '/tmp/b361/r4min363'; RAW = '/mnt/project-files/runfive363/raw/'
def alive(E, S, step):
    r = subprocess.run([B, str(E), '10', '1', '1', '512', f'step:{step}', ','.join(map(str, S))], capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS='1'))
    surv = int(r.stdout.split('survivors ')[1].split(';')[0]); al = []
    for ln in r.stdout.splitlines():
        if ln.strip().startswith('alive a:'): al = [int(t) for t in ln.split(':')[1].split()]
    return surv, al
out = []
def log(s): out.append(s); print(s, flush=True); open(RAW + f'P02_clash_{sys.argv[1]}.txt', 'w').write('\n'.join(out) + '\n')
if sys.argv[1] == '768':
    ok = lambda S: (lambda r: (all(a % 128 == 0 for a in r[1]), r))(alive(768, S, 6))
    S = [5, 7, 13, 17, 97, 193, 257, 769]
    for p in [5, 7, 13, 17, 769, 193, 97, 257]:
        T = [q for q in S if q != p]; good, (s, al) = ok(T)
        log(f'drop {p}: {T}: survivors {s}, alive a {al[:10]} -> {"forces 128|a, DROPPED" if good else "KEPT"}')
        if good: S = T
    log(f'768-side core: {S}')
    for p in S:
        T = [q for q in S if q != p]; good, (s, al) = ok(T); log(f'  minimality drop {p}: survivors {s}, alive a {al[:10]}, forces 128|a: {good}')
    good, (s, al) = ok(S); log(f'768-side core {S}: survivors {s}, alive a {al}')
else:
    ok = lambda S: (lambda r: (not any(a % 128 == 0 for a in r[1]), r))(alive(1280, S, 2))
    for S in ([17, 641], [41, 641], [11, 257, 641], [11, 17, 641]):
        good, (s, al) = ok(S); log(f'{S}: survivors {s}, alive a {len(al)}, 128|a alive {[a for a in al if a % 128 == 0]} -> forbids 128|a: {good}')
