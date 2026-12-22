#!/bin/bash
# Build 547 E2: 8-unit refutations (and 9-unit witnesses) at n = 65..68, 70, 72; a 10-unit witness at n = 69; then 9 units at n = 71 (task log).
R=$(cd "$(dirname "$0")/../raw" && pwd); E=/tmp/wmin547
for n in 65 66 67 68 70 72; do $E $n 8 9 16 8 1 1200 | grep -vE "^M2 " >> $R/E2_k8_refutations.txt; done
$E 69 10 10 16 8 1 600 | grep -vE "^M2 " >> $R/E1_n69_k10_witness.txt
WMIN_TASKLOG=$R/E2_n71_k9_tasks.txt $E 71 9 10 16 8 1 2400 | grep -vE "^M2 " >> $R/E2_n71_k9.txt
echo DONE547B >> $R/E2_n71_k9.txt
