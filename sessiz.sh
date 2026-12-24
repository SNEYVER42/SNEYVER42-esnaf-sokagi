#!/bin/bash
# ./sessiz.sh <sahne>: kareler → sessiz final/<sahne>.mp4
set -e; mkdir -p final; ffmpeg -y -loglevel error -framerate 24 -i out/$1/%04d.jpg -vf "scale=1440:2560:flags=lanczos,format=yuv420p" -c:v libx264 -crf 17 -preset medium -maxrate 14M -bufsize 28M -movflags +faststart final/$1.mp4
