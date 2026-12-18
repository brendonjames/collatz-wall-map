"""Build 420 verifier: plain-integer rechecks of everything the report claims (no sieve tables)."""
import sys, re, subprocess, os, random
sys.dont_write_bytecode = True
from math import lcm
from sympy import n_order
PF = '/mnt/project-files'; R = f'{PF}/r5kill420/raw'; BIN = '/tmp/k420/r5kill420'
res = []
def ck(ok, msg): res.append(ok); print(f'[{"PASS" if ok else "FAIL"}] {msg}')
A = [5, 7, 13, 17, 19, 37, 73, 97, 193, 577, 769]; B = [1153]; C = [257, 18433]
L4608 = A + B + C; L13824 = L4608 + [109, 433, 3457]
def holds(a, X, Cc, primes):
    for p in primes + [2048]:
        lhs = (-512) % p if p == 2048 else (pow(2, a + 9, p) - 512) % p
        if sum(pow(3, x, p) * (pow(3, c, p) - 1) for x, c in zip(X, Cc)) % p != lhs: return False
    return True
ck(all(4608 % n_order(3, p) == 0 and 4608 % n_order(2, p) == 0 for p in L4608), 'P0: all 14 odd lenses have both clocks dividing 4608')
ck(all(n_order(3, p) % 144 == 0 or 144 % n_order(3, p) == 0 for p in A) and all(144 % n_order(3, p) == 0 for p in A), 'level A: the 11 primes have 3-clock dividing 144')
ck(lcm(*[n_order(2, p) for p in L4608]) == 2304, 'a enters only through a mod 2304 (lcm of 2-clocks)')
ck(all(1152 % n_order(2, p) == 0 for p in A), 'zero sector: for a = 0 mod 1152 the left side is 0 mod every level-A prime')
ck(n_order(3, 18433) == 4608 and n_order(3, 1153) == 576 and n_order(3, 257) == 256, 'top lenses: 3-clocks 4608 (18433), 576 (1153), 256 (257)')
txt = open(f'{R}/E1_4608_generic126.txt').read()
rows = re.findall(r'a=(\d+) Atriples\(sorted\)=(\d+) count=(\d+)', txt)
ck(len(rows) == 126 and all(int(a) % 18 == 0 and int(a) % 1152 for a, _, _ in rows) and all(t == '0' and c == '0' for _, t, c in rows),
   'stored E1: all 126 classes a = 0 mod 18, a != 0 mod 1152 die already at level A (0 triples mod 144)')
if not os.path.exists(BIN):
    os.makedirs('/tmp/k420', exist_ok=True); subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', BIN, f'{PF}/r5kill420/scripts/r5kill420.c'])
rng = random.Random(420); pick = rng.sample([int(a) for a, _, _ in rows], 3)
out = subprocess.run([BIN, '4608', '144', '576', ','.join(map(str, A)), '1153', '257,18433,p2^11', ','.join(map(str, pick))], capture_output=True, text=True, env=dict(os.environ, OMP_STACKSIZE='64M')).stdout if os.path.exists(BIN) else ''
ck(out.count('Atriples(sorted)=0 count=0') == 3, f'fresh rerun of 3 random generic classes {pick}: dead' )
for f, prim in [('E1_4608_zero_sector_exist.txt', L4608), ('E2_13824_exist.txt', L13824)]:
    for a, x, c in re.findall(r'a=(\d+) .*?witness x=\(([\d,]+)\) c=\(([\d,]+)\)', open(f'{R}/{f}').read()):
        X = list(map(int, x.split(','))); Cc = list(map(int, c.split(',')))
        ck(holds(int(a), X, Cc, prim), f'{f}: witness a={a} x={X} c={Cc} satisfies all {len(prim)} odd lenses + mod 2048 (plain pow)')
b = open(f'{R}/CTRL_brute.txt').read()
eng = [int(v) for v in re.findall(r'TOTAL count=(\d+)', b)]; br = [int(v) for v in re.findall(r'^total (\d+)', b, re.M)]
ck(eng == br and len(eng) == 3, f'engine = brute force on 3 small configurations (13 a-classes): {eng}')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
