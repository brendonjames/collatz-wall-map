#!/bin/bash
# Build 526 regression: rerun 454's fixed-i ledgers (|Y| <= 4) on the C join and compare verdict lines with the archive.
# The sample tuple printed after "e.g. t =" may differ (a different first hit among equal slots), so it is masked.
R=/mnt/project-files/twobit10split_454/raw; O=/mnt/project-files/twobit17lift_526/raw; S=/mnt/project-files/twobit17lift_526/scripts/ss526.py
norm(){ sed -E 's/ \([0-9.]+ s\)$//; s/e\.g\. t = \([0-9, ]*\)/e.g. t = (..)/' "$1" | grep -v '^#'; }
for i in 1 2 3 4 6 7 8 9; do
  python3 -I -B $S $R/P0_fixi_$i.json 9 fixed:$i $O/REG_fix${i}_k4.txt kmax=4 threads=1 > /dev/null 2>&1
  if diff <(norm $R/E1_ssfix_${i}_k4.txt) <(norm $O/REG_fix${i}_k4.txt) > /dev/null; then echo "i=$i IDENTICAL"; else echo "i=$i DIFFERENT"; fi
done
