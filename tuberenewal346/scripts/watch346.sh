#!/bin/bash
# watch346.sh CKPT p s nu.npy label OUT : every time the checkpoint's t changes, append its piece-length histogram to OUT
CK=$1; P=$2; S=$3; NU=$4; LAB=$5; OUT=$6; last=""
while true; do
  if [ -f $CK ]; then t=$(head -c 100 $CK | head -1 | cut -d' ' -f2); if [ "$t" != "$last" ]; then last=$t; python3 -I /mnt/project-files/tuberenewal346/scripts/hist346.py $CK $P $S $NU "$LAB" >> $OUT; fi; fi
  if [ -f $OUT.stop ]; then exit 0; fi
  sleep 20
done
