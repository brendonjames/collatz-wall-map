"""Build 460: reports from raw/E1_cf26000.json.  P0 (convergent theorem checks + parity), E1 (records, C_0 floor), E2 (metric law).
usage: report460.py"""
import sys, json, math
sys.dont_write_bytecode = True
R = '/mnt/project-files/logoracle460/raw/'
d = json.load(open(R + 'E1_cf26000.json')); A = d['A']; recs = d['recs']
K = 1 / (6 * math.log(2) * math.log(3))
o = open(R + 'P0.txt', 'w')
def w(x=''): o.write(x + '\n'); print(x)
w('== P0 the by-hand convergent theorem, checked on every certified convergent')
w(f'   constant 1/(6 ln2 ln3) = {K:.7f}')
w('   identity |p_k - q_k theta| = 1/(q_k (alpha_(k+1) + q_(k-1)/q_k)) is used to get alpha from the measured gap; Q_free vs (alpha + q_(k-1)/q_k)/(6 ln2 ln3):')
mx = max(abs(r['Qfree'] / r['pred'] - 1) for r in recs if r['logq10'] > 3)
w(f'   max |Q_free/prediction - 1| over {sum(1 for r in recs if r["logq10"] > 3)} convergents with q > 1000: {mx:.2e}')
lowfail = [r['k'] for r in recs if r['logq10'] > 1 and r['Qfree'] < K * r['a_next'] * (1 - 2.9 * 10 ** (-min(r['logq10'], 300)))]
w(f'   rigorous floor Q_free >= a_(k+1) (1 - 2.9/q_k)/(6 ln2 ln3): violations among q_k > 10: {len(lowfail)}')
w(f'   parity: side of convergent k is 2^p > 3^q exactly when k is odd: {all((r["side"] == "2L>3U") == (r["k"] % 2 == 1) for r in recs)} (sign of p - q theta at full precision; exact 2^p vs 3^q for q <= 20000: {d["exact_checked"]} convergents, {d["exact_bad"]} off)')
ib = d['inter_best']
w(f'   intermediate fractions (all r, every k): max Q_free on 2^L>3^U = {ib["2L>3U"][0]:.4f} {ib["2L>3U"][1]}, on 3^U>2^L = {ib["3U>2L"][0]:.4f} {ib["3U>2L"][1]}')
o.close()
o = open(R + 'E1.txt', 'w')
w(f'== E1 certified partial quotients of log_2 3: {len(A)} (from 26,000 digits, two precision runs agree, interval-end CFs agree)')
w('   first 30: ' + str(A[:30]))
top = sorted(range(1, len(A)), key=lambda i: -A[i])[:15]
w('   largest partial quotients (index: value, side of the spike = side of convergent index-1):')
for i in top:
    r = recs[i - 1]
    w(f'     a_{i:<6d} = {A[i]:6d}   q_(i-1) ~ 10^{r["logq10"]:.1f}   side {r["side"]}   Q_free = {r["Qfree"]:.3f}')
for side in ('2L>3U', '3U>2L'):
    rb = max((r for r in recs if r['side'] == side), key=lambda r: r['Qfree'])
    w(f'   record on {side}: Q_free = {rb["Qfree"]:.4f} at convergent k = {rb["k"]} (a_(k+1) = {rb["a_next"]}, q ~ 10^{rb["logq10"]:.1f})')
r8 = [r for r in recs if r['a_next'] == 8228][0]
w(f'   check of the 8,228 quotient (a_{r8["k"] + 1}): Q_free = {r8["Qfree"]:.4f} on {r8["side"]} (alpha = {r8["alpha_next"]:.4f})')
w('   records of Q_free on 2^L>3^U in order of k:')
best = 0
for r in recs:
    if r['side'] == '2L>3U' and r['Qfree'] > best:
        best = r['Qfree']; w(f'     k = {r["k"]:6d}  a_(k+1) = {r["a_next"]:6d}  Q_free = {best:.3f}')
o.close()
o = open(R + 'E2.txt', 'w')
w('== E2 the partial quotients of log_2 3 against the metric law P(a >= x) = log2(1 + 1/x)')
N = len(A) - 1; xs = A[1:]
w(f'   N = {N} quotients a_1..a_{N}')
for x in (1, 2, 3, 4, 5, 10, 20, 50, 100, 1000, 10000):
    emp = sum(1 for a in xs if a >= x) / N; th = math.log2(1 + 1 / x)
    w(f'   P(a >= {x:5d}): empirical {emp:.5f}   law {th:.5f}   ratio {emp / th:.3f}   (expected count {N * th:9.1f}, seen {sum(1 for a in xs if a >= x)})')
p = 1 - math.exp(-N * math.log2(1 + 1 / max(xs)))
w(f'   the max {max(xs)}: P(max of {N} law-distributed quotients >= it) = {p:.3f}  -> a perfectly typical record')
w(f'   law median of the max over N: about N/(ln2)^2 = {N / math.log(2) ** 2:.0f}')
# running max vs N/ln2 scale
w('   running records a_n (n: value, value*ln2/n):')
m = 0
for n, a in enumerate(xs, 1):
    if a > m: m = a; w(f'     n = {n:6d}: {a:6d}  ({a * math.log(2) / n:.3f})') if n > 100 else None
w('   kappa = 1: Q_free ~ 0.2189 a_(k+1) inherits the records -> unbounded if the law holds (HEURISTIC), C_0 >= every record (PROVED per record).')
w('   kappa = 1 + eps: Q_free (6B)^-eps <= Q_free 2^(-eps p): at the 59,599 record p ~ 10^10854.1, so the factor is 2^(-eps 10^10854): gone.')
w('   It survives only if a_(k+1) >~ 2^(eps q_k), probability ~ sum_k 2^(-eps q_k) / ln 2 < infinity under the law: finitely many, HEURISTIC.')
o.close()
