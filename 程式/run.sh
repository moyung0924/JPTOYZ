# 整成片：bash run.sh（要先改好 config.py，放好 items.json、five、open.mp3、end_voice.mp3）
set -e; export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
python pages.py; python sched.py
N=$(python -c "import json;print(len(json.load(open('sched.json'))))"); a=$((N/3)); b=$((N*2/3))
python cut.py a.mp4 0 $a & p1=$!; python cut.py b.mp4 $a $b & p2=$!; python cut.py c.mp4 $b 999 & p3=$!
wait $p1; wait $p2; wait $p3
printf "file 'a.mp4'\nfile 'b.mp4'\nfile 'c.mp4'\n" > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy frames.mp4; python mix.py
