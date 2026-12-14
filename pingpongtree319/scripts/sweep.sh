#!/bin/bash
cd /tmp/b319
for K in $(seq 2 43); do ./macrotree319 $K 14 > K$K.txt; done
for K in 45 46 47 48 49; do s=$(date +%s.%N); ./macrotree319 $K 16 > K$K.txt; e=$(date +%s.%N); echo "wall $(echo "$e - $s" | bc)" >> K$K.txt; cp K$K.txt /mnt/project-files/pingpongtree319/raw/tree_K$K.txt; done
