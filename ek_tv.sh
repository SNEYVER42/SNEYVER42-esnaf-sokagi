#!/bin/bash
# parça videoları + ses -> final/<sahne>.mp4 (yeniden sıkıştırma yok, saniyeler sürer)
set -ex; s=$1; D=$(python3 -c "print(58.6)"); mkdir -p final out; python3 ses_tv.py
ffmpeg -nostdin -y -loglevel error -i ses/ses_tv.mp3 -i out/fon_tv.wav -filter_complex "[0]aresample=48000,adelay=300:all=1,highpass=f=70,volume=5dB,apad=whole_dur=$D,asplit[v][k];[1][k]sidechaincompress=threshold=.03:ratio=2.5:attack=15:release=260[f];[v][f]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[a]" -map "[a]" -t $D out/ses.wav
for f in $(ls parca/*.mp4 | sort); do echo "file '$PWD/$f'"; done > out/liste.txt; wc -l out/liste.txt
ffmpeg -nostdin -y -loglevel error -f concat -safe 0 -i out/liste.txt -i out/ses.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart final/$s.mp4
python3 - final/$s.mp4 <<'P'
import subprocess,sys,re
o=subprocess.run(['ffmpeg','-hide_banner','-nostdin','-i',sys.argv[1],'-map','0:v','-c','copy','-f','null','-'],capture_output=True,text=True).stderr
n=int(re.findall(r'frame=\s*(\d+)',o)[-1]);print('kare',n);assert n==1758,'eksik kare'
P
ls -la final
