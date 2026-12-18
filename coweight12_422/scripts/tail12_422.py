"""Build 422 E2: co-weight 12 tail sample on Build 399's split engine (imported read-only; nothing written into 399).
usage: SCO=12 tail12_422.py lo hi step  -> tail residues j = 432 + rho (first zero j >= EFOLD + 1 = 23, folded mod 432)."""
import os, sys, json, time
sys.dont_write_bytecode = True
os.environ.setdefault('SCO', '12')
sys.path.insert(0, '/mnt/project-files/shadowray399/scripts')
import multiprocessing as mp
import one_co399 as O
OUT = '/mnt/project-files/coweight12_422/raw/E2_tail12_sample.txt'
if __name__ == '__main__':
    lo, hi, st = map(int, sys.argv[1:4]); e = O.eng()
    lines = [f'# co-weight s = {O.S}, EFOLD {O.EFOLD}, hot tail stages {e.stages}, J {e.J}, A {e.A}, maxbits {e.maxbits}']
    print(lines[0], flush=True); t0 = time.time()
    with mp.Pool(int(os.environ.get('COPOOL', 2))) as pool:
        for r in pool.imap(O.tjob, [432 + rho for rho in range(lo, hi, st)], chunksize=1):
            s = f"  j = {r['j'] - 432} mod 432: {'ALIVE' if r['alive'] else 'dead'} base {r['base']} kills {r['killed']} [{r['t']}s, {r['rss']} MB]"
            print(s, flush=True); lines.append(s); open(OUT, 'w').write('\n'.join(lines) + '\n')
    lines.append(f'# {len(lines) - 1} residues in {time.time() - t0:.0f}s'); open(OUT, 'w').write('\n'.join(lines) + '\n')
