"""E1 stage A: for every contracting pair (Kb,U), 1<=U, 3^U<2^Kb, Kb<=KMAX, and every
period n<=NMAX, G = gcd(2^Kb-3^U, 2^n-1).  Any divisor q of D whose tapes have period
dividing n divides G, and its tapes are exactly the n-bit words that are multiples of
(2^n-1)/q.  Writes every (Kb,U,n,G) with G>1 and n = the primitive period (G not
already a divisor of gcd for a proper divisor of n is NOT filtered here)."""
import sys, gmpy2
sys.dont_write_bytecode = True
KMAX, NMAX = int(sys.argv[1]), int(sys.argv[2])
pairs = []
for Kb in range(2, KMAX+1):
    for U in range(1, Kb):
        if 3**U < 2**Kb: pairs.append((Kb, U))
print(f"# pairs {len(pairs)} KMAX {KMAX} NMAX {NMAX}", flush=True)
for n in range(2, NMAX+1):
    A = gmpy2.mpz(2)**n - 1
    p3 = [gmpy2.mpz(1)]
    for U in range(1, 160): p3.append(p3[-1]*3 % A)
    p2 = [pow(gmpy2.mpz(2), r, A) for r in range(n)]
    for Kb, U in pairs:
        G = gmpy2.gcd((p2[Kb % n] - p3[U]) % A, A)
        if G > 1:
            print(Kb, U, n, int(G))
