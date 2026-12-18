"""Build 495 E2: exact cycle scan on the floor/ceil slices of mx+1, meet in the middle.
A word of length L with U ones at positions k_1 < ... < k_U gives N(w) = sum_j m^(U-j) 2^(k_j); the word is the parity
pattern of an integer cycle (x -> (m x + 1)/2 on odd, x/2 on even) iff D = 2^L - m^U divides N(w), and then x_0 = N(w)/D
(positive on floor slices, D > 0; negative on ceil slices, D < 0).
Split the positions at H = L // 2: low ones j = 1..u1 carry m^(U-j) = m^(U-u1) m^(u1-j); high ones carry 2^H times the
high half's own sum.  So D | N  <=>  m^(U-u1) N_low == -2^H N_high (mod |D|): hash the low residues, look up the high ones.
Every hit is then rebuilt and checked by running the map on x_0 for L steps; cycles are reported up to rotation with their
minimal period.  With ENGINE given, the meet-in-the-middle runs in the C engine mitm495 (same identity, 128-bit residues) and every hit is
rebuilt and re-run here in Python big integers.
usage: python3 -I -B cycles495.py m L1 L2 OUT [ENGINE]"""
import sys, math, time
from itertools import combinations
from collections import defaultdict
def half_sums(n, u, m, U_top):
    """all position subsets of size u in [0, n): N = sum_j m^(u - j) 2^(k_j) (j = 1..u from the bottom)"""
    out = []
    pw2 = [1 << k for k in range(n)]
    for c in combinations(range(n), u):
        s = 0
        for j, k in enumerate(c): s += m ** (u - 1 - j) * pw2[k]
        out.append((s, c))
    return out
def run_cycle(x, m, L):
    seq = []; y = x
    for _ in range(L):
        if y % 2: seq.append(1); y = (m * y + 1) // 2
        else: seq.append(0); y //= 2
    return y == x, seq
def main(m, L1, L2, out, engine=None):
    import subprocess
    lg = math.log2(m); lines = []
    for L in range(L1, L2 + 1):
        for U in sorted({math.floor(L / lg), math.ceil(L / lg)}):
            t0 = time.time(); D = (1 << L) - m ** U; aD = abs(D); H = L // 2; hits = []
            if engine:
                o = subprocess.run([engine, str(m), str(L), str(U)], capture_output=True, text=True, check=True).stdout.split('\n')
                assert o[-2].startswith('DONE')
                for line in o:
                    if line.startswith('HIT '):
                        mask = int(line.split()[1]); pos = [k for k in range(L) if mask >> k & 1]
                        N = sum(m ** (U - 1 - j) << k for j, k in enumerate(pos)); assert len(pos) == U and N % D == 0
                        hits.append(N // D)
            for u1 in (range(max(0, U - (L - H)), min(U, H) + 1) if not engine else []):
                u2 = U - u1
                low = defaultdict(list)
                for s, c in half_sums(H, u1, m, U):
                    low[(m ** u2 * s) % aD].append(c)
                for s, c in half_sums(L - H, u2, m, U):
                    key = (-(s << H)) % aD
                    if key in low:
                        for cl in low[key]:
                            pos = list(cl) + [H + k for k in c]
                            N = sum(m ** (U - 1 - j) << k for j, k in enumerate(pos))
                            assert N % D == 0
                            hits.append(N // D)
            cyc = {}
            for x in hits:
                ok, seq = run_cycle(x, m, L)
                assert ok
                # minimal period of the parity word, and the orbit's smallest |value| as its name
                per = next(p for p in range(1, L + 1) if L % p == 0 and seq == seq[p:] + seq[:p])
                orb = [x]; y = x
                for _ in range(per - 1):
                    y = (m * y + 1) // 2 if y % 2 else y // 2; orb.append(y)
                cyc[min(orb, key=abs)] = per
            prim = {k: v for k, v in cyc.items() if v == L}
            side = 'P (x > 0)' if D > 0 else 'N (x < 0)'
            lines.append(f'm={m} L={L} U={U} D={D:+d} side {side}: words with D | N: {len(hits)}; cycles {sorted(cyc.items())}; primitive (period L): {len(prim)}  ({time.time() - t0:.1f} s)')
            print(lines[-1], flush=True)
    open(out, 'w').write('\n'.join(lines) + '\n')
if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5] if len(sys.argv) > 5 else None)
