# job.sh <cell> <threads> <cap> <ckevery> <log-every> : run or resume one cell; writes DONE_<cell> when finished
cd /tmp/w376
c=$1; th=$2; cap=$3; cke=$4; le=$5
[ -f DONE_$c ] && exit 0
ck=/tmp/w376/ck${c}_run.txt
[ "$c" = 454000 ] && [ ! -f $ck ] && cp ck454b.txt $ck
[ "$c" = 916681 ] && [ ! -f $ck ] && cp ck916681.txt $ck
seg=$(date +%H%M%S)
if [ -f $ck ]; then R="RESUME=$ck"; else R=""; fi
s=$(date +%s)
env OMP_NUM_THREADS=$th $R CKPT=$ck CKEVERY=$cke STEPS=/tmp/w376/steps${c}_$seg.txt ./wt 9 3 4 $c $((c+1)) $cap 128 $le > run${c}_$seg.log 2> run${c}_$seg.err
if grep -qE '^(EXTINCT|ALIVE)' run${c}_$seg.log; then
  echo "$c $(grep -E '^(EXTINCT|ALIVE)' run${c}_$seg.log) seg $seg seg_wall $(( $(date +%s)-s ))s" >> lane_done.txt
  touch DONE_$c
fi
