"""Build 339 E1: soundness + constant for the affine-fiber theorem.
1. Affine identity: for A = a + 3^j A' (a in C_j, A' in D_(m-j), m <= 2j):  A^-1 = a^-1 - 3^j a^-2 A' (mod 3^m).
2. Fiber factorisation: |G_m(beta A^-1)| = |G_j(c)| * f_{m-j,mu}(theta) with c = beta a^-1 mod 3^j, theta = (beta a^-1 mod 3^m)/3^j, mu = beta a^-2.
3. V_m exact (m <= 15) and the recursion V_m <= V_j T_(m-j), j >= m - j, with the rigorous T's.
4. Bound B_m by the recursion, constant C = sup_m B_m / tau^m, and the M_s bound 2 B_m / 4^m vs exact M_s (s <= 16)."""
import sys, json, math, random
import numpy as np
sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib339 import *
R = '/mnt/project-files/fibercancel339/raw/'
out = open(R + 'E1_certify.txt', 'w')
def say(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n')
# rigorous T's (q = 1)
T = {}
for line in open(R + 'E1_Tn_rigorous.txt'):
    w = line.split(); T[int(w[1])] = float(w[7])
w = open(R + 'E1_T10_N256.txt').readline().split(); T[10] = float(w[7])
say('Rigorous T_n upper bounds (q = 1):', {k: round(v, 6) for k, v in sorted(T.items())})
def Tb(n, memo={}):
    if n == 0: return 1.0
    if n in memo: return memo[n]
    best = T.get(n, math.inf)
    for a in range(1, n):
        if a in T: best = min(best, T[a] * Tb(n - a))
    memo[n] = best; return best
tau = T[10]**0.1
say(f'tau = T_10^(1/10) <= {tau:.8f};  rate per trit sqrt(tau/4) = {math.sqrt(tau/4):.6f}')
# 1 & 2
random.seed(339); fails = 0; tests = 0; maxerr = 0
for _ in range(3000):
    j = random.randint(1, 9); m = random.randint(j + 1, 2 * j); M = 3**m
    a = int(random.choice(Cset(j))); Ap = int(random.choice(Dset(m - j))); A = a + 3**j * Ap
    ai = pow(a, -1, M); tests += 1
    if pow(A, -1, M) != (ai - 3**j * ai * ai * Ap) % M: fails += 1
    beta = random.randrange(1, M)
    if beta % 3 == 0: beta += 1
    x = beta * pow(A, -1, M) % M
    lhs = Gabs(np.array([x]), m)[0]
    c = beta * pow(a, -1, 3**j) % 3**j; base = beta * ai % M
    theta = base / 3**j; mu = beta * ai * ai % M
    fib = 1.0; num = (base - 3**j * mu * Ap) % (2 * 3**m)     # theta - mu A' = num / 3^j exactly; reduce in integers
    for t in range(1, m - j + 1): fib *= abs(2 * math.cos(math.pi * (num % (2 * 3**(j + t))) / 3**(j + t)))
    rhs = Gabs(np.array([c]), j)[0] * fib
    maxerr = max(maxerr, abs(lhs - rhs) / max(1, lhs))
say(f'P1 affine inverse identity: {tests} random (m, j, a, A\'), m <= 2j: {fails} failures')
say(f'P2 fiber factorisation |G_m(beta A^-1)| = |G_j(c)| f_(m-j,mu)(theta): max rel. error {maxerr:.2e} over {tests} cases')
# 3
V = {}
for m in range(1, 16):
    v, beta, arr = Vexact(m); V[m] = v * (1 + 1e-7)
    say(f'V_{m} = {v:.6f}  (argmax beta = {beta}),  V_m^(1/m) = {v**(1/m):.5f},  2 V_m/4^m = {2*v/4**m:.6f}')
viol = 0; rows = []
for m in range(2, 16):
    for j in range((m + 1) // 2, m):
        rhs = V[j] * Tb(m - j)
        if V[m] > rhs: viol += 1
        rows.append((m, j, V[m] / rhs))
say(f'P3 recursion V_m <= V_j T_(m-j) (j >= m-j), m <= 15: {len(rows)} checks, {viol} violations; tightest ratio V_m/(V_j T) = {max(r[2] for r in rows):.4f} at (m,j) = {max(rows, key=lambda r: r[2])[:2]}')
# 4. B_m by recursion (exact V for m <= 15, recursion beyond)
B = dict(V)
for m in range(16, 200):
    B[m] = min(B[j] * Tb(m - j) for j in range((m + 1) // 2, m))
C = max(B[m] / tau**m for m in range(1, 200))
tail = max(B[m] / tau**m for m in range(150, 200))
say(f'Constant: sup_(m<200) B_m/tau^m = {C:.5f}  (sup over m in [150,200): {tail:.5f}; B_m <= B_(m-10) T_10 for m >= 20 makes the ratio non-increasing along each residue class mod 10, so m < 200 suffices)')
say('THEOREM CHECK: M_s <= 2 B_m / 4^m <= 2C (tau/4)^m, m = floor(s/2)')
for s in range(2, 17):
    m = s // 2; ex = exactM(s); bd = 2 * B[m] / 4**m
    say(f'  s = {s:2d}: exact M_s = {ex:.6f}   new bound 2B_m/4^m = {bd:.6f}   301 bound 1.294*0.857357^m = {1.294*0.857357**m:.6f}   sound: {ex <= bd}')
json.dump(dict(T=T, tau=tau, rate=math.sqrt(tau / 4), C=C, V={k: v for k, v in V.items()}), open(R + 'E1_certify.json', 'w'), indent=1)
for m in (16, 20, 32, 50, 100, 200):
    say(f'  m = {m}: new 2B_m/4^m <= {2*B.get(m, C*tau**m)/4**m:.3e}   301 (0.2425 for s>=32): {0.2425*0.857357**m:.3e}')
