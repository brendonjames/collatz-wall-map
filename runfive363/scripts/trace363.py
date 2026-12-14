# Build 363 P0.2: collapse trace of the two-clock certificate for the R = 4 ghost.
import subprocess, os
B = '/tmp/b361/r4min363'; RAW = '/mnt/project-files/runfive363/raw/'
def run(E, S, aspec):
    r = subprocess.run([B, str(E), '10', '1', '1', '512', aspec, ','.join(map(str, S))], capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS='1'))
    surv = int(r.stdout.split('survivors ')[1].split(';')[0]); al = []
    for ln in r.stdout.splitlines():
        if ln.strip().startswith('alive a:'): al = [int(t) for t in ln.split(':')[1].split()]
    return surv, al
out = []
def log(s): out.append(s); print(s, flush=True); open(RAW + 'P02_trace.txt', 'w').write('\n'.join(out) + '\n')
log('Clock 768, a = 0 mod 6 (128 residues), depth-10 lens on throughout. Goal: force 128 | a.')
S = []
for p in [None, 769, 193, 97, 13]:
    if p: S.append(p)
    s, al = run(768, S, 'step:6')
    log(f'  primes {S}: survivors {s}, alive a-residues {len(al)}; of them not divisible by 128: {len([a for a in al if a % 128])}  {al if len(al) <= 12 else ""}')
A128 = ','.join(str(a) for a in range(0, 1280, 128))
log('Clock 1280, a = 0 mod 128 only (10 residues), depth-10 lens on throughout. Goal: 0 survivors.')
S = []
for p in [None, 641, 257, 17]:
    if p: S.append(p)
    s, al = run(1280, S, 'list:' + A128)
    log(f'  primes {S}: survivors {s}, alive a-residues {al}')
