#!/bin/bash
# Build 589 runs (binaries in /tmp/b589_w).  S1: cycle slices L = 61..63 (3x+1, 5x+1, floor/ceil U), four at a time, 3000 MB cap each.
# S2: ladder walk of 3^b for b in (80000, B1].  S3: B32 cone at B = 68 (head capped, then tail from the first skipped task).
R=$(cd "$(dirname "$0")/../raw" && pwd); S=$(cd "$(dirname "$0")" && pwd); W=/tmp/b589_w
cat $W/slices.txt | xargs -P 4 -L 1 sh -c 'PYTHONDONTWRITEBYTECODE=1 python3 -I -B '"$S"'/cycles589.py '"$W"'/mitm $0 $1 $2 3000 >> '"$R"'/E2_cycles_L61_63.txt'
# S1 note: slice (5, 63, 28) has |D| = 5^28 - 2^63 > 2^63, outside the engine's 64-bit residue range: the engine refuses it ("|D| too big"); left OPEN.
OMP_NUM_THREADS=4 $W/ladder 80001 130000 > $R/E3_walk_b80001_130000.txt
$W/tree 68 4 14 1500 > $R/E4_tree68_head.txt          # head, capped at 1500 s
$W/tree 68 4 14 0 604812 > $R/E4_tree68_tail.txt     # tail from the first skipped task (1128448 - 523636 = 604812)
