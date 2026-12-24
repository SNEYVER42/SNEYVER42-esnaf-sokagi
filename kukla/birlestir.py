"""python3 birlestir.py <kare klasörü | -> <çıktı.mp4>: kareler + replikler + fon + efekt → 1440x2560. '-' = yalnız ses (deneme)."""
import json, subprocess, sys
v = json.load(open("src/veri.json")); R = v["replik"]; D = v["dizin"]; kare, out = sys.argv[1:]; n = len(R); d = v["dur"]
g = [a for r in R for a in ("-i", f"{D}/{r['ses']}")] + ["-stream_loop", "-1", "-i", f"{D}/{v['fon']}", "-i", "assets/sfx.wav"]
f = "".join(f"[{i}]adelay={int(r['t'] * 1000)}:all=1[a{i}];" for i, r in enumerate(R)) + f"[{n}]volume={v['fon_ses']},afade=t=out:st={d - 1}:d=1[f];[{n + 1}]volume=0.5[x];" + "".join(f"[a{i}]" for i in range(n)) + f"[f][x]amix=inputs={n + 2}:normalize=0:duration=longest,atrim=0:{d},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[m]"
if v["eski"]: n = 0; g = ["-i", f"{D}/ses/karisik.m4a", "-i", "assets/sfx.wav"]; f = f"[1]volume=0.4[x];[0][x]amix=inputs=2:normalize=0:duration=longest,atrim=0:{d},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[m]"
V = [] if kare == "-" else ["-framerate", "24", "-i", f"{kare}/f%05d.jpg"]
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *g, *V, "-filter_complex", f, "-map", "[m]", *([] if not V else ["-map", f"{n + 2}:v", "-vf", "scale=1440:2560:flags=lanczos:out_range=tv:out_color_matrix=bt709", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]), "-t", str(d), "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
