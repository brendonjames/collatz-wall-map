"""Build 495 P0/E1: the swap-distance-2 obstruction on every floor/ceil slice up to L = LMAX.
466 (PROVED): a d = 2 collision on slice (L, U), D = 2^L - m^U, forces |D| | 3 or |D| | m^a + s 2^b, s = +-1,
1 <= a <= U - 1, 1 <= b <= L - 2.
Size lemma (PROVED here): 0 < |m^a + s 2^b| <= m^(U-1) + 2^(L-2), so if |D| > m^(U-1) + 2^(L-2) (and |D| > 3) no candidate exists.
Strip check (exact): for the remaining slices, residues m^a mod |D| and +-2^b mod |D| are hashed: O(U + L) per slice.
usage: python3 -I -B d2scan495.py m LMAX OUT"""
import sys, math, time
def main(m, LMAX, out):
    t0 = time.time(); lg = math.log2(m)
    size_killed = 0; strip = 0; strip_clean = 0; hits = []; per = []
    for L in range(9, LMAX + 1):
        for U in sorted({math.floor(L / lg), math.ceil(L / lg)}):
            if U < 2: continue
            D = abs((1 << L) - m ** U)
            if D <= 3: hits.append((L, U, 'D<=3')); continue
            if D > m ** (U - 1) + (1 << (L - 2)):
                size_killed += 1; per.append((L, U, 'size')); continue
            strip += 1
            twos = {}; x = 2 % D
            for b in range(1, L - 1):
                twos.setdefault(x, b); twos.setdefault((-x) % D, -b); x = (2 * x) % D
            y = m % D; bad = None
            for a in range(1, U):
                if y in twos: bad = (a, twos[y]); break
                y = (y * m) % D
            if bad: hits.append((L, U, bad))
            else: strip_clean += 1
            per.append((L, U, 'strip-clean' if not bad else f'HIT {bad}'))
    tot = size_killed + strip + sum(1 for h in hits if h[2] == 'D<=3')
    L_ = [f'm = {m}: floor/ceil slices with 9 <= L <= {LMAX}: {tot}  ({time.time() - t0:.1f} s)',
          f'  killed by the size lemma alone: {size_killed} ({size_killed / tot:.3f})',
          f'  in the close strip |D| <= m^(U-1) + 2^(L-2): {strip}; exact residue check clean: {strip_clean}',
          f'  candidates (d = 2 not excluded): {hits if hits else "none"}']
    # strip slices listing (first 40) and share by L-decade
    strips = [(L, U) for L, U, s in per if s != 'size']
    L_.append('  strip slices (L, U), first 60: ' + ' '.join(f'({L},{U})' for L, U in strips[:60]))
    for lo in range(9, LMAX + 1, 100):
        hi = min(LMAX, lo + 99); n = sum(1 for L, U, s in per if lo <= L <= hi); k = sum(1 for L, U, s in per if lo <= L <= hi and s == 'size')
        L_.append(f'  L in [{lo}, {hi}]: {n} slices, size-killed share {k / n:.3f}')
    open(out, 'w').write('\n'.join(L_) + '\n'); print('\n'.join(L_[:4]))
if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
