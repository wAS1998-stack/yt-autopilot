# resume.sh film : goes on drawing where it stopped (finished pieces are kept, the frozen code is used)
F=$1; rm -f /tmp/bf/k/ch/$F/*.tmp.mp4; cd /tmp/bf/k
python3 render.py $F 0 2 >> /tmp/bf/k/ch/$F.0.log 2>&1 &
python3 render.py $F 1 2 >> /tmp/bf/k/ch/$F.1.log 2>&1 &
wait; echo "$F drawn $(date +%H:%M:%S)"
