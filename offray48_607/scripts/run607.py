# Build 606 driver: runs the off-ray cells one at a time through 549's exact chain (coweight606.c = byte copy of coweight549.c, compiled in /tmp,
# class mode, extra stage L = 108) at threshold TH, appending each cell's full engine output to OUT as soon as it finishes (one checkpoint per cell).
# A restart skips every cell whose block in OUT already ends with a "=>" verdict line.  No new cell starts after WALL seconds.
#   python3 -I -B run606.py ENGINE TH CELLS.txt OUT.txt WALL_S SCRATCH_DIR
import sys, os, subprocess, time, re
eng, TH, cells, out, WALL, scr = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], float(sys.argv[5]), sys.argv[6]
L108 = '108:30769400156463619560'
todo = [tuple(map(int, l.split())) for l in open(cells) if l.strip()]
done = set()
if os.path.exists(out):
    cur = None
    for l in open(out):
        m = re.match(r'cell c (\d+) t (\d+) TH (\d+):', l)
        if m: cur = (int(m.group(1)), int(m.group(2))) if int(m.group(3)) == TH else None
        if l.strip().startswith('=>') and cur: done.add(cur)
t0 = time.time(); os.makedirs(scr, exist_ok=True); n = 0
for c, t in todo:
    if (c, t) in done: continue
    if time.time() - t0 > WALL: print(f'WALL after {n} new cells', flush=True); break
    fn = os.path.join(scr, 'one.txt'); open(fn, 'w').write(f'{c} {t}\n'); s = time.time()
    r = subprocess.run([eng, str(TH), fn, L108], capture_output=True, text=True, env=dict(os.environ, CLASS='1'), cwd=scr)
    if r.returncode or '=>' not in r.stdout: raise SystemExit(f'engine failure on cell {c} {t}: ' + r.stderr[-400:])
    blk = [l for l in r.stdout.splitlines() if not l.startswith('CELLS ')]
    open(out, 'a').write('\n'.join(blk) + f'\n  (cell wall {time.time() - s:.1f} s)\n'); n += 1
    print(f'{c} {t}: {blk[-1].strip()}  [{time.time() - s:.0f} s, {len(done) + n}/{len(todo)}]', flush=True)
