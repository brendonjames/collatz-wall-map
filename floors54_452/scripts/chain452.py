"""Build 452 E1: time-boxed full chain L=72 -> 48 -> 54 -> 78 -> 108 at threshold T=52, one L=72 parent cell batch at a time.
A parent cell is certified (wt_3(2^n) >= 52 on the whole cell) only when every descendant clears 52 at some stage.
usage: python3 -I -B chain452.py coldlift_bin sweep50.txt outdir deadline_seconds batch_size"""
import subprocess, sys, time, os
binp, sweep, outd, dl, bs = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), int(sys.argv[5])
o72 = 70607251260
stages = [(48, 51840), (54, 53003160), (78, 27032094180), (108, 30769400156463619560)]
cells = [tuple(l.split()) for l in open(sweep)]
cells.sort(key=lambda t: (int(t[0]), int(t[2])))          # hardest (lowest L=72 bound) first
t0 = time.time(); log = open(os.path.join(outd, 'E1_chain_T52.txt'), 'w'); done = 0; cert = 0
env = dict(os.environ, OMP_NUM_THREADS='4')
log.write(f'== full chain T=52, {len(cells)} L=72 parent cells (Bw<=50), batches of {bs}, ordered by bound\n')
while done < len(cells) and time.time() - t0 < dl:
    batch = cells[done:done + bs]; fin = '/tmp/x452/b_in.txt'
    open(fin, 'w').write(''.join(' '.join(c) + '\n' for c in batch))
    Mod = o72; info = []; cur = fin
    for L, oL in stages:
        fo = f'/tmp/x452/b_{L}.txt'
        r = subprocess.run([binp, str(L), str(oL), str(Mod), '52', cur, fo], capture_output=True, text=True, env=env).stdout.strip().splitlines()
        h = r[-2].split(':', 1)[1].strip(); s = r[-1].split(); nsurv = int(s[s.index('52:') + 1]); Mod = int(s[-1])
        info.append(f'L{L}: surv {nsurv} | min-hist {h}'); cur = fo
        if nsurv == 0: break
    ok = nsurv == 0; done += len(batch); cert += len(batch) if ok else 0
    bnd = sorted(set(int(c[0]) for c in batch))
    log.write(f'batch {done - len(batch)}..{done - 1} (bounds {bnd}): {"CLEARED" if ok else "SURVIVORS"} t={time.time() - t0:.0f}s\n   ' + '\n   '.join(info) + '\n'); log.flush()
log.write(f'== stopped: {done} of {len(cells)} parents processed, {cert} certified >= 52, elapsed {time.time() - t0:.0f}s\n')
log.close()
