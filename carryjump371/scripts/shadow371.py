"""Build 371 E2: thinning the 2^8 shadow sub-class (c = 8, n = 8 mod o72) of the mirror co-weight map with L = 78.
For each of the 22,607 lifts n mod lcm(o72, o78) and each D mod lcm(144, 156) = 1872, the joint co-weight bound is
  9 + max(S3(rep0(Q72_e - 0)), S3(rep0(Q78_e' - A78)))   e = D - 13 mod 144, e' = D - 13 mod 156, A78 = (2^n - 256) mod 3^78 - 1;
the floor of a lift is the min over D.  Each L gives a valid bound, so the max does.  Output: histogram of lift floors, the lifts below 34."""
import json, time
from multiprocessing import Pool
def S3(x):
    s = 0
    while x: x, d = divmod(x, 3); s += d
    return s
P13 = 3**13; o72 = 70607251260; o78 = 27032094180
M72 = 3**72 - 1; M78 = 3**78 - 1
T72 = [S3((P13 * ((3**e - 1) // 2)) % M72) for e in range(144)]
Q78 = [(P13 * ((3**e - 1) // 2)) % M78 for e in range(156)]
assert (3**156 - 1) % (2 * M78) == 0
def work(js):
    st = pow(2, o72, M78); out = []
    for j in js:
        n = 8 + o72 * (j + 1); A = (pow(2, n, M78) - 256) % M78
        B78 = [S3((q - A) % M78) for q in Q78]
        f = min(max(T72[D % 144], B78[D % 156]) for D in range(1872))
        out.append((9 + f, j, A == 0))
    return out
if __name__ == '__main__':
    t0 = time.time()
    with Pool(4) as p: res = [x for part in p.map(work, [range(i, 22607, 64) for i in range(64)]) for x in part]
    h = {}
    for f, j, z in res: h[f] = h.get(f, 0) + 1
    low = sorted((f, j, z) for f, j, z in res if f < 34)
    txt = (f'shadow sub-class c = 8, n = 8 mod o72, lifted by n mod lcm(o72, o78) (22,607 lifts) x D mod 1872, {time.time()-t0:.0f} s\n'
           f'histogram of lift floors: {dict(sorted(h.items()))}\nlifts below 34: {[(f, (8 + o72 * (j + 1)) % (o72 * 22607), z) for f, j, z in low]}\n')
    open('/mnt/project-files/carryjump371/raw/E2_shadow78.txt', 'w').write(txt); print(txt)
