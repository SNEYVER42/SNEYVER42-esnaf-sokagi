"""Esnaf Sokağı bölüm render'ı.

    python3 render.py bolum.json            # final 1440x2560 MP4
    python3 render.py bolum.json --onizleme # 540x960 düşük çözünürlük onay kopyası
    python3 render.py bolum.json --kare     # her beat'ten tek kare (kontakt sayfası PNG)

Kurallar: kamera ve karakter hareketi alt-piksel (titreme yok), ağız çeneyi geçmez,
konuşmayan karakterin ağzı kapalı, tek kelimelik küçük altyazı, fon sesi hafif.
"""
import json, math, os, subprocess, sys, tempfile
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont
from karakter import ciz
from setler import set_ciz

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
ZEMIN = {"sokak_gunduz": 0.905, "sokak_aksam": 0.905}  # ayak çizgisi (h oranı); iç mekân 0.90


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def ses_oku(yol, fps):
    """Ses süresi + kare başına RMS (0..1)."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", yol, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32)
    n = 16000 // fps
    kare = len(a) // n + 1
    rms = np.array([np.sqrt(np.mean(a[i * n:(i + 1) * n] ** 2)) if len(a[i * n:(i + 1) * n]) else 0 for i in range(kare)])
    if rms.max() > 0:
        rms = rms / np.percentile(rms[rms > 0], 95)
    return len(a) / 16000, np.clip(rms, 0, 1.5)


def agiz_dizisi(rms):
    """RMS -> ağız şekli; her şekil en az 2 kare kalır (titreşim yok)."""
    out, son, tut = [], "kapali", 0
    sira = ["A", "E", "O", "A", "U", "E"]
    for i, v in enumerate(rms):
        if tut > 0:
            tut -= 1
            out.append(son)
            continue
        if v < 0.12:
            yeni = "kapali" if v < 0.06 else "M"
        elif v < 0.35:
            yeni = "hafif"
        else:
            yeni = sira[(i // 2) % len(sira)] if v < 0.8 else "A"
        son, tut = yeni, 2  # her ağız şekli en az 3 kare
        out.append(yeni)
    return out


def kelime_zamanlari(metin, sure, rms, fps):
    kel = metin.split()
    if not kel:
        return []
    konus = np.where(rms > 0.08)[0]
    t0, t1 = (konus[0] / fps, konus[-1] / fps) if len(konus) else (0, sure)
    top = sum(len(k) + 2 for k in kel)
    out, t = [], t0
    for k in kel:
        dt = (t1 - t0) * (len(k) + 2) / top
        out.append((t, t + dt, k.strip(".,!?;:…\"'")))
        t += dt
    return out


_SPRITE = {}


def sprite(kar, agiz, goz, px):
    key = (kar["id"], kar.get("gorunus", "on"), kar.get("ifade", "normal"), agiz, goz, kar.get("poz", "normal"), kar.get("ayna", False), kar.get("egim", 0), px)
    if key not in _SPRITE:
        im = ciz(kar["id"], kar.get("gorunus", "on"), kar.get("ifade", "normal"), agiz, goz, kar.get("poz", "normal"))
        if kar.get("egim"):  # derece; ayak ortası etrafında
            im = im.rotate(kar["egim"], resample=Image.BICUBIC, center=(im.width / 2, 880))
        if kar.get("ayna"):
            im = im.transpose(Image.FLIP_LEFT_RIGHT)
        im = im.resize((int(im.width * px), int(im.height * px)), Image.LANCZOS)
        a = np.array(im).astype(np.float32) / 255
        a[..., :3] *= a[..., 3:4]  # premultiplied
        _SPRITE[key] = a
    return _SPRITE[key]


def yapistir(canvas, spr, x, y):
    """Alt-piksel konumla premultiplied RGBA yapıştır (titremesiz)."""
    ix, iy = int(math.floor(x)), int(math.floor(y))
    fx, fy = x - ix, y - iy
    h, w = spr.shape[:2]
    M = np.float32([[1, 0, fx], [0, 1, fy]])
    s = cv2.warpAffine(spr, M, (w + 1, h + 1), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    H, W = canvas.shape[:2]
    x0, y0, x1, y1 = max(ix, 0), max(iy, 0), min(ix + w + 1, W), min(iy + h + 1, H)
    if x1 <= x0 or y1 <= y0:
        return
    s = s[y0 - iy:y1 - iy, x0 - ix:x1 - ix]
    c = canvas[y0:y1, x0:x1]
    c[:] = s[..., :3] + c * (1 - s[..., 3:4])


def etiket(kelime, W, H, oran=0.026):
    """Kâğıt etiket üstünde tek kelime; küçük ve okunur."""
    boy = int(H * oran)
    fo = ImageFont.truetype(FONT, boy)
    tw = int(ImageDraw.Draw(Image.new("L", (1, 1))).textlength(kelime, font=fo))
    pad = boy // 2
    im = Image.new("RGBA", (tw + pad * 2 + 12, boy + pad * 2 + 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 10, im.width - 2, im.height - 2], 10, fill=(60, 30, 15, 90))
    d.rounded_rectangle([2, 2, im.width - 8, im.height - 8], 10, fill=(248, 238, 214, 255))
    d.text((pad + 2, pad - boy * 0.08), kelime, font=fo, fill=(70, 35, 20))
    a = np.array(im).astype(np.float32) / 255
    a[..., :3] *= a[..., 3:4]
    return a


def main():
    js = json.load(open(sys.argv[1]))
    kok = os.path.dirname(os.path.abspath(sys.argv[1]))
    mod = "final" if len(sys.argv) < 3 else sys.argv[2].strip("-")
    fps = js.get("fps", 30)
    W, H = (540, 960) if mod == "onizleme" else (js.get("w", 1440), js.get("h", 2560))
    ad = js["ad"]

    # 1) zaman çizelgesi
    beats, t = [], 0.0
    for b in js["beats"]:
        b = dict(b)
        if b.get("ses"):
            sure, rms = ses_oku(os.path.join(kok, b["ses"]), fps)
            b["_ses_sure"] = sure
        else:
            sure, rms = b.get("sure", 1.5), np.zeros(int(b.get("sure", 1.5) * fps) + 1)
        b["_bas"], b["_rms"] = t, rms
        b["_sure"] = b.get("sure", sure + b.get("bosluk", 0.25))
        if b.get("kelimeler"):
            b["_kel"] = [(t0, t1, k.strip(".,!?;:…\"'")) for k, t0, t1 in b["kelimeler"]]
            # kelimeler arası boşlukta altyazı yanıp sönmesin: her kelime bir sonrakine kadar kalır
            b["_kel"] = [(t0, b["_kel"][i + 1][0] if i + 1 < len(b["_kel"]) else t1 + 0.25, k) for i, (t0, t1, k) in enumerate(b["_kel"])]
        else:
            b["_kel"] = kelime_zamanlari(b.get("metin", ""), sure, rms, fps)
        b["_agiz"] = agiz_dizisi(rms)
        # ~0.3 sn'lik iki yönlü üstel yumuşatma (faz kaymasız)
        a, z = 1 / (0.3 * fps), np.zeros(len(rms))
        for i in range(len(rms)):
            z[i] = z[i - 1] + a * (min(rms[i], 1.0) - z[i - 1]) if i else 0
        for i in range(len(rms) - 2, -1, -1):
            z[i] = z[i + 1] + a * (z[i] - z[i + 1])
        b["_zarf"] = z
        b["_no"] = len(beats)
        beats.append(b)
        t += b["_sure"]
    toplam = t

    # 2) sabit katmanlar
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vin = 1 - 0.28 * (((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.7)) ** 2)
    vin = np.clip(vin, 0.6, 1)[..., None].astype(np.float32)
    rng = np.random.default_rng(3)
    grain = [cv2.GaussianBlur(rng.normal(0, 0.035, (H, W)).astype(np.float32), (0, 0), 0.7)[..., None] for _ in range(6)]
    px_birim = 1.5 * H / 2560

    def kare_ciz(b, tl):
        bg = set_ciz(b["set"], W, H, b.get("odak", 0.5))
        c = np.array(bg.convert("RGB")).astype(np.float32) / 255
        fi = min(int(tl * fps), len(b["_rms"]) - 1)
        zemin = ZEMIN.get(b["set"], 0.90) * H
        for kar in b.get("karakterler", []):
            konusuyor = kar["id"].split("_")[0] == b.get("konusan")
            agiz = b["_agiz"][min(fi, len(b["_agiz"]) - 1)] if konusuyor else "kapali"
            if kar["id"] == "pasa":
                agiz = "kapali"
            faz = (sum(map(ord, kar["id"])) % 97) / 97 * 6.28
            gtime = (b["_bas"] + tl + faz) % 3.7
            goz = kar.get("goz") or ("kapali" if gtime < 0.12 else "acik")
            px = px_birim * kar.get("olcek", 1.0)
            spr = sprite(kar, agiz, goz, px)
            nefes = 0 if kar["id"] == "sayfa" else math.sin((b["_bas"] + tl) * (1.2 if kar["id"] == "pasa" else 2.1) + faz) * 2.0 * px
            vurgu = (b["_zarf"][fi] * 3 * px) if konusuyor else 0  # yumuşatılmış zarf: kare kare zıplama yok
            kx = kar.get("x", 0.5)
            if isinstance(kx, list):  # [başlangıç, bitiş]: beat boyunca yumuşak yürüme
                kx = kx[0] + (kx[1] - kx[0]) * ease(tl / max(b["_sure"], 0.01))
            x = kx * W - spr.shape[1] / 2
            y = zemin - 880 * px - nefes * 0.5 - vurgu - kar.get("yukari", 0) * H
            yapistir(c, spr, x, y)
        # sıcak ışık halesi (fener/ocak): sahneye bağlı, kamerayla birlikte hareket eder
        if b.get("parilti"):
            if "_hale" not in b:
                pr = b["parilti"]
                hx, hy, hr = pr["x"] * W, pr["y"] * H, pr.get("r", 0.35) * W
                b["_hale"] = (np.exp(-(((xx - hx) ** 2 + (yy - hy) ** 2) / (2 * hr * hr)))[..., None]
                              * np.float32(pr.get("guc", 1.0)) * np.float32([1.0, 0.62, 0.25])).astype(np.float32)
            c = c * (1 + b["_hale"] * 1.6) + b["_hale"] * 0.08
        # kamera (yumuşak, alt-piksel)
        kam = b.get("kamera", {})
        p = ease(tl / max(b["_sure"], 0.01))
        z0, z1 = kam.get("zoom", [1.0, 1.06])
        cx0, cx1 = kam.get("x", [0.5, 0.5])
        cy0, cy1 = kam.get("y", [0.55, 0.55])
        z = z0 + (z1 - z0) * p
        cx, cy = (cx0 + (cx1 - cx0) * p) * W, (cy0 + (cy1 - cy0) * p) * H
        cx = min(max(cx, W / (2 * z)), W - W / (2 * z))
        cy = min(max(cy, H / (2 * z)), H - H / (2 * z))
        M = np.float32([[z, 0, W / 2 - z * cx], [0, z, H / 2 - z * cy]])
        c = cv2.warpAffine(c, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        # ışık + grain
        isik = b.get("isik", js.get("isik", 1.0))
        if isinstance(isik, list):  # [önce, sonra, düşüş anı sn]: elektrik kesilmesi gibi ani geçiş
            isik = isik[1] if tl >= (isik[2] if len(isik) > 2 else 0.4) else isik[0]
        c = c * vin * np.float32(isik)
        c += grain[b["_no"] % 6]  # grain beat boyunca sabit: kare kare kaynama (titreme) yok
        # ekran kartları (kapak başlığı, "Yarın: …" vb.): kâğıt etiket, yumuşak beliriş
        kartlar = b.get("kart") or []
        if isinstance(kartlar, dict):
            kartlar = [kartlar]
        if b["_no"] == 0 and js.get("kapak"):
            kp = js["kapak"]
            kartlar = kartlar + [{"metin": kp["baslik"], "t": 0, "bitis": kp.get("sure", 1.8), "y": 0.14, "boy": 0.04},
                                 {"metin": kp["alt"], "t": 0, "bitis": kp.get("sure", 1.8), "y": 0.215, "boy": 0.019}]
        for kt in kartlar:
            t0k, t1k = kt.get("t", 0), kt.get("bitis", 1e9)
            if t0k <= tl < t1k:
                e = etiket(kt["metin"], W, H, kt.get("boy", 0.034))
                a = min(1.0, (tl - t0k) / 0.2, (t1k - tl) / 0.2)
                yapistir(c, e * np.float32(a), W / 2 - e.shape[1] / 2, H * kt.get("y", 0.2))
        # altyazı
        for t0, t1, k in b["_kel"]:
            if t0 <= tl < t1:
                e = etiket(k, W, H)
                yapistir(c, e, W / 2 - e.shape[1] / 2, H * 0.67)
                break
        return (np.clip(c, 0, 1) * 255).astype(np.uint8)

    os.makedirs(os.path.join(kok, "cikti"), exist_ok=True)
    if mod == "kare":
        kareler = [kare_ciz(b, b["_sure"] * 0.5) for b in beats]
        k = 4
        tw, th = 360, 640
        sat = (len(kareler) + k - 1) // k
        sheet = np.full((sat * (th + 40), k * tw, 3), 235, np.uint8)
        for i, im in enumerate(kareler):
            r, cc = divmod(i, k)
            sheet[r * (th + 40):r * (th + 40) + th, cc * tw:(cc + 1) * tw] = cv2.resize(im, (tw, th), interpolation=cv2.INTER_AREA)
            cv2.putText(sheet, f"{i + 1}", (cc * tw + 10, r * (th + 40) + th + 30), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (60, 30, 15), 2)
        out = os.path.join(kok, "cikti", f"{ad}_kareler.png")
        Image.fromarray(sheet).save(out)
        print(out)
        return

    # 3) ses: replikler + efektler + hafif fon
    tmp = tempfile.mkdtemp()
    ses_yol = os.path.join(tmp, "mix.wav")
    giris, filt, et = [], [], []
    for b in beats:
        if b.get("ses"):
            giris += ["-i", os.path.join(kok, b["ses"])]
            i = giris.count("-i") - 1
            filt.append(f"[{i}]adelay={int(b['_bas'] * 1000)}:all=1,volume={b.get('ses_seviye', 1.0)}[a{i}]")
            et.append(f"[a{i}]")
        for e in b.get("efekt", []):
            giris += ["-i", os.path.join(kok, e["dosya"])]
            i = giris.count("-i") - 1
            filt.append(f"[{i}]adelay={int((b['_bas'] + e.get('t', 0)) * 1000)}:all=1,volume={e.get('ses', 0.5)}[a{i}]")
            et.append(f"[a{i}]")
    if js.get("fon"):
        giris += ["-stream_loop", "-1", "-i", os.path.join(kok, js["fon"])]
        i = giris.count("-i") - 1
        filt.append(f"[{i}]volume={js.get('fon_ses', 0.08)},afade=t=out:st={max(toplam - 1, 0)}:d=1[a{i}]")
        et.append(f"[a{i}]")
    if et:
        fc = ";".join(filt) + ";" + "".join(et) + f"amix=inputs={len(et)}:normalize=0:duration=longest,atrim=0:{toplam},alimiter=limit=0.95[m]"
        subprocess.run(["ffmpeg", "-y", "-v", "error", *giris, "-filter_complex", fc, "-map", "[m]", "-ar", "48000", ses_yol], check=True)
    else:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo", "-t", str(toplam), ses_yol], check=True)

    # 4) video
    out = os.path.join(kok, "cikti", f"{ad}{'_onizleme' if mod == 'onizleme' else ''}.mp4")
    # CRF + tavan: düz kâğıt dokusu için yeterli kalite, 65 sn bile GitHub 50 MB sınırının altında kalır
    br = ["-b:v", "4M"] if mod == "onizleme" else ["-crf", "20", "-maxrate", "6M", "-bufsize", "12M", "-profile:v", "high", "-level", "5.1"]
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                           "-i", ses_yol, "-c:v", "libx264", "-preset", "veryfast", *br, "-pix_fmt", "yuv420p",
                           "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                           "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    n = int(round(toplam * fps))
    bi = 0
    for f in range(n):
        tt = f / fps
        while bi < len(beats) - 1 and tt >= beats[bi + 1]["_bas"]:
            bi += 1
        ff.stdin.write(kare_ciz(beats[bi], tt - beats[bi]["_bas"]).tobytes())
        if f % 60 == 0:
            print(f"{f}/{n}", flush=True)
    ff.stdin.close()
    ff.wait()
    print(out)


if __name__ == "__main__":
    main()
