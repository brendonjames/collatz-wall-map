#!/bin/sh
# node-for-node regression of walk128_374 against Build 345's archived runs (which equal Build 329's), K = 1..KTOP
BIN=$1; KTOP=$2; OUT=$3; R=$(ls -d /mnt/project-files/*jump345)/raw   # Build 345's folder
: > $OUT
for K in $(seq 1 $KTOP); do
  if [ $K -eq 11 ]; then REF=$R/E0_K11_final_engine.txt; else REF=$R/E0_K${K}_jump.txt; fi
  OMP_NUM_THREADS=3 $BIN $K 8000 48 > /tmp/w374/r_$K.txt 2>/dev/null
  grep -E '^(W|M|deepest)' /tmp/w374/r_$K.txt > /tmp/w374/a.txt; grep -E '^(W|M|deepest)' $REF > /tmp/w374/b.txt
  D=$(diff /tmp/w374/a.txt /tmp/w374/b.txt | grep -c '^[<>]')
  echo "K=$K lines $(wc -l < /tmp/w374/a.txt) differing $D | $(grep -E '^walk128' /tmp/w374/r_$K.txt) | $(grep -oE 'wall [0-9.]+ s  rate [0-9.]+ M nodes/s' /tmp/w374/r_$K.txt)" >> $OUT
done
