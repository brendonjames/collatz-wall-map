#!/bin/bash
# E1 order: UNSAT only at the first m of each tau-block, SAT only at the last m (monotonicity: surviving m' >= m steps implies surviving m).
cd "$(dirname "$0")/.."
OMP_NUM_THREADS=4 /tmp/fc478 cert 0 1260 79 49 UNSAT 81 50 SAT 82 50 UNSAT 82 51 SAT 83 51 UNSAT 85 52 SAT 86 52 UNSAT 86 53 SAT 88 53 SAT
