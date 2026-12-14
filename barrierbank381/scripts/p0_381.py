# Build 381 P0: exact cone-word counts N_T (3^{U_t} >= 2^t for t = 1..T) by dynamic programming over U (big integers),
# the survival law N_T/2^T against c0 T^{-3/2} (mu*/2)^T, the identity log2 mu* = H(log_3 2), the two-stage optimum,
# the zero-parameter record curve for B-bit seeds, and the B_{3,2} constants (floats only for printed constants).
import sys, math, json
TMAX = int(sys.argv[1]); out = sys.argv[2]
umin = []
U = 0
for t in range(TMAX + 2):
    while 3 ** U < 2 ** t: U += 1
    umin.append(U)
# DP: cnt[U] = number of words of length t with U ones, inside the cone at every step 1..t
cnt = {0: 1}; NT = [1]
for t in range(1, TMAX + 1):
    new = {}
    for u, c in cnt.items():
        for d in (0, 1):
            u2 = u + d
            if u2 >= umin[t]: new[u2] = new.get(u2, 0) + c
    cnt = new; NT.append(sum(cnt.values()))
json.dump([str(x) for x in NT], open(out, 'w'))
L3 = math.log2(3); p = 1 / L3
H = lambda q: -q * math.log2(q) - (1 - q) * math.log2(1 - q)
# mu* by minimising 2^-th + (3/2)^th (golden section on floats, printed only)
f = lambda th: 2 ** (-th) + 1.5 ** th
a, b = 0.0, 3.0
for _ in range(200):
    c1, c2 = a + (b - a) * 0.382, a + (b - a) * 0.618
    if f(c1) < f(c2): b = c2
    else: a = c1
th = (a + b) / 2; mu = f(th)
print(f"theta* = {th:.10f}, mu* = {mu:.10f}, log2 mu* = {math.log2(mu):.10f}, H(log_3 2) = H({p:.10f}) = {H(p):.10f}")
print(f"tilted odd-step probability (3/2)^th/mu* = {1.5 ** th / mu:.10f} vs log_3 2 = {p:.10f}")
Lam = 1 - math.log2(mu)
print(f"Lambda = 1 - log2 mu* = {Lam:.10f} bits per step; 1/Lambda = {1 / Lam:.6f} total steps per bit; kappa_cone = 1/Lambda - 1 = {1 / Lam - 1:.6f}")
print(f"two-stage optimum: r* = H(p)/(1 - H(p)) = {H(p) / (1 - H(p)):.6f}, attained at u* = v* = p, banked height h* = u* log2 3 - 1 = 0")
print("\nexact survival law: N_T / 2^T against (mu*/2)^T T^(-3/2):")
for T in (10, 20, 50, 100, 200, 400, 800, TMAX):
    P = NT[T] / 2 ** T
    print(f"  T={T}: N_T/2^T = {P:.6e}, ratio to (mu*/2)^T T^-1.5 = {P / ((mu / 2) ** T * T ** -1.5):.5f}")
# zero-parameter record curve: E_B(L) = 2^(B-1) N_L / 2^L ; predicted max life = L where E_B crosses 1 (and median: ln 2)
print("\nzero-parameter record prediction for B-bit seeds (life L = steps inside the cone):")
pred = {}
for B in range(5, 61):
    Ls = [L for L in range(1, TMAX + 1) if 2 ** (B - 1) * NT[L] >= 2 ** L]
    Lone = max(Ls)
    # expected maximum: sum over L of P(max >= L) = 1 - exp(-E_B(L))
    Emax = sum(1 - math.exp(-min(50.0, (2 ** (B - 1) * NT[L]) / 2 ** L)) for L in range(1, TMAX + 1))
    pred[B] = (Lone, Emax)
    print(f"  B={B}: last L with E >= 1: {Lone}; expected max life sum_L (1 - e^-E) = {Emax:.2f}; implied R = {Emax - B:.2f}, R/B = {(Emax - B) / B:.3f}")
json.dump({B: v for B, v in pred.items()}, open(out.replace('.json', '_pred.json'), 'w'))
# B_{3,2}
phi = lambda th: 0.5 * 2 ** (-th) + 0.25 * 0.75 ** th + 0.25 * 1.125 ** th
a, b = 0.0, 10.0
for _ in range(300):
    c1, c2 = a + (b - a) * 0.382, a + (b - a) * 0.618
    if phi(c1) < phi(c2): b = c2
    else: a = c1
t32 = (a + b) / 2; rho = phi(t32)
qH, qS, qL = 0.5 * 2 ** (-t32) / rho, 0.25 * 0.75 ** t32 / rho, 0.25 * 1.125 ** t32 / rho
bits = qH + 2 * qS + 3 * qL
cstar = 1 / -math.log2(rho)
print(f"\nB_3,2: theta* = {t32:.10f}, rho = {rho:.10f}, -log2 rho = {-math.log2(rho):.10f}, c* = 1/(-log2 rho) = {cstar:.10f} returns per bit (Build 299: 1.0314078199)")
print(f"  tilted letter mix H/S/L = {qH:.4f}/{qS:.4f}/{qL:.4f}; tilted drift = {qH * -1 + qS * math.log2(0.75) + qL * math.log2(1.125):.6f} bits per return (0 at the saddle)")
print(f"  bits consumed per return under the tilt = {bits:.6f}; active-tape returns per bit = {1 / bits:.6f}; ringdown slope kappa = c* - 1/bits = {cstar - 1 / bits:.6f} returns per bit")
print(f"  check: per-bit exponent = -log2 rho / bits = {-math.log2(rho) / bits:.6f} ; entropy of tilted letters per bit = {-(qH * math.log2(qH / 0.5) + qS * math.log2(qS / 0.25) + qL * math.log2(qL / 0.25)):.6f}")
