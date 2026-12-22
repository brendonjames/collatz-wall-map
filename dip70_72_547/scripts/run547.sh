#!/bin/bash
# Build 547 run script (A = 16, B = 8: M1 = 2^16 3^8 = 429,981,696; M2 off).  Outputs to raw/.
R=$(dirname "$0")/../raw; E=/tmp/wmin547
for nk in "53 7 8" "61 8 9" "62 7 8" "63 8 9" "64 8 9"; do set -- $nk; $E $1 $2 $3 16 8 1 900 | grep -vE "^M2 " >> $R/P0_regression.txt; done
WMIN_LETHAL=1 $E 53 8 8 16 8 1 300 | grep -E "LETHAL|^n 53 k" >> $R/P0_lethal.txt
WMIN_TASKLOG=$R/E1_n69_k9_tasks.txt $E 69 9 9 16 8 1 3000 | grep -vE "^M2 " >> $R/E1_n69_k9.txt
echo DONE547A >> $R/E1_n69_k9.txt
