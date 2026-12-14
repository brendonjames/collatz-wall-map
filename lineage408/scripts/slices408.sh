#!/bin/sh
# K = 11: all 64 root slices (single thread each), K = 12: slices 1, 17, 33, 49 -- node totals per slice for the K = 13 scaling estimate
B=/tmp/w408/walk128_408; O=/mnt/project-files/lineage408/raw/E2_slices.txt
: > $O
for c in $(seq 0 63); do echo "K 11 chunk $c $(env CHAIN=2 CHUNKS=64 CHUNK=$c OMP_NUM_THREADS=1 $B 11 8000 48 2>/dev/null | awk '/^W 11 /{print "total", $4} /^cone/{for(i=1;i<=NF;i++) if($i=="wall") print "wall", $(i+1)}' | tr '\n' ' ')" >> $O; done
for c in 1 17 33 49; do echo "K 12 chunk $c $(env CHAIN=2 CHUNKS=64 CHUNK=$c OMP_NUM_THREADS=1 $B 12 8000 48 2>/dev/null | awk '/^W 12 /{print "total", $4} /^cone/{for(i=1;i<=NF;i++) if($i=="wall") print "wall", $(i+1)}' | tr '\n' ' ')" >> $O; done
