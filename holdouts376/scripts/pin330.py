#!/usr/bin/env python3
"""Hull of the survivors of a 330 checkpoint, mapped back to xi exactly.
Checkpoint 'W t n peak BLK 0' holds x after t applications of the map (steps 0..t-1 done) as x = q^BLK H + M / 2^(s age); xi = q * x_0 and
x = (p/q)^t x_0, so xi = q * x * q^t / p^t.  Prints floor(xi * 10^D) for the hull ends and the
number of agreeing digits, plus comparison against a reference decimal string."""
import sys
sys.set_int_max_str_digits(0)
def main(fn, p, s, D, ref):
    q = 1 << s; f = open(fn); hd = f.readline().split(); t, n, BLK = int(hd[1]), int(hd[2]), int(hd[4])
    best_lo = None; best_hi = None
    for line in f:
        H, aL, ML, aR, MR = line.split(); H = int(H, 16)
        for (age, M, which) in ((int(aL), ML, 0), (int(aR), MR, 1)):
            num = (H << (s * BLK + s * age)) + int(M, 16); e = s * age      # x = num / 2^e
            if which == 0:
                if best_lo is None or num << max(0, best_lo[1] - e) < best_lo[0] << max(0, e - best_lo[1]): best_lo = (num, e)
            else:
                if best_hi is None or num << max(0, best_hi[1] - e) > best_hi[0] << max(0, e - best_hi[1]): best_hi = (num, e)
    k = t; Pk = p ** k
    def xi_scaled(u):  # floor(xi * 10^D)
        num, e = u; return (num * q * (q ** k) * 10 ** D) // (Pk << e)
    lo, hi = xi_scaled(best_lo), xi_scaled(best_hi)
    sl, sh = str(lo), str(hi)
    agree = 0
    while agree < len(sl) and sl[agree] == sh[agree]: agree += 1
    print("checkpoint t=%d n=%d" % (t, n))
    print("xi_lo = %s.%s" % (sl[:-D], sl[-D:]))
    print("xi_hi = %s.%s" % (sh[:-D], sh[-D:]))
    print("hull width ~ 10^-%d ; leading digits common to both ends: %d" % (D - len(str(hi - lo)), agree))
    if ref:
        r = ref.replace('.', ''); m = 0
        while m < min(len(r), len(sl)) and r[m] == sl[m]: m += 1
        print("agreement of xi_lo with reference string: %d digits" % m)
if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5] if len(sys.argv) > 5 else "")
