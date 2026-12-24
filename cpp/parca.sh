#!/bin/bash
# parca.sh <parça> <toplam>: kare/ içindeki hareketi çizer, yazıyı ekler, parca/NN.mp4 yazar
set -eo pipefail; a=$1; N=$2; T=1758; i=$((T*a/N)); n=$((T*(a+1)/N-i)); mkdir -p parca
./cpp/film kare 1440 2560 $i $n | ffmpeg -nostdin -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1440x2560 -framerate 30 -i - -framerate 30 -start_number $i -i kare/%04d.png -filter_complex "[0][1]overlay=format=gbrp,scale=out_range=tv:out_color_matrix=bt709,format=yuv420p" -frames:v $n -c:v libx264 -threads 2 -crf 17 -preset medium -maxrate 11M -bufsize 22M -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 parca/$(printf %02d $a).mp4
