# Build 380 E2.2: the rational-offset denominator law, checked exactly, and the ghost-locked rationals that refute a Q/2 + 1 bound.
import sys, os, random
from fractions import Fraction as F
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
def v(n, p):
    c = 0
    while n and n % p == 0: n //= p; c += 1
    return c
def life(eta, cap=400):
    x = eta
    for t in range(cap):
        if x - (x.numerator // x.denominator) >= F(1, 2): return t
        x = x * F(3, 2)
    return cap
random.seed(380)
print("== (a) denominator law: eta = A/B (lowest terms), B = 2^a 3^b Q; denom((3/2)^t eta) = 2^{a + max(0, t - v2(A))} * 3^{max(0, b - t)} * Q ==")
bad = 0; tests = 0
for _ in range(20000):
    B = random.randint(1, 5000); A = random.randint(B, 10 ** 6 * B)
    if random.random() < 0.3: A *= 2 ** random.randint(1, 30)
    g = gcd(A, B); A //= g; B //= g
    a, b = v(B, 2), v(B, 3); Q = B // (2 ** a * 3 ** b); vA = v(A, 2)
    x = F(A, B)
    for t in range(0, 70):
        pred = 2 ** (a + max(0, t - vA)) * 3 ** max(0, b - t) * Q
        tests += 1
        if x.denominator != pred: bad += 1
        x *= F(3, 2)
print(f"  {tests} (eta, t) pairs, failures {bad}")
print("  So the odd part stays Q (after the 3s are used up), and the 2-part grows by exactly one per step once t > v2(A).")
print("  Lock length (offset denominator divides Q, i.e. 'parity lock') = v2(A) steps exactly; it is finite for every A != 0.")
print("\n== (b) ghost-locked rationals: eta = k0 + 9/19 with k0 = (-9/19 mod 2^N), the shadow of the (100) ghost ==")
for N in (8, 16, 24, 32, 40, 48, 56, 64):
    M = 2 ** N; k0 = (-9 * pow(19, -1, M)) % M
    if k0 == 0: continue
    eta = k0 + F(9, 19); A = eta.numerator
    L = life(eta)
    print(f"  N={N}: k0={k0} ({k0.bit_length()} bits), eta = {A}/19, v2(A) = {v(A, 2)}, survives {L} steps  (the brief's Q/2 + 1 bound would be 10)")
print("  Proof: A = 19 k0 + 9 = 0 mod 2^N, so (3/2)^t eta = 3^t (A/2^t)/19 has odd denominator 19 for t <= N, and its fractional")
print("  part follows the ghost's offsets 9/19 -> 4/19 -> 6/19 -> 9/19 ..., all below 1/2, so it survives at least N steps (PROVED).")
for (W, u0, Q) in (('(1000)', 27, 65),):
    print(f"\n== same for the {W} ghost: eta = k0 + {u0}/{Q}, k0 = (-{u0}/{Q} mod 2^N) ==")
    for N in (16, 32, 48, 64):
        M = 2 ** N; k0 = (-u0 * pow(Q, -1, M)) % M; eta = k0 + F(u0, Q)
        print(f"  N={N}: k0={k0}, survives {life(eta)} steps")
