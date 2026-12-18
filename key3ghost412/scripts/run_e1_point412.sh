#!/bin/sh
out=/mnt/project-files/key3ghost412/raw/E1_point_raw.txt; : > $out
for m in B32 B32P B52; do
 for k in 1 2 3 4 5 6 7; do for d in 0 5 13 20 28; do ./point $m $k $d >> $out; done; done
 ./point $m 8 0 >> $out
done
echo DONE >> $out
