# Build 405 E1 cold pipeline: lift the 830 weight-46 cells of 371 through a sequence of moduli, keeping joint bound < 48.
# usage: bash pipe405.sh "60 45 40 90 44 49 42 38 32 28"
set -e
cd /mnt/project-files/raykiller405
F=raw/P0_fact.json; IN=${IN0:-raw/IN_830.txt}; MOD=${MOD0:-39790525525565592960}; LOG=raw/E1_cold_pipe.txt; [ -z "$IN0" ] && : > $LOG
for L in $1; do
  O=$(python3 -I -B -c "import json;print([r[1] for r in json.load(open('raw/P0_cheapL.json')) if r[0]==$L][0])")
  echo "== stage L = $L (o_L = $O), input $(wc -l < $IN) cells, Mod = $MOD" >> $LOG
  OUT=/tmp/x/pipe_L$L.txt
  OMP_NUM_THREADS=${THR:-1} /tmp/x/coldlift405 $L $O $MOD 48 $IN $OUT >> $LOG
  MOD=$(tail -1 $LOG | awk '{print $NF}'); IN=$OUT
  n=$(wc -l < $IN); echo "   survivors: $n" >> $LOG
  [ "$n" -eq 0 ] && { echo "FLOOR 48 REACHED after L = $L" >> $LOG; break; }
done
echo DONE >> $LOG
