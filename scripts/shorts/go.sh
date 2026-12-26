# go.sh film : freezes the code and draws the whole film with two workers
F=$1; S=/tmp/bf/k/snap/$F; mkdir -p /tmp/bf/k/snap; rm -rf $S; mkdir -p $S
cd /home/claude/repo-yt && tar --exclude=.git --exclude=output --exclude=__pycache__ -cf - . | tar -xf - -C $S
rm -rf /tmp/bf/k/ch/$F; mkdir -p /tmp/bf/k/ch/$F
cd /tmp/bf/k; python3 render.py $F 0 2 > /tmp/bf/k/ch/$F.0.log 2>&1 &
cd /tmp/bf/k; python3 render.py $F 1 2 > /tmp/bf/k/ch/$F.1.log 2>&1 &
wait; echo rendered $(date +%H:%M)
