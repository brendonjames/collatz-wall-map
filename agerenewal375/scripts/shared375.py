"""shared375.py: does one shared digit per family lower the step variance?
For a real snapshot of post-cut pieces x_{t+1} (windowtube375 DUMPT output, window form x = p^e1 q^e2 H + M/2^(s age)),
shifting the whole family by an integer j at time t+1 moves every next-step phase by the SAME j/q (lambda j = j + j/q).
  S_i(j) = surviving width of piece i at the next cut under shift j (exact phase arithmetic, then double)
  shared : Var_j( Sum_i S_i(j) )  -- one digit for the whole family, what the real tube has
  indep  : Sum_i Var_j( S_i(j) )  -- an independent digit per piece, what the renewal model assumes
Both divided by the total width Sum_i l_i give sigma^2 per unit width.  usage: shared375.py dump|- p s   (- reads the dump from stdin)"""
import sys
from collections import defaultdict
fn, p, s = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); q = 1 << s; a = q // 2
gl, gr = a / p, (a + 1) / p; lam = p / q
def surv(u, L):   # surviving length of [u, u+L], u in [0,1), allowed stretches [k + b/p, k + 1 + a/p]
    e = u + L; tot = 0.0
    for k in (-1, 0, 1):
        lo = max(u, k + gr); hi = min(e, k + 1 + gl)
        if hi > lo: tot += hi - lo
    return tot
agg = {}   # t -> [tot_j (q sums), indep variance, width]; additive over pieces, so the dump can be streamed
src = sys.stdin if fn == '-' else open(fn)
for ln in src:
    f = ln.split(); t = int(f[1]); e1 = int(f[2]); e2 = int(f[3])
    # The dumped pieces are the daughters of step t already advanced to x_{t+1} = p^e1 q^e2 H + M/2^(s age): stretched,
    # not yet cut.  p^e1 q^e2 H is an integer, so frac(x_L) = frac(M_L / 2^(s aL)) exactly.  Shifting x_t by an integer j moves
    # x_{t+1} by lambda j = j + j/q, i.e. every phase by the same j/q.
    ML, aL, MR, aR = int(f[5], 16), int(f[6]), int(f[7], 16), int(f[8])
    den = 1 << (s * aL); u0 = (ML % den) / den
    e = max(aL, aR); lnum = (MR << (s * (e - aR))) - (ML << (s * (e - aL))); Lst = lnum / float(1 << (s * e)) if s * e < 1000 else float((lnum >> (s * e - 200))) / 2.0**200
    l = Lst / lam                                  # post-cut width one step earlier (the martingale's unit)
    A = agg.get(t)
    if A is None: A = agg[t] = [[0.0] * q, 0.0, 0.0, 0]
    Sj = [surv((u0 + j / q) % 1.0, Lst) for j in range(q)]
    m = sum(Sj) / q; A[1] += sum((x - m)**2 for x in Sj) / q; A[2] += l; A[3] += 1
    for j in range(q): A[0][j] += Sj[j]
VS = VI = W = RE = MD = 0.0; rows = []
for t in sorted(agg):
    tot, vi, w, n = agg[t]
    m = sum(tot) / q; vs = sum((x - m)**2 for x in tot) / q
    re_ = (tot[0] - w)**2; md = (m - w)**2   # realized step (j = 0 is the actual digit) and the family's mean drift
    VS += vs; VI += vi; W += w; RE += re_; MD += md; rows.append((t, n, w, vs / w, vi / w, re_ / w))
for r in rows[:5] + rows[-5:]: print('t %6d  pieces %6d  width %8.2f  shared sigma^2 %.5f  independent sigma^2 %.5f  realized (dH)^2/H %.5f' % r)
print('POOLED over %d snapshots: shared sigma^2 = %.6f  independent sigma^2 = %.6f  realized (dH)^2 per unit H = %.6f  family drift^2 per unit H = %.6f' % (len(rows), VS / W, VI / W, RE / W, MD / W))
print('  C = 2(1/p)/sigma^2:  shared %.2f   independent %.2f   realized %.2f' % (2 / p / (VS / W), 2 / p / (VI / W), 2 / p / (RE / W)))
