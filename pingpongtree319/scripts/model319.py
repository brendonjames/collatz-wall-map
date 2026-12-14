# Coin model (HEURISTIC): at each node the two children cost j and j+1 bits (j ~ Binomial(lb-1, 1/2)), and which letter
# gets the cheap child is a fair coin independent of the parent letter. Per child: g(x) = E[x^cost] = (1+x)^lb / 2^lb.
# Step price  c_step: smallest c with  min_{0<x<1} [ log(2 g(x)) - c log x ] = 0   (expected count of depth-m nodes of weight <= c m).
# Handoff price c_hand: summing over all depths, nodes with exactly h handoffs weigh  (g/(1-g))^h / (1-g),
#   so c_hand = smallest c with  min_{0<x<1} [ log(g/(1-g)) - c log x ] = 0.
# Also the handoff density along a cheapest path: rho = handoffs per step at the step-price saddle.
from mpmath import mp, mpf, log, findroot, diff
mp.dps = 30
def price(F):
    # smallest c with min_x [F(x) - c log x] = 0  <=>  c = max_x F(x)/log(x)  over 0<x<1 (log x < 0, F(x) > 0 near 0? use sup)
    best = None
    xs = [mpf(i) / 4000 for i in range(1, 4000)]
    vals = [(F(x) / log(x), x) for x in xs if F(x) < 0]
    c, x0 = max(vals)
    # refine: d/dx [F/log x] = 0
    xr = findroot(lambda x: diff(F, x) * log(x) - F(x) / x, x0)
    return F(xr) / log(xr), xr
for name, lb in (('B_{3,2}', 3), ('B5', 2)):
    g = lambda x, lb=lb: (1 + x) ** lb / 2 ** lb
    cs, xs = price(lambda x: log(2 * g(x)))
    ch, xh = price(lambda x: log(g(x) / (1 - g(x))))
    print(f'{name}: step price {float(cs):.6f} bits/step at x = {float(xs):.6f};  handoff price {float(ch):.6f} bits/handoff at x = {float(xh):.6f}')
    # at the handoff-price saddle, steps per handoff = 1/(1-g(x))  (mean geometric run length of the y-marked sum)
    print(f'    steps per handoff along the cheapest-handoff family ~ {float(1/(1-g(xh))):.4f};  along the step-price family handoffs/step = 1/2')
