#!/bin/bash
# on/ek.sh <ad>: parçaları ekler, ses koyar -> out/<ad>.mp4 (parça yoksa out/<ad>.sessiz.mp4 kullanılır: yalnız ses yenileme)
set -e; ad=$1; mkdir -p out
if ls parca/${ad}_*.mp4 >/dev/null 2>&1; then [ $(ls parca/${ad}_*.mp4|wc -l) = ${PARCA:-76} ]; for f in $(ls parca/${ad}_*.mp4|sort); do echo "file '$PWD/$f'"; done > out/$ad.txt; ffmpeg -nostdin -y -loglevel error -f concat -safe 0 -i out/$ad.txt -c copy out/$ad.sessiz.mp4; fi
D=$(python3 on/ses_on.py $ad); B=$(python3 -c "import json;print(int(1000*json.load(open('on/ses/$ad.json')).get('bas',.12)))")
ffmpeg -nostdin -y -loglevel error -i on/ses/$ad.mp3 -i out/fon_$ad.wav -filter_complex "[0]aresample=48000,adelay=$B:all=1,highpass=f=70,volume=5dB,apad=whole_dur=$D,asplit[v][k];[1][k]sidechaincompress=threshold=.03:ratio=2.5:attack=15:release=260[f];[v][f]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[a]" -map "[a]" -t $D out/$ad.wav
ffmpeg -nostdin -y -loglevel error -i out/$ad.sessiz.mp4 -i out/$ad.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart out/$ad.mp4
if [ $(stat -c %s out/$ad.mp4) -gt 92000000 ]; then ffmpeg -nostdin -y -loglevel error -i out/$ad.mp4 -c:v libx264 -preset medium -crf 20 -maxrate 11500k -bufsize 23M -pix_fmt yuv420p -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart out/k_$ad.mp4; mv out/k_$ad.mp4 out/$ad.mp4; fi # GitHub 100 MB sınırı
ls -la out/$ad.mp4
