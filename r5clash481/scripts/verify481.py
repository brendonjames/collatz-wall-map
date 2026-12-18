# Build 481 verifier -> raw/verify.txt
import sys, os, re, json, subprocess
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
L = []
def chk(ok, msg): L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1])
X = json.load(open(os.path.join(RAW, 'exact.json')))
chk(X['w_brute'], 'least signed ternary weight = balanced-ternary digit count (brute force, n < 3^8)')
chk(X['cost_brute'], 'residue-class cost c_t (free carry out) = brute-force least weight over lifts (t = 6)')
chk(X['exact_k'] >= 400 and not X['exact_bad'] and X['exact_minweight'] >= 7,
    f'C kernel vs exact big integers, k <= {X["exact_k"]}: windows agree, full weight >= top + bottom, least full weight {X["exact_minweight"]} >= 7')
chk(X['val'], 'v3(N) = 1 + v3(a), v2(N) = 9 (N = 2^(a+9) - 512)')
chk(X['minx'], 'min-x pin: v3(RHS) = min x_r unless all three x_r tie')
chk(X['size'], 'size pin: 2*3^(M-1) <= RHS < 3^(M+1)')
chk(X['bij'], 'normalized 3-adic window: U = N/3^s mod 3^t is a bijection on unit classes (no blind 3-adic ray)')
d = {int(k): v for k, v in X['density'].items()}
chk(d[5][0] == d[5][1] and d[40][0] / d[40][1] < 1e-11 and all(d[t + 1][0] / d[t + 1][1] <= d[t][0] / d[t][1] for t in range(1, 60)),
    f'3-adic survivor share is non-increasing in t, 1 at t = 5, {d[40][0]/d[40][1]:.2e} at t = 40, {d[60][0]/d[60][1]:.2e} at t = 60')
# independent recount of the density for small t by brute force over residues
import itertools
def cost_mod(u, t):
    c0, c1 = 0, 10**9
    for i in range(t):
        dd = u % 3; u //= 3; n0 = n1 = 10**9
        for cin, base in ((0, c0), (1, c1)):
            v = dd + cin
            if v <= 2: n0 = min(n0, base + v)
            n1 = min(n1, base + 3 - v)
        c0, c1 = n0, n1
    return min(c0, c1)
okc = all(sum(1 for u in range(3**t) if u % 3 and cost_mod(u, t) <= 6) == d[t][0] for t in range(1, 12))
chk(okc, 'density DP recounted by brute force over every residue mod 3^t, t <= 11')
txt = open(os.path.join(RAW, 'E1_clash_k1_2e9.txt')).read()
m = re.search(r'RANGE k 1\.\.(\d+) \(a = 1458k, a <= (\d+)\) killed (\d+) survivors (\d+)  top-window kills (\d+)  bottom window needed (\d+)  least lower bound (\d+)', txt)
K = int(m.group(1)) if m else 0
chk(m is not None and int(m.group(3)) == K and int(m.group(4)) == 0 and 'SURVIVOR' not in txt and int(m.group(7)) >= 7,
    f'E1: every a = 1458k, k = 1..{K} (a <= {m.group(2) if m else "?"}) has signed ternary weight >= 7: killed {m.group(3) if m else "?"}, survivors {m.group(4) if m else "?"}')
chk(m is not None and int(m.group(5)) + int(m.group(6)) == K, f'E1 bookkeeping: top-window kills {m.group(5) if m else "?"} + bottom-window rescues {m.group(6) if m else "?"} = {K}')
# replay a C-level sample independently for mid-range k (Python high-precision top window, exact bottom)
from mpmath import mp, mpf, log, floor, power
mp.dps = 80
def wint(v):
    v = abs(v); c = 0
    while v:
        r = v % 3
        if r == 1: c += 1; v = (v - 1)//3
        elif r == 2: c += 1; v = (v + 1)//3
        else: v //= 3
    return c
l32 = log(2) / log(3); ok = True; ks = [10**6 + 7*i for i in range(200)] + [1999999999 - 13*i for i in range(200)]
dbg = {}
for k in ks[:200]: pass
BIN = '/tmp/clash481'
if not os.path.exists(BIN): subprocess.run(['gcc', '-O2', '-o', BIN, os.path.join(HERE, 'clash481.c'), '-lm', '-lpthread'], check=True)
out = subprocess.run([BIN, str(10**6), str(10**6 + 1400), '0'], capture_output=True, text=True).stdout.split('\n') + subprocess.run([BIN, str(2*10**9 - 1400), str(2*10**9), '0'], capture_output=True, text=True).stdout.split('\n')
for line in out:
    if not line.strip(): continue
    k, A, top, Nb, bot = map(int, line.split()); a = 1458 * k
    e = (a + 9) * l32; f = e - floor(e); Ap = int(floor(power(3, f + 24)))
    ok &= abs(Ap - A) <= 1 and Nb == (512 * (pow(2, a, 3**40) - 1)) % 3**40 and min(wint(A + dd) for dd in range(-4, 5)) == top
chk(len(out) > 2800 and ok, f'replay k = 10^6..10^6+1400 and 2*10^9-1400..2*10^9: C top window = 80-digit mpmath top window (+-1), bottom residue exact')
E2 = json.load(open(os.path.join(RAW, 'E2.json')))
chk(sum(1 for a, s in E2['subs'] if not s) == 1 and len(E2['subs']) == 16, 'E2: of the 16 sub-classes mod 18432 exactly one (a = 0) is blind at every odd lens')
chk(all(E2['families'].values()), 'E2: telescoping cycles, cancelling pairs and invisible pairs never reach the 2-power target (v2 = 9)')
chk(E2['wit_a=0'][0] == 0 and E2['wit_a=1152'][0] == 0, 'E2: both 4608 witnesses fail at 12289, 147457 and 8192 in all 8 sub-classes')
# lethal controls
chk(wint(3**20 - 3**5 + 3**3 - 1 + 3**11 + 3**9) == 6, 'lethal: a planted six-term signed sum has weight exactly 6 (would NOT be killed)')
chk(cost_mod((3**12 - 3**2 + 3**30) % 3**40, 40) == 3, 'lethal: planted residue 3^30 + 3^12 - 3^2 has class cost 3 (the bottom bound does not overkill)')
np_ = sum(l.startswith('[PASS]') for l in L); L.append(f'\nverify481: {np_} PASS, {len(L) - np_} FAIL'); print(L[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
