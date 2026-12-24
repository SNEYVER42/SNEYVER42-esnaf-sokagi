#!/bin/bash
# ./birlestir.sh <sahne>: kareler + efekt + (varsa) ses/*.mp3 → final/<sahne>.mp4
set -e; s=$1; mkdir -p final out; python3 ses.py $s; g=(-framerate ${FPS:-30} -i out/$s/%04d.jpg -i out/$s.wav); f=""; m="[1]"; n=2
ek(){ if [ -f ses/$1.mp3 ]; then g+=(-i ses/$1.mp3); f+="[$n]aresample=48000,adelay=$2:all=1[v$n];"; m+="[v$n]"; n=$((n+1)); fi; }
[ $s = sinan ] && ek sinan 300; if [ $s = astro ]; then ek a1 500; ek a2 4950; ek a3 8450; fi
ffmpeg -y -loglevel error "${g[@]}" -filter_complex "$f${m}amix=inputs=$((n-1)):duration=first:normalize=0,loudnorm=I=-16:TP=-1.5,aresample=48000[a]" -map 0:v -map "[a]" -vf "scale=1440:2560:flags=lanczos:in_range=pc:out_range=tv:out_color_matrix=bt709,noise=c0s=3:c0f=t,format=yuv420p" -c:v libx264 -crf 17 -preset medium -maxrate 16M -bufsize 32M -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -shortest -movflags +faststart final/$s.mp4
