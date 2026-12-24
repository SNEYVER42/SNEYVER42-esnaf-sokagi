#!/bin/bash
# on/parca.sh <ad> <parça> <toplam> -> parca/<ad>_NN.mp4
set -eo pipefail; ad=$1; a=$2; N=$3; T=$(on/film $ad 1440 2560 sure 0); i=$((T*a/N)); n=$((T*(a+1)/N-i)); mkdir -p parca
on/film $ad 1440 2560 $i $n | ffmpeg -nostdin -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1440x2560 -framerate 30 -i - -vf "scale=out_range=tv:out_color_matrix=bt709,${RENK:+$RENK,}format=yuv420p" -frames:v $n -c:v libx264 -threads 1 -crf 18 -preset medium -maxrate 10M -bufsize 20M -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 parca/${ad}_$(printf %03d $a).mp4
