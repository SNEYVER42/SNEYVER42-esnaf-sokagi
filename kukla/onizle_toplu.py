"""python3 onizle_toplu.py 23 24 ... → out/sNN.jpg; hatalı olanı atlar."""
import json, subprocess, sys
for n in sys.argv[1:]:
    subprocess.run(["python3", "hazirla.py", n], check=True, stdout=subprocess.DEVNULL); v = json.load(open("src/veri.json"))
    t = ",".join(f"{max(0, r['t'] - .12) * .3 + .7 * r['son']:.2f}" for r in v["replik"])
    r = subprocess.run(["node", "render.mjs", "--cols=8", "--w=250", f"--out=out/s{n}.jpg", f"--sheet={t}"], capture_output=True, text=True); print(n, (r.stdout + r.stderr).strip().splitlines()[-1][:300], flush=True)
