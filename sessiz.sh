#!/bin/bash
# ./sessiz.sh <sahne>: kareler → sessiz final/<sahne>.mp4
set -e; mkdir -p final; ffmpeg -y -loglevel error -framerate ${FPS:-30} -i out/$1/%04d.jpg -vf "scale=1440:2560:flags=lanczos:in_range=pc:out_range=tv:out_color_matrix=bt709,noise=c0s=3:c0f=t,format=yuv420p" -c:v libx264 -crf 17 -preset medium -maxrate 16M -bufsize 32M -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart final/$1.mp4
