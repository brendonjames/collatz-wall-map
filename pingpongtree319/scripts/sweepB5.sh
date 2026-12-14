#!/bin/bash
cd /tmp/b319
for K in $(seq 2 26); do ./macrotreeB5 $K 12 > B5_K$K.txt; cp B5_K$K.txt /mnt/project-files/pingpongtree319/raw/; done
