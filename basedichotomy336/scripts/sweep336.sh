S=/mnt/project-files/basedichotomy336/scripts/rank336.py; R=/mnt/project-files/basedichotomy336/raw
{
for B in 3 5 7 9 12 15; do for r in 1 2; do python3 -I $S $B $r 20 200000; done; done
for B in 3 5 7 9; do python3 -I $S $B 3 20 400000; done
for B in 12 15; do python3 -I $S $B 3 4 400000; done
} > $R/P0_ranks.txt 2>&1
{
for B in 2 4 8 16; do for r in 1 2; do python3 -I $S $B $r 8 4000; done; done
for B in 2 4 8; do python3 -I $S $B 3 6 4000; done
for B in 6 10 14 18; do for r in 1 2; do python3 -I $S $B $r 8 200000; done; done
} > $R/P0_ranks_controls.txt 2>&1
