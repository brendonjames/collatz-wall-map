"""Build 624: 589's cycles589.py with the filter-hit change for mitm624 (searching mod |D|/p): a HIT whose N(w) is not divisible by
the full |D| is counted as a filter hit and dropped; everything else unchanged.
--- 589's header ---
Build 589: copied verbatim from stripswap535/scripts/cycles535.py (read-only).
Build 535 E2 driver: one floor/ceil slice of mx+1 through the segmented engine mitm535, then every hit rebuilt in exact
big integers (D | N(w) re-checked), run through the map for L steps, and named by its minimal period and the smallest |value|
on its orbit.  Same word convention as 495: N(w) = sum_j m^(U-j) 2^(k_j), x_0 = N(w) / D.
Peak memory of the engine is read from the operating system (maximum resident set of the child).
usage: python3 -I -B cycles535.py ENGINE m L U MAXMB   (one result line to stdout)"""
import sys, subprocess, time, resource
def run_cycle(x, m, L):
    seq = []; y = x
    for _ in range(L):
        if y % 2: seq.append(1); y = (m * y + 1) // 2
        else: seq.append(0); y //= 2
    return y == x, seq
def main(engine, m, L, U, maxmb):
    t0 = time.time(); D = (1 << L) - m ** U
    o = subprocess.run([engine, str(m), str(L), str(U), str(maxmb)], capture_output=True, text=True, check=True).stdout.split('\n')
    done = o[-2].split(); assert done[0] == 'DONE'
    rss = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024.0
    hits = []; fh = 0
    md = [l for l in o if l.startswith('MODDIV ')]
    for line in o:
        if line.startswith('HIT '):
            mask = int(line.split()[1]); pos = [k for k in range(L) if mask >> k & 1]
            N = sum(m ** (U - 1 - j) << k for j, k in enumerate(pos)); assert len(pos) == U
            if N % D: fh += 1; continue
            hits.append(N // D)
    assert len(hits) + fh == int(done[1])
    cyc = {}
    for x in hits:
        ok, seq = run_cycle(x, m, L); assert ok
        per = next(p for p in range(1, L + 1) if L % p == 0 and seq == seq[p:] + seq[:p])
        orb = [x]; y = x
        for _ in range(per - 1):
            y = (m * y + 1) // 2 if y % 2 else y // 2; orb.append(y)
        cyc[min(orb, key=abs)] = per
    prim = {k: v for k, v in cyc.items() if v == L}
    side = 'P (x > 0)' if D > 0 else 'N (x < 0)'
    print(f'm={m} L={L} U={U} D={D:+d} side {side}: words with D | N: {len(hits)}; cycles {sorted(cyc.items())}; '
          f'primitive (period L): {len(prim)}; ' + (f'searched mod |D|/{md[0].split()[1]}, filter hits dropped {fh}; ' if md else '') + f'passes {done[2]}; engine peak RSS {rss:.0f} MB  ({time.time() - t0:.1f} s)', flush=True)
if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
