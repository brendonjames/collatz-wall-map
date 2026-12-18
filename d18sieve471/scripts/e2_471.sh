#!/bin/bash
# Build 471 E2: decade-18 scout, 1e15-wide slices at 7 evenly spaced starts, both tubes, THR 116, EMPTYCUT 1. 12-minute budget.
OUT=/mnt/project-files/d18sieve471/raw
START=$(date +%s)
for s in 100 225 350 475 600 725 850; do
  for mir in 0 1; do
    lo=$(python3 -I -B -c "print($s*10**15)"); hi=$(python3 -I -B -c "print(($s+1)*10**15-1)")
    if [ $(( $(date +%s) - START )) -gt 690 ]; then echo "BUDGET STOP before s=$s mir=$mir" >> $OUT/E2_log.txt; break 2; fi
    /tmp/w471/bs471 $lo $hi 116 0 0 1 $mir > $OUT/E2_s${s}_m${mir}.txt 2> $OUT/E2_s${s}_m${mir}_ovf.txt
    echo "s=$s mir=$mir done at $(( $(date +%s) - START )) s" >> $OUT/E2_log.txt
  done
done
echo ALLDONE >> $OUT/E2_log.txt
