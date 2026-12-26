# finish.sh film "Name" : joins the finished pieces with the finished sound (nothing is encoded twice) and checks the film
F=$1; N=$2; O=/tmp/bf/k/out/$F; cd /tmp/bf/k/snap/$F; D="/home/claude/Kissa Files - $N FINAL 1080p.mp4"
ls /tmp/bf/k/ch/$F/*.mp4 | grep -v "\.tmp\.mp4" | sort | sed "s|^|file '|; s|$|'|" > $O/list.txt; echo pieces $(wc -l < $O/list.txt)
[ $O/a.m4a -nt $O/mix.wav ] || python3 /home/claude/repo-yt/master.py $O/mix.wav $O/a.m4a; echo
ffmpeg -y -v error -f concat -safe 0 -i $O/list.txt -i $O/a.m4a -map 0:v -map 1:a -c copy -movflags +faststart "$D"
echo frames $(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 "$D") of $(python3 -c "print(round(float(open('$O/end.txt').read())*30))")
ffmpeg -hide_banner -nostats -i "$D" -vf "scale=480:-1,freezedetect=n=-58dB:d=1.6,blackdetect=d=.4:pix_th=.06" -af "ebur128=peak=true,silencedetect=n=-45dB:d=2.5" -f null - > $O/check.log 2>&1
grep -i "freeze_start\|freeze_dur\|black_start\|silence_\|    I: \|    Peak: \|error" $O/check.log | grep -v TARGET | tail -14
