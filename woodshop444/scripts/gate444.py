#!/usr/bin/env python3
"""Build 444 E1: master verifier gate.
Core tier (the queue's 350+ gate): the 7 Volume 4 suites (230) + key3_round1..4 (412-415) + key4_arena (419).
Extended tier: every per-build verifier of 416-443, run live; each build's own raw/verify.txt is restored afterwards,
so no earlier folder changes (their live output is kept under woodshop444/raw/gate/).
usage: gate444.py OUT   (exit 0 only if every suite passes in full)"""
import sys, subprocess, os, re, time, shutil
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; W = f'{PF}/woodshop444'; OUT = sys.argv[1]
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
os.makedirs(f'{W}/raw/gate', exist_ok=True)
out = []
def say(s): out.append(s); print(s, flush=True)
def run(cmd, timeout=1200):
    t0 = time.time()
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, env=env, cwd=PF, timeout=timeout)
        return r.returncode, r.stdout + r.stderr, time.time() - t0
    except subprocess.TimeoutExpired:
        return -9, 'TIMEOUT', time.time() - t0
def count(txt):
    m = re.findall(r'(\d+)\s*/\s*(\d+)\s*(?:checks )?passed|(\d+) of (\d+) checks', txt)
    if not m: return None
    a = m[-1]
    return (int(a[0]), int(a[1])) if a[0] else (int(a[2]), int(a[3]))
# core tier
say('== CORE TIER (queue gate) ==')
rc, txt, dt = run(['bash', 'reposync411/scripts/run_all_verifiers411.sh'])
open(f'{W}/raw/gate/core_vol4.txt', 'w').write(txt)
g = re.search(r'GATE: (\d+) / (\d+) PASSED, failing suites: (\d+)', txt)
core = [('Volume 4 seven suites (run_all_verifiers411.sh)', int(g.group(1)) if g else 0, int(g.group(2)) if g else 230, rc == 0 and g and g.group(1) == g.group(2), dt)]
keys = [('key3ghost412/scripts/key3_round1.py', 27), ('key3wave413/scripts/key3_round2.py', 30), ('key3lca414/scripts/key3_round3.py', 30),
        ('key3golden415/scripts/key3_round4.py', 29), ('key4synthesis419/scripts/key4_arena.py', 37)]
for path, want in keys:
    rc, txt, dt = run(['python3', '-I', '-B', path, '--verify'])
    c = count(txt)
    if path.endswith('key4_arena.py') and c and c[0] < want and 'A37' in txt:
        rc2, txt2, dt2 = run(['python3', '-I', '-B', path, '--verify'])     # A37 is a wall-clock check: one warm re-run allowed, both logged
        open(f'{W}/raw/gate/{os.path.basename(path)}.coldrun.txt', 'w').write(txt)
        rc, txt, dt = rc2, txt2, dt2; c = count(txt)
    open(f'{W}/raw/gate/{os.path.basename(path)}.txt', 'w').write(txt)
    core.append((f'{path} --verify', c[0] if c else 0, want, rc == 0 and c == (want, want), dt))
for name, a, b, ok, dt in core: say(f'   {"PASS" if ok else "FAIL"}  {name}: {a}/{b}  ({dt:.1f} s)')
ctot = sum(x[1] for x in core); cexp = sum(x[2] for x in core); cok = all(x[3] for x in core)
say(f'CORE GATE: {ctot} / {cexp} checks, {"ALL SUITES PASS" if cok else "FAILURES"}')
# extended tier
say('== EXTENDED TIER (every build verifier 416-443, live) ==')
vers = []
for d in sorted(os.listdir(PF)):
    m = re.search(r'(4[1-4]\d)$', d)
    if not m or not os.path.isdir(f'{PF}/{d}/scripts'): continue
    num = int(m.group(1))
    if not 416 <= num <= 443: continue
    v = f'{PF}/{d}/scripts/verify{num}.py'
    if os.path.exists(v): vers.append((num, d, v))
def one(item):
    num, d, v = item
    keep = f'{PF}/{d}/raw/verify.txt'; saved = open(keep).read() if os.path.exists(keep) else None
    rc, txt, dt = run(['python3', '-I', '-B', v], timeout=1500)
    if saved is not None: open(keep, 'w').write(saved)               # leave the build's archived gate file exactly as it was
    open(f'{W}/raw/gate/verify{num}.txt', 'w').write(txt)
    return num, d, rc, count(txt), dt
with ThreadPoolExecutor(max_workers=3) as ex:
    res = sorted(ex.map(one, vers))
etot = 0; eexp = 0; eok = True
for num, d, rc, c, dt in res:
    ok = rc == 0 and c is not None and c[0] == c[1]
    etot += c[0] if c else 0; eexp += c[1] if c else 0; eok &= ok
    say(f'   {"PASS" if ok else "FAIL"}  {num} {d}: {c[0] if c else "?"}/{c[1] if c else "?"}  ({dt:.0f} s)')
say(f'EXTENDED: {len(res)} build verifiers, {etot} / {eexp} checks, {"ALL PASS" if eok else "FAILURES"}')
say(f'MASTER GATE: {ctot + etot} / {cexp + eexp} checks across {len(core) + len(res)} suites -> {"PASSED" if (cok and eok) else "NOT PASSED"}')
open(OUT, 'w').write('\n'.join(out) + '\n')
sys.exit(0 if (cok and eok) else 1)
