#!/bin/sh
# E1 second wave (Build 408): an unmatched lineage run (W = 256 + 16 stems) and the width-only point at about the same budget (W = 512)
S=/mnt/project-files/lineage408/scripts/lineage408.py
cd /tmp/w408
while pgrep -f runE1_408.sh > /dev/null; do sleep 20; done
python3 -I -B $S 256 150 250 250 lin256s16 1 16 100 8 151.5 27 71 > /tmp/w408/log_lin256.txt 2>&1
python3 -I -B $S 512 150 250 250 rep512 0 0 100 8 151.5 27 71 > /tmp/w408/log_rep512.txt 2>&1
