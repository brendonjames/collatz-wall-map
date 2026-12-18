# Build 443 P0: does the <2> mod p coset restriction on the carry constants generalise to composite moduli?
# States (k, c) of T_p(x) = (p x + 1)/2 or x/2, propagated exactly (distinct states only) to depth t.
# For each modulus m, count the distinct residues c mod m over states with k >= j (j = number of p-factors in m, at least 1),
# against: |<2> mod p^j| x (all residues of the part coprime to p) -- the "lift only" prediction.
# usage: p0_443.py T OUT
import sys, math
sys.dont_write_bytecode = True
TS = [int(x) for x in sys.argv[1].split(',')]; OUT = sys.argv[2]
out = []
def say(s): out.append(s); print(s, flush=True)
def states(p, T):
    S = {(0, 0)}
    for _ in range(T):
        N = set()
        for k, c in S:
            pk = p ** k
            x = c if c % 2 == 0 else c + pk; N.add((k, x // 2))
            x = c if c % 2 == 1 else c + pk; N.add((k + 1, (p * x + 1) // 2))
        S = N
    return S
def order(a, m):
    if math.gcd(a, m) != 1: return None
    o, x = 1, a % m
    while x != 1: x = x * a % m; o += 1
    return o
def vp(m, p):
    j = 0
    while m % p == 0: m //= p; j += 1
    return j, m
def subgroup(a, m):
    s = {1 % m}; x = a % m
    while x not in s: s.add(x); x = x * a % m
    return s
def allowed(r, m, pf, j, p):
    if j == 0: return True
    pj = pf ** j; rr = r % pj
    if p == 9: return math.gcd(rr, 3) == 1
    return rr in subgroup(2, pj)
for T, p in [(T, p) for T in TS for p in (3, 5, 7, 9, 17)]:
    S = states(p, T)
    pf = 3 if p == 9 else p                 # the prime under p (9 = 3^2)
    mods = sorted({p, p * p, p ** 3} | {d for d in range(3, p * p) if (p * p - 1) % d == 0 and d % 2 == 1} | {p * 3 if p != 3 else 15, 5 * p if p != 5 else 21})
    say(f'p = {p}: {len(S)} states at depth t = {T}; ord_p(2) = {order(2, p)}; 2^ord mod p^2 = {pow(2, order(2, p), p * p)} (1 would mean a self-square prime; then the lift could tighten)')
    for m in mods:
        j, q = vp(m, pf)
        jj = max(1, -(-j // (2 if p == 9 else 1)))         # p-power depth needed: k >= ceil(j / v_pf(p))
        sel = [c for k, c in S if k >= jj]
        res = {c % m for c in sel}; got = len(res)
        inside = all(allowed(r, m, pf, j, p) for r in res)
        if j > 0:
            pj = pf ** j
            G = subgroup(2, pj) if p != 9 else {r for r in range(pj) if math.gcd(r, 3) == 1}
            # prediction: residues r mod m with r mod pf^j in the allowed set (<2> mod p^j, or the units for p = 9), anything mod q
            pred = len(G) * q
        else:
            pred = m
        say(f'   m = {m} ({pf}^{j} x {q}): states with k >= {jj}: {len(sel)}; distinct c mod m: {got}; lift-only prediction {pred}; '
            f'every residue inside the lift set: {inside}; {"FULL" if got == pred else f"coverage {got / pred:.3f} (ord_(p^j)(2) = {order(2, pf ** j) if p != 9 else order(2, 3 ** j)} > depth {T}: not all powers of 2 reachable yet)"}')
    # the proof ingredient: <2> mod p^j is the full preimage of <2> mod p when 2^ord_p(2) != 1 mod p^2
    if p != 9:
        full = all(len(subgroup(2, p ** j)) == order(2, p) * p ** (j - 1) for j in (1, 2, 3, 4))
        say(f'   |<2> mod p^j| = ord_p(2) p^(j-1) for j <= 4: {full}  => <2> mod p^j = all lifts of <2> mod p: the restriction lifts, it never compounds')
open(OUT, 'w').write('\n'.join(out) + '\n')
