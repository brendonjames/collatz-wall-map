#!/bin/sh
# Build 414 E1 runner: compiles lca414.c and runs all target depths M = 1..28 on the three machines.
# Small split-age tables go to raw/lca_<MACH>.txt; the M = 28 residue dump (about 12 MB each) goes to /tmp/k414.
set -e
S=/mnt/project-files/key3lca414/scripts; R=/mnt/project-files/key3lca414/raw; T=/tmp/k414
mkdir -p $T; gcc -O3 -march=native -fopenmp -o $T/lca414 $S/lca414.c
for MC in B32 B52 B32P; do
  : > $R/lca_$MC.txt
  for M in $(seq 1 28); do
    $T/lca414 $MC $M $T/o_${MC}_$M.txt
    grep -v '^R[24] \|^CNT ' $T/o_${MC}_$M.txt >> $R/lca_$MC.txt
  done
done
