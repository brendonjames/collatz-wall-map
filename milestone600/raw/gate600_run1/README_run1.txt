Run 1 of the clean gate (22:09-22:56 UTC) was stopped by hand inside the extended tier.
Cause: the container had been restarted mid-strike and had lost the pip packages sympy, mpmath, gmpy2 and scipy;
7 suites failed in the pool for that reason (422, 453, 462, 532, 549, 579, 589: missing-module errors, or files their missing-module step should have made). The per-suite logs lived in the scratch area and went with it; console_run1.txt is the outer log.
The era stage and every other suite up to that point passed. The packages were reinstalled and the gate was re-run from scratch as run 2 (raw/gate600/).
The /tmp entries made by the stopped run were removed by hand.
Run 1 was also started with the expected Key 7.3 --full count set to 320; build600.md was written while it ran, and if it reached the scratch copy it adds one name-scan check (321), which the core tier would have flagged as a count mismatch. Run 2 was started with 321.
