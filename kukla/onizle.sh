#!/bin/bash
# ./onizle.sh 95 → out/s95.jpg (her çekimden bir kare)
python3 hazirla.py $1 >/dev/null && node render.mjs --cols=7 --w=280 --out=out/s$1.jpg --sheet=$(python3 -c "
import json;v=json.load(open('src/veri.json'));print(','.join(f\"{(r['t']-.12)*.35+.65*r['son']:.2f}\" for r in v['replik'])+f\",{v['dur']-.7:.2f}\")") 2>&1 | grep -v '^$' | tail -3
