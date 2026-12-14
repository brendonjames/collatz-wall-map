# P0.1 Lazy q^B windowing invariance (PROVED)

Setting: map x -> (p/q)x with q = 2^s, gap G = (a/p, (a+1)/p) mod 1. A tube piece is a closed interval [x_L, x_R]
whose endpoints move under the map; at each step the piece is intersected with the complement of G + Z, and
pieces that cross a gap are cut at the gap edges k + a/p and k + (a+1)/p (k = floor of the endpoint's value).
317 stores an endpoint as (X0, tb) with x_t = p^(J-1) X0 / q^J, J = t - tb + 1 (born at step tb with value X0/q).

Claim. Fix a block start t0 and an integer B >= 1. Write every endpoint of a family as x_{t0} = q^B H + lambda with
H a nonnegative integer shared by the family and lambda >= 0 an exact dyadic rational. Then for 0 <= u <= B:

  (i)   x_{t0+u} = p^u q^(B-u) H + lambda_u, with lambda_u = (p/q)^u lambda, and p^u q^(B-u) H is an integer;
  (ii)  frac(x_{t0+u}) = frac(lambda_u) and floor(x_{t0+u}) = p^u q^(B-u) H + floor(lambda_u);
  (iii) a cut made at step t0+u at gap edge k + c/p (c in {a, a+1}, k = floor(x)) produces, one step later,
        the value (p k + c)/q = p^(u+1) q^(B-u-1) H + (p floor(lambda_u) + c)/q, so the new edge keeps H and has
        lambda = (p floor(lambda_u) + c)/q;
  (iv)  the order of two endpoints of the same family equals the order of their lambdas.

Proof. (i) Multiply by (p/q)^u: (p/q)^u q^B H = p^u q^(B-u) H, an integer because u <= B. (ii) follows from
(i) since adding an integer does not change the fractional part. (iii) substitute (ii) into (p/q)(k + c/p) = (pk + c)/q,
then split pk = p^(u+1) q^(B-u) H + p floor(lambda_u) and divide by q, using u + 1 <= B
(for u = B the cut happens after the rebase, see below). (iv) both endpoints share the same integer term. QED.

Every decision the 317 step makes (gap class of frac, floor comparisons when a piece spans units, cut positions,
the drop/keep rule) is a function of these quantities alone, so for u < B the step acting on the lambdas is
the 317 step acting on the x's, operation by operation: the same operations on the same values, with no
approximation. H is read once per block.

Rebase at u = B: x = p^B H + lambda_B. Put T = p^B H + floor(lambda_L), H' = floor(T / q^B), R = T mod q^B,
lambda'_L = R + frac(lambda_L), lambda'_R = lambda_R - floor(lambda_L) + R. Then
q^B H' + lambda'_L = T - R + R + frac(lambda_L) = p^B H + lambda_L = x_L, and the same identity holds for x_R.
So the rebase is an exact re-encoding, and the new lambdas stay below q^B + (piece width).

Storage. lambda = M / 2^(s*age) with M an integer; one step is M <- p*M, age <- age + 1, because
(p/q) * M/2^(s age) = pM / 2^(s(age+1)). A cut edge is born with M = p*floor(lambda) + c and age 1,
which is (iii). An edge's age equals 317's J, so 317's (X0, tb) and the window's (H, M, age) name the same
rational: p^(J-1) X0 / q^J = q^B H + M / 2^(s J) (relative to the block start).

General (p, q, a). Nothing above uses p = 9 or a = 4; it needs q^B H to stay integral for u <= B, which holds
for any integer q >= 2 (q = 2^s makes M a dyadic numerator). B32 = (9, 8, 4) and B5 = (5, 4, 2) are instances.

Consequence for the engine. The results are independent of B. This is checked: B = 7, 37, 128, 150, 223
give identical extinction times, and the B = 128 and B = 150 runs of [122224, 122225] agree step for step and with 317.
