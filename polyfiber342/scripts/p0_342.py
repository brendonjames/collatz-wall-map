"""Build 342 P0 premise checks (exact integers).
P0.1 the m top digits of B1 (positions r >= k-m) have a phase alpha A^-1 p^(k-1+r) mod N that depends only on u0 = alpha A0^-1 mod 3^m:
     checked for every A in P_k, every m, every unit alpha mod N (k <= 4) / 400 random alphas (k = 5, 6).
     Complex check: sum_B e(alpha phi_A(B)/N) == F(A0) * sum_b e(alpha phi_A(b)/N), all A, k <= 5, 5 alphas.
     Q does NOT factor: count fibers where the B0-sum Q varies along t.
P0.2 the t-polynomial: phi_{A0 + 3^m t}(b) == sum_j c_j t^j mod N with
     A^-1 = A0^-1 sum_j (-3^m A0^-1 t)^j  (terms with jm >= 2k-1 drop),  3^k A^-2 = 3^k A0^-2 sum_j (j+1)(-3^m A0^-1 t)^j (jm >= k-1 drop).
     Checked for every A0, t, b at k = 2..7 for the three named m and every m; degree table."""
import sys, os, numpy as np, random, json
sys.path.insert(0, os.path.dirname(__file__)); from lib342 import *
out = open('/mnt/project-files/polyfiber342/raw/P0.txt', 'w')
def say(s=''): print(s, flush=True); out.write(s + '\n')
say('P0.1 frozen-phase integer check')
rng = random.Random(342)
for k in range(2, 7):
    N = 3**(2 * k - 1); units = [a for a in range(1, N) if a % 3] if k <= 4 else [rng.randrange(1, N) * 3 % N + 1 for _ in range(400)]
    units = [a for a in units if a % 3]
    mism = 0; checks = 0
    Ps = [A for A in range(1, 3**k) if A % 3]; inv = {A: pow(A, -1, N) for A in Ps}
    for m in range(1, k + 1):
        for A in Ps:
            A0 = A % 3**m; i0 = pow(A0, -1, 3**m)
            for al in units:
                u0 = al * i0 % 3**m
                for r in range(k - m, k):
                    sh = 3**(k - 1 + r)
                    checks += 1
                    if (al * inv[A] * sh) % N != (u0 * sh) % N: mism += 1
    say(f'  k = {k}: {checks} digit-phase checks, {mism} mismatches')
say('  complex factor check (all A, 5 alphas each)')
for k in range(2, 6):
    N = 3**(2 * k - 1); c = 3**k * pow(2, -1, N) % N; worst = 0; nQvar = 0; nfib = 0
    B0 = Dset(k - 1); B1 = Dset(k); Bf = (B0[None, :] + 3**(k - 1) * B1[:, None]).ravel(); b0f = np.tile(B0, len(B1))
    for al in (1, 2, 4, 7, 3**(2 * k - 2) + 1):
        for m in range(1, k + 1):
            N_, inv2, b, b0 = setup(k, m)
            for A0 in range(1, 3**m):
                if A0 % 3 == 0: continue
                F = frozen(k, m, al, A0); Qs = []
                for t in range(3**(k - m)):
                    A = A0 + 3**m * t; ai = pow(A, -1, N); c2 = c * ai % N * ai % N
                    full = np.exp(2j * np.pi * (al * ((ai * Bf - c2 * b0f * b0f) % N) % N) / N).sum()
                    part = np.exp(2j * np.pi * (al * ((ai * b - c2 * b0 * b0) % N) % N) / N).sum()
                    worst = max(worst, abs(full - F * part))
                    Qs.append(np.exp(2j * np.pi * (al * ((ai * B0 - c2 * B0 * B0) % N) % N) / N).sum())
                nfib += 1; nQvar += (np.ptp(np.abs(Qs)) > 1e-9) if len(Qs) > 1 else 0
    say(f'  k = {k}: max |full - F*part| = {worst:.2e};  fibers with |Q| varying along t: {nQvar} of {nfib}')
say('P0.2 polynomial t-expansion (exact, all A0, t, b)')
deg = {}
for k in range(2, 8):
    N = 3**(2 * k - 1); c = 3**k * pow(2, -1, N) % N
    named = {'k-1': k - 1, 'ceil((2k-1)/3)': -(-(2 * k - 1) // 3), 'floor(k/2)': max(1, k // 2)}
    row = []
    for m in range(1, k):
        _, _, b, b0 = setup(k, m); b = [int(x) for x in b]; b0 = [int(x) for x in b0]
        J1 = max(j for j in range(0, 2 * k) if j * m < 2 * k - 1); J2 = max(j for j in range(0, 2 * k) if j * m < k - 1) if k > 1 else 0
        mism = 0; chk = 0
        for A0 in range(1, 3**m):
            if A0 % 3 == 0: continue
            i0 = pow(A0, -1, N); q = (-3**m * i0) % N
            cA = [i0 * pow(q, j, N) % N for j in range(J1 + 1)]
            cB = [c * i0 * i0 * (j + 1) * pow(q, j, N) % N for j in range(J2 + 1)]
            for t in range(3**(k - m)):
                A = A0 + 3**m * t; ai = pow(A, -1, N); c2 = c * ai * ai % N
                pa = sum(cA[j] * t**j for j in range(J1 + 1)) % N; pb = sum(cB[j] * t**j for j in range(J2 + 1)) % N
                if pa != ai or pb != c2: mism += 1
                chk += 1
                if k <= 5:
                    for bb, bb0 in zip(b, b0):
                        if (ai * bb - c2 * bb0 * bb0) % N != (pa * bb - pb * bb0 * bb0) % N: mism += 1
        d = max(J1, J2); deg[(k, m)] = d
        tags = [n for n, v in named.items() if v == m]
        row.append(f'm={m}:deg {d}{"(" + ",".join(tags) + ")" if tags else ""}{"" if mism == 0 else " MISMATCH " + str(mism)}')
    say(f'  k = {k}: ' + '  '.join(row))
say('  (degree = max(J1, J2), J1 = largest j with jm < 2k-1 [A^-1 part], J2 = largest j with jm < k-1 [pinned 3^k A^-2 part])')
