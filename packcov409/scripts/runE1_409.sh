#!/bin/sh
# E1 (Build 409): shared-digit family model sweeps.  sigma^2(K) runs: 20,000 families to TMAX 5,000 (genealogy every 50 steps);
# tail runs: 100,000 families to TMAX 30,000 for K = 0 (independent digits) and K = max (exact offsets for 40 / 60 steps).
B=/tmp/w409/fmc; R=/mnt/project-files/packcov409/raw
cd /tmp/w409
for K in 0 1 2 3 4 8 16 40; do echo "$B 9 3 4 $K 20000 5000 $((100+K)) 50 > $R/E1_sig_B32_K$K.txt 2>/dev/null"; done > jobs_sig.txt
for K in 0 1 2 3 4 8 16 60; do echo "$B 5 2 2 $K 20000 5000 $((200+K)) 50 > $R/E1_sig_B5_K$K.txt 2>/dev/null"; done >> jobs_sig.txt
for K in 0 4 60; do echo "$B 3 1 1 $K 2000 5000 $((300+K)) 50 > $R/E1_sig_C2_K$K.txt 2>/dev/null"; done >> jobs_sig.txt
xargs -P 4 -I{} sh -c "{}" < jobs_sig.txt
echo "$B 9 3 4 0 100000 30000 11 0 > $R/E1_tail_B32_K0.txt 2>/dev/null" > jobs_tail.txt
echo "$B 9 3 4 40 100000 30000 12 0 > $R/E1_tail_B32_K40.txt 2>/dev/null" >> jobs_tail.txt
echo "$B 5 2 2 0 100000 30000 13 0 > $R/E1_tail_B5_K0.txt 2>/dev/null" >> jobs_tail.txt
echo "$B 5 2 2 60 100000 30000 14 0 > $R/E1_tail_B5_K60.txt 2>/dev/null" >> jobs_tail.txt
xargs -P 4 -I{} sh -c "{}" < jobs_tail.txt
echo E1DONE > /tmp/w409/e1done.txt
