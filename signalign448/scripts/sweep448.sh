#!/bin/sh
# Build 448 E1: 30-relay sign-plane sweep (tree depth 22, free ladder K <= 20, positive free-cycle ghosts y < 10^5).
B=/tmp/s448; R=/mnt/project-files/signalign448/raw
gcc -O3 -march=native -o $B /mnt/project-files/signalign448/scripts/sign448.c -lm
: > $R/E1_sweep.txt
for e3 in -19 -11 -3 5 13 21; do for e7 in -15 -7 1 9 17; do
  echo "MACH $e3 $e7" >> $R/E1_sweep.txt
  $B tree $e3 $e7 22 >> $R/E1_sweep.txt
  timeout 60 $B ladder $e3 $e7 20 >> $R/E1_sweep.txt || echo "LADDER_CAP" >> $R/E1_sweep.txt
  $B ghost $e3 $e7 100000 >> $R/E1_sweep.txt
done; done
