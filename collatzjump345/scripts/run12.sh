#!/bin/bash
# resumable K = 12 census: CHUNKS shards, each finished shard has a 'deepest' line; finished shards are skipped
NCH=${NCH:-48}; OUT=/mnt/project-files/collatzjump345/raw
for c in $(seq 0 $((NCH-1))); do
  f=$OUT/K12_chunk_$c.txt
  if [ -f $f ] && grep -q '^deepest' $f; then continue; fi
  WHT=7 DT=4000 CHUNKS=$NCH CHUNK=$c OMP_NUM_THREADS=3 /tmp/b345/cj 12 8000 48 > /tmp/b345/k12_tmp_$c.txt 2>/tmp/b345/k12_$c.err && cp /tmp/b345/k12_tmp_$c.txt $f
  echo "chunk $c done $(date +%T) $(grep -o 'wall [0-9.]* s' $f)" >> /tmp/b345/run12.log
done
echo ALLDONE >> /tmp/b345/run12.log
