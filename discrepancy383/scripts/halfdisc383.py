# Build 383 E1 (half tube): exact N_n(2^B) = #{1 <= m <= 2^B : first n parity letters admissible}
#   = #{m <= 2^B : T_cell(m) >= n + 1}, from 380's sieve (334's tree engine) run octave by octave,
# and V_n(2^B) = S(n) (2^B - 1) / 2^n with S(n) from the exact renewal recursion.
# usage: halfdisc383.py ./sieve BMAX out.json
import sys, subprocess, json
SIEVE = sys.argv[1]; BMAX = int(sys.argv[2]); out = sys.argv[3]
# renewal: greedy 3/2 digits of 1 and S(n)
from fractions import Fraction as F
d = []; r = F(1)
for j in range(300):
    x = F(3, 2) * r; dj = int(x >= 1); d.append(dj); r = x - dj
S = [1]
for n in range(1, 301): S.append(1 + sum(S[n - j] for j in range(1, n + 1) if d[j - 1]))
def hist(K0, K1):
    p = subprocess.run([SIEVE, str(K0), str(K1), '0', '100000'], capture_output=True, text=True)
    lines = p.stdout.split('\n'); f = lines[0].split()
    return list(map(int, lines[1].split()[1:])), int(f[8])
cum = [0] * 400; res = {"S": S[:200], "B": {}}
h, o = hist(1, 1)
for T, c in enumerate(h): cum[T] += c
for B in range(1, BMAX + 1):
    h, o = hist((1 << (B - 1)) + 1, 1 << B)
    for T, c in enumerate(h): cum[T] += c
    X = 1 << B
    # N_n = #{T_cell >= n + 1}
    tail = [0] * 401
    for T in range(399, -1, -1): tail[T] = tail[T + 1] + cum[T]
    nmax = max(T for T in range(400) if cum[T])
    rows = []
    for n in range(1, nmax + 1):
        N = tail[n + 1]; Vnum = S[n] * (X - 1)  # V = Vnum / 2^n
        rows.append((n, N, Vnum))
    res["B"][B] = {"rows": [(n, N, str(Vn)) for (n, N, Vn) in rows], "ovf": o, "deepest": nmax}
    if B >= 10:
        sel = [(n, N, Vn / 2 ** n) for (n, N, Vn) in rows if n in (B + 1, B + 5, B + 10, B + 20, B + 30)]
        print("B=%2d ovf %d deepest T_cell %d | " % (B, o, nmax) + " ".join("n=%d N=%d V=%.2f" % s for s in sel), flush=True)
    json.dump(res, open(out, "w"))
