#!/bin/bash
# Build 550 a = 0 branch: the exact command sequence that produced raw/E3_a0_*.txt (run from this folder; THREADS defaults to 2).
# 1. sieve stages A..E (b >= 1 pass, odd count 0/3/6) and the exact box F; then the b = 0 pass (cell b = 0 pinned, odd count 1/4).
# 2. the deep-2 ghost killer on every state that passed 241: stages C + D together (3 and 2 free bits), then stage E (1 free bit),
#    each with genuine repeated-bit or small-exponent plants that must stay alive; the two records are merged into E3_a0_ghosts.txt.
cd "$(dirname "$0")/.."; export OMP_NUM_THREADS=${THREADS:-2}
gcc -O3 -march=native -fopenmp -o /tmp/sieve550 scripts/sieve550.c -lm
gcc -O3 -march=native -fopenmp -o /tmp/ghost550 scripts/ghost550.c -lm
python3 -I -B scripts/a0branch550.py raw ABCDEF
SIEVE_BONLY=0 python3 -I -B scripts/a0branch550.py raw ABCDE          # b = 0 pass, files *_b0.txt
P=566231040
( echo "PLANT F2_10_16 STATE e=7,14 modA=$P x=18,18,22 modX=480"; echo "PLANT F2_10_16 STATE e=14,7 modA=$P x=19,21,21 modX=480"
  echo "PLANT F2_10_16_18 STATE e=7,14 modA=$P x=18,22 modX=480"; echo "PLANT F2_10_16_18_22 STATE e=7,14 modA=$P x=18 modX=480"
  cat raw/E3_a0_states_C.txt raw/E3_a0_states_D.txt ) > raw/E3_a0_ghost_input_CD.txt
/tmp/ghost550 raw/E3_a0_ghost_input_CD.txt 377487361 754974721 155189249 230686721 > raw/E3_a0_ghosts_CD.txt
( echo "PLANT F2_10_16_18_22 STATE e=7,14 modA=$P x=18 modX=480"; echo "PLANT F2_10_16_19_21 STATE e=14,7 modA=$P x=21 modX=480"
  echo "PLANT F1_6_10_11_12 STATE e=4,12 modA=$P x=19 modX=480"; echo "PLANT F2_3_10_11_12 STATE e=3,12 modA=$P x=19 modX=480"
  cat raw/E3_a0_states_E.txt ) > raw/E3_a0_ghost_input_E.txt
/tmp/ghost550 raw/E3_a0_ghost_input_E.txt 377487361 754974721 155189249 230686721 > raw/E3_a0_ghosts_E.txt
python3 -I -B - <<'PY'
import re
cd, e = open('raw/E3_a0_ghosts_CD.txt').read(), open('raw/E3_a0_ghosts_E.txt').read()
a = [tuple(map(int, re.search(r'ghost states (\d+), alive (\d+); plants (\d+), alive (\d+)', t).groups())) for t in (cd, e)]
tot = [x + y for x, y in zip(*a)]
ok = tot[1] == 0 and tot[3] == tot[2] and 'ALL GHOSTS DEAD: True' in cd and 'ALL GHOSTS DEAD: True' in e
open('raw/E3_a0_ghosts.txt', 'w').write(
    '== Build 550 a = 0 ghost killer, merged record: stages C + D (raw/E3_a0_ghosts_CD.txt, 3 and 2 free bits) and stage E (raw/E3_a0_ghosts_E.txt, 1 free bit)\n'
    f'ghost states {tot[0]}, alive {tot[1]}; plants {tot[2]}, alive {tot[3]}  (C + D: {a[0][0]} ghosts, {a[0][2]} plants; E: {a[1][0]} ghosts, {a[1][2]} plants)\n\n'
    f'---- stages C + D\n{cd}\n---- stage E\n{e}\nALL GHOSTS DEAD: {ok}\n')
PY
