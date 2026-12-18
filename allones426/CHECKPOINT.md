# Build 426 checkpoint (paused before any runs; queue now sequential)

Nothing computed or written yet besides this note. harness294 selftest PASSED at start.

Notes for the restart (all unverified, nothing run yet):
- For beta = -1/2, the depth of base a is the length of the opening run of 1-trits of a, so every exact-depth group is explicit.
- One-trit defect: for mu = 2 + u*3^d, F_{d+1}(theta; mu) = a(theta) F_d(theta/3; 2) + b(theta) F_d((theta-2)/3 - u*3^(d-1); 2),
  with a = |2cos(pi theta/3)| and b = |2cos(pi(theta-2)/3)|. The defect is a shift by one third of the period on one branch.
  The shifted function equals the ridge operator applied d-1 times to the seed F_1(x - u). The flat 0.8675 ratio should
  then be a limit overlap constant of that operator.
- Faster rigorous cell engine: U_k[i] = amax*U_{k-1}[i] + bmax*U_{k-1}[i - 2*3^(n-k)*N], with L = 3^n*N cells at every level.
  Cost is O(n*3^n*N), not O(2^n*3^n*N), and it gives the same bound as tsup403. Regression target: n=8, N=256, mu=2 -> 11940.9354718952.
- Plan for E2: use a longer rigorous ridge fiber (n = 14..16) on the deep tail to lower the global 0.897791. Expected gain is modest (about 0.896).
- mpmath is not installed in the container. It is needed for interval checks.
