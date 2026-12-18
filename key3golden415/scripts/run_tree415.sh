#!/bin/sh
# Build 415: compile and run tree415.c on the three machines. Counts (about 40 MB each) go to /tmp/k415.
set -e
S=/mnt/project-files/key3golden415/scripts; R=/mnt/project-files/key3golden415/raw; T=/tmp/k415
mkdir -p $T; gcc -O3 -march=native -fopenmp -o $T/tree415 $S/tree415.c
for MC in B32 B52 B32P; do $T/tree415 $MC $T/cnt_$MC.bin $R/alpha_$MC.txt; done
