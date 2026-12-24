#!/bin/bash
# ses ve görüntü ayrı ayrı (tek komutta ffmpeg ara sıra kilitleniyordu) -> final/yagmur.mp4
set -ex; mkdir -p final out; python3 ses.py
timeout 60 ffmpeg -nostdin -y -loglevel error -i ses/ses.mp3 -i out/fon.wav -filter_complex "[0]aresample=48000,adelay=300:all=1,highpass=f=70,volume=5dB,apad=whole_dur=58.6,asplit[v][k];[1][k]sidechaincompress=threshold=.03:ratio=2.5:attack=15:release=260[f];[v][f]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[a]" -map "[a]" -t 58.6 out/ses.wav
g(){ timeout 420 ffmpeg -nostdin -y -loglevel error -framerate 30 -i out/yagmur/%04d.jpg -vf "scale=1440:2560:flags=lanczos:in_range=pc:out_range=tv:out_color_matrix=bt709,noise=c0s=1:c0f=t,format=yuv420p" -c:v libx264 -crf 19 -preset faster -maxrate 9M -bufsize 18M -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 out/v.mp4; }
g || g
timeout 60 ffmpeg -nostdin -y -loglevel error -i out/v.mp4 -i out/ses.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart final/yagmur.mp4; ls -la final
