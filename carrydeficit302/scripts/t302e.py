import sys; sys.path.insert(0,'/mnt/project-files/carrydeficit302/scripts')
from runsieve302 import *
pool = harvest(3_000_000)
Lx = 2**8 * 3**7
def xp(k): return pick_primes(pool, Lx, k, 0, 62, must=[257, 17497, 52489])
import runsieve302 as rs; rs.LIFT2[0]=10
R=int(sys.argv[1]); Lb=int(sys.argv[2]); kmax=int(sys.argv[3]); bud=float(sys.argv[4]); sh=(int(sys.argv[5]),int(sys.argv[6]))
st = walk(R, 6, kmax, Lb, 10, Lx, xp, pool, budget=bud, shard=sh)
print('RESULT', {k:v for k,v in st.items() if k!='open'}, len(st['open']), st['open'])
