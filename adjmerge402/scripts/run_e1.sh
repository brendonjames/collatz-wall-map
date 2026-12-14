#!/bin/bash
# Build 402 E1 driver: exact U_p(t) (t <= 30 for p = 3, <= 26 for p >= 5; C1 p = 1; C3 3x - 1)
B=/tmp/x/affinemerge; R=/mnt/project-files/adjmerge402/raw
$B 1 28 > $R/U_p1.txt
$B 3 28 m > $R/U_p3minus.txt
$B 3 30 > $R/U_p3.txt
for p in 5 7 9 17; do $B $p 26 > $R/U_p$p.txt; done
echo done > $R/E1_done.txt
