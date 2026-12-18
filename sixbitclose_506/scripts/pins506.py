"""Build 506 shared helpers: the mod 8 / mod 3 pin table for a >= 1 slices, and the sieve job line.
Imported only by this build's own scripts (run with python3 -I -B, so no bytecode is written)."""
MM = 5 * 17 * 257 * 65537
T = 18
def o3_of(fixed):
    """fixed = the non-zero fixed bits g < h < ... (all < T).  Free bits are >= T >= 3, so LHS mod 8 = (1 + sum 2^x) mod 8
    over the fixed bits.  RHS = 3^a + 3^b + 3^c == 3 + 2 * o3 (mod 8), o3 = number of odd exponents among a, b, c."""
    L8 = (1 + sum(1 << x for x in fixed)) % 8
    sols = [o for o in range(4) if (3 + 2 * o) % 8 == L8]
    assert len(sols) == 1, (fixed, L8, sols)
    return L8, sols[0]
def cp_of(o3):
    """cell parity: a cell is an unordered pair of two of the three trit exponents (the third is forced by the 2-adic log).
    The equation is symmetric in a, b, c, so any two of them may form the cell.  o3 = 3 or 2: two odd ones exist -> odd pairs;
    o3 = 0 or 1: two even ones exist -> even pairs.  Either way 2^15 * (2^15 + 1) / 2 = 536,887,296 cells."""
    return 1 if o3 >= 2 else 0
def mask_of(fixed, nf):
    """mod 3 (a >= 1): 0 == 1 + sum_{5 non-zero bits} (-1)^x, i.e. 6 - 2 * (#odd) == 0 (mod 3), so #odd in {0, 3} over the
    five non-zero bits.  With q odd fixed bits the free odd count n must satisfy q + n in {0, 3}."""
    q = sum(x & 1 for x in fixed)
    return sum(1 << n for n in range(nf + 1) if q + n in (0, 3))
def line(tag, E, m):
    return f'{tag} {m} {E % (1 << T)} {E % MM} {E % 41} {E % 193} {E % 97} {E % 414721} {E % 23041}\n'
def args(BIN, W, NF, MASK, CP, E, STEP=1):
    return [BIN, str(W), str(NF), str(T), str(MASK), str(CP), str(E % (1 << T)), str(E % MM),
            str(E % 41), str(E % 193), str(E % 97), str(E % 414721), str(E % 23041), str(STEP)]
CENSUS_FILE = '/mnt/project-files/sixbitw3_457/raw/P0.txt'
def census():
    import re
    out = []
    for l in open(CENSUS_FILE):
        m = re.match(r'\s*(\d+) = ((?:2\^\d+(?: \+ )?)+) = ((?:3\^\d+(?: \+ )?)+)\s*$', l)
        if m and m.group(3).count('3^') == 3:
            bits = [int(x) for x in re.findall(r'2\^(\d+)', m.group(2))]; trits = [int(x) for x in re.findall(r'3\^(\d+)', m.group(3))]
            N = int(m.group(1)); assert N == sum(1 << b for b in bits) == sum(3 ** t for t in trits)
            out.append((N, tuple(bits), tuple(trits)))
    return out
