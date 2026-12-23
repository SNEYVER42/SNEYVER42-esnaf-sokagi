"""python3 hazirla.py 92 → src/config.js, src/replik.js, src/scenes/bolum.js, assets/sfx.wav, src/veri.json (bölüm 92 için)."""
import glob, json, re, shutil, subprocess, sys
import numpy as np
no = int(sys.argv[1]); D = glob.glob(f"../bolumler/b{no}_*")[0]; b = json.load(open(D + "/bolum.json")); SR = 48000
def oku(f): return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], stdout=subprocess.PIPE, check=True).stdout, "<i2") / 32768
import os
ESKI = json.load(open(D + "/ses/zaman.json")) if os.path.exists(D + "/ses/zaman.json") else None   # eski bölüm: ses bitmiş videodan alınır (ses/karisik.m4a)
t = 0; R = []; kart = {}
for i, x in enumerate(b["beats"][:-1]):
    if ESKI: t = ESKI["t"][i]; kel = x["kelimeler"]; sure = kel[-1][2]
    else: a = oku(f"{D}/{x['ses']}"); sure = len(a) / 8000; kel = x.get("kelimeler")
    if not kel:   # kelime zamanı yoksa: sessizlikleri at, kalan konuşmayı harf sayısına göre böl
        n = 160; e = np.sqrt((a[:len(a) // n * n].reshape(-1, n) ** 2).mean(1)); ses = np.convolve(e > e.max() * .06, np.ones(7), "same") > 0
        yer = np.flatnonzero(ses) * n / 8000; w = x["metin"].split(); L = np.cumsum([0] + [len(k) + 1 for k in w]); p = np.interp(L / L[-1], np.linspace(0, 1, len(yer)), yer)
        kel = [[k, p[j], p[j + 1]] for j, k in enumerate(w)]
    R.append(dict(kim=x["konusan"], t=round(t, 3), son=round(min(t + sure, t + kel[-1][2] + .08), 3), kel=[[k, round(p + t, 3), round(z + t, 3)] for k, p, z in kel], ses=x["ses"]))
    if x.get("kart"): kart[i] = x["kart"]["metin"] if isinstance(x["kart"], dict) else " · ".join(k["metin"] for k in x["kart"])
    t += sure + x["bosluk"]
# son kart: sıradaki bölümün kapak başlığından; yayın sırası numaradan farklıysa buraya yaz
SIRA = {11: 13, 13: 16, 18: 15, 88: 76, 76: 80, 71: 19, 49: 51, 75: 77, 79: 81, 87: 89}
sd = b["beats"][-1]["kart"]["metin"]
if "akip et" not in sd:
    sd = json.load(open(glob.glob(f"../bolumler/b{SIRA.get(no, no + 1)}_*/bolum.json")[0]))["kapak"]["baslik"]; sd = "SIRADAKİ: " + sd + ("" if sd[-1] in "?!" else "!")
SON = ESKI["son"] if ESKI else t; DUR = round((ESKI["dur"] if ESKI else t + 1.9) * 24) / 24
E = [int(k) for k in kart if int(k)]
json.dump(dict(no=no, eski=bool(ESKI), dizin=D, fon=b["fon"], fon_ses=b["fon_ses"], dur=DUR, kareler=round(DUR * 24), replik=R), open("src/veri.json", "w"), ensure_ascii=False)
open("src/config.js", "w").write(f"const PROJECT = {{ duration: {DUR}, bpm: 100, offset: 0, fps: 24 }};\n")
open("src/replik.js", "w").write("const REPLIK = " + json.dumps(R, ensure_ascii=False) + ";\nconst BOLUM = " + json.dumps(dict(no=no, baslik=b["kapak"]["baslik"], kart=kart, siradaki=sd, son=round(SON, 3)), ensure_ascii=False) + ";\n")
import os; os.makedirs("src/scenes", exist_ok=True); ozel = f"sahneler/b{no}.js"
if not os.path.exists(ozel):   # toplu bölüm: otomatik yönetmen + sahneler/gag.js içindeki espriler
    ozel = "sahneler/gag.js"; tem = lambda m: re.sub(r"\s+", " ", re.sub("[\U0001F000-\U0001FAFF\u2600-\u27BF\u23E9-\u23FA\uFE0F\u2049\u2B50]", "", m.replace("➜", "→"))).strip()
    kart = {i: tem(k) for i, k in kart.items() if tem(k)}
    S = [dict(set=x["set"], ids=[k["id"] for k in x["karakterler"]], y={k["id"]: k.get("ifade", "normal") for k in x["karakterler"]}, m=x["metin"]) for x in b["beats"][:-1]]
    ek = open("src/replik.js").read(); ek = re.sub(r"const BOLUM = (.*);\n", lambda m: "const BOLUM = " + json.dumps({**json.loads(m[1]), "kart": kart, "sahne": S}, ensure_ascii=False) + ";\n", ek); open("src/replik.js", "w").write(ek)
shutil.copy(ozel, "src/scenes/bolum.js")
# efektler: sahne dosyasındaki "// EFEKT replik+saniye:ad*ses ..." satırlarından
x = np.zeros(int(DUR * SR)); r = np.random.default_rng(3); T = lambda d: np.arange(int(d * SR)) / SR
def gur(d, a, z): n = int(d * SR); f = np.fft.rfft(r.standard_normal(n)); h = np.fft.rfftfreq(n, 1 / SR); f[(h < a) | (h > z)] = 0; s = np.fft.irfft(f, n); return s / np.abs(s).max()
cam = lambda f, d=.35: sum(np.sin(2 * np.pi * f * k * T(d)) * np.exp(-T(d) * (16 + 6 * k)) / k for k in (1, 2.76, 5.4))
def dizi(l): s = np.zeros(int((max(a for a, _ in l) + .6) * SR)); [s.__setitem__(slice(int(a * SR), int(a * SR) + len(y)), s[int(a * SR):int(a * SR) + len(y)] + y) for a, y in l]; return s
adim = lambda: np.sin(2 * np.pi * 95 * T(.12)) * np.exp(-T(.12) * 45) + gur(.12, 300, 1800) * np.exp(-T(.12) * 70) * .4
makas = lambda: gur(.07, 3000, 9000) * np.exp(-T(.07) * 60)
F = dict(adim=lambda: .5 * adim(), kosu=lambda: .5 * dizi([(i / 4.4, adim()) for i in range(5)]), yuru=lambda: .4 * dizi([(i / 3, adim()) for i in range(6)]), cam=lambda: .1 * dizi([(i * .07, cam(f)) for i, f in enumerate((2100, 2500, 2300))]),
    kagit=lambda: .35 * gur(.45, 1500, 9000) * np.sin(np.pi * T(.45) / .45) ** .7, pop=lambda: .4 * np.sin(2 * np.pi * (420 * T(.14) + 900 * T(.14) ** 2)) * np.exp(-T(.14) * 26), gum=lambda: .6 * np.sin(2 * np.pi * 58 * T(.6)) * np.sin(np.pi * T(.6) / .6),
    makas=lambda: .3 * dizi([(i * .22 + j * .06, makas()) for i in range(4) for j in (0, 1)]), kirik=lambda: .22 * dizi([(0, gur(.3, 2500, 11000) * np.exp(-T(.3) * 14))] + [(i * .06, cam(1500 + 397 * (i * 3 % 7))) for i in range(9)]),
    zil=lambda: .12 * dizi([(0, cam(1760, .6)), (.13, cam(2217, .6))]), tik=lambda: .25 * cam(1300, .08), flas=lambda: .35 * dizi([(0, gur(.05, 2000, 9000)), (.09, gur(.04, 1000, 6000))]), miyav=lambda: .13 * np.sign(np.sin(2 * np.pi * np.cumsum(520 + 260 * np.sin(np.pi * T(.5) / .5)) / SR)) * np.sin(np.pi * T(.5) / .5),
    vin=lambda: .3 * gur(.35, 300, 2500) * np.sin(np.pi * T(.35) / .35) ** 2)
def koy(t, ad, g=1.):
    s = F[ad]() * g; i = int(max(0, t) * SR); s = s[:max(0, len(x) - i)]; x[i:i + len(s)] += s
for e in re.findall(r"^// EFEKT (.*)$", "" if ozel.endswith("gag.js") else open(ozel).read(), re.M):
    for q in e.split():
        m = re.fullmatch(r"(\d+)\+([\d.]+):(\w+)(?:\*([\d.]+))?", q); koy(R[int(m[1])]["t"] - .12 + float(m[2]), m[3], float(m[4] or 1))
for k in () if ESKI else (4, 8): koy(R[k]["t"] - .1, "kagit", .8)
if ozel.endswith("gag.js"): [koy(R[i]["t"] - .05, "pop", .5) for i in kart]
if not ESKI: koy(SON, "zil")
import wave; w = wave.open("assets/sfx.wav", "wb"); w.setparams((1, 2, SR, 0, "NONE", "")); w.writeframes((np.clip(x * .6, -1, 1) * 32767).astype("<i2").tobytes()); w.close()
print(no, D, "süre", DUR, "kare", round(DUR * 24), "replikler", [r["t"] for r in R])
