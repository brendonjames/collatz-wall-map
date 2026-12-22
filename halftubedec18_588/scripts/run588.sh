#!/bin/bash
# Build 588 runs (engine compiled to /tmp/b588_w/sz).  Negative decades 1..16 in one file, then the positive decade-19 slice, then negative decade 17.
R=$(cd "$(dirname "$0")/../raw" && pwd); E=/tmp/b588_w/sz; export OMP_NUM_THREADS=4
lo=1; for d in $(seq 1 16); do hi=$(python3 -I -B -c "print(10**$d - 1)"); TUBE_NEG=1 $E $lo $hi 0 >> $R/E1_neg_d1_16.txt; lo=$((hi + 1)); done
echo DONE >> $R/E1_neg_d1_16.txt
# (as run: the 2400 s wrapper was removed at about 26 min so the slice could finish; it finished well past the 40 min wall, at 168,470,999,983 nodes)
timeout 2400 $E 1000000000000000000 1099999999999999999 0 > $R/E2_pos_d19_slice1.txt 2> $R/E2_pos_d19_slice1.err
# NOT RUN in 588 (time budget): negative decade 17, priced at about 4.5e10 nodes, ~20 min on 4 threads
# TUBE_NEG=1 timeout 2400 $E 10000000000000000 99999999999999999 0 > $R/E3_neg_d17.txt 2> $R/E3_neg_d17.err
