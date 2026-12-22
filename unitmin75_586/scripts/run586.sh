#!/bin/bash
# Build 586: eight units refuted / nine-unit witness at n = 73..76 (table 2^16 3^8, M2 off), each k capped at 900 s, task ledgers per n.
R=$(cd "$(dirname "$0")/../raw" && pwd); E=/tmp/b586_w/wmin586
for n in 73 74 75 76; do WMIN_TASKLOG=$R/E1_n${n}_tasks.txt $E $n 8 10 16 8 1 900 | grep -vE "^M2 " >> $R/E1_n73_76.txt; done
echo DONE586A >> $R/E1_n73_76.txt
WMIN_TASKLOG=$R/E1_n73_tasks.txt $E 73 9 9 16 8 1 1500 | grep -vE "^M2 " >> $R/E2_n73_k9_resume.txt   # 586 E2: resume of n = 73, nine units
