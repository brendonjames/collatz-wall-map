"""Build 337: cold rerun of the E = 3840 kill. No prefilter (every a = 0 mod 6, 640 residues), fresh hash keys (seed 99), sharded.
Usage: cold337.py shard nshards"""
import sys, time
sys.path.insert(0, '/mnt/project-files/r4ghost337/scripts')
from full337 import Sieve
sh, ns = int(sys.argv[1]), int(sys.argv[2]); E = 3840; t0 = time.time()
S = Sieve(E, 20000000, seed=99)
al = [a for a in range(0, E, 6)][sh::ns]
tot, found = S.run(512, al, keep=20)
print(f'shard {sh}/{ns}: a residues {len(al)}; surviving tuples {tot}; alive a {S.alive_a}; sample {found[:3]}  [{time.time()-t0:.0f}s]', flush=True)
