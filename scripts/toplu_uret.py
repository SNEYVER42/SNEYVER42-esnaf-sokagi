"""Tek JSON paketinden toplu ElevenLabs seslendirme + render + kuyruk ekleme."""
import json, os, subprocess, sys, urllib.request

KEY = os.environ.get("ELEVENLABS_API_KEY", "")
SESLER = {
    "hayri": "oafr6pIDZj0XlLA4eHub",
    "cemil": "xtPlXcRNvdlUVw2QsITM",
    "yusuf": "wRfRD9nLN4QfAuuFAyqY",
    "nermin": "Hr3W7yWIljG9YBJn39oK",
    "zeynep": "i50A6Mcx7A7vVwCVZVeZ",
}
ETIKET = "\n\nBu video yapay zekâ araçlarıyla üretilmiştir.\n#esnafsokağı #animasyon #komedi #mahalle #esnaf #yapayzeka #reels"


def tts(karakter, metin, cikti):
    if os.path.exists(cikti) and os.path.getsize(cikti) > 1000:
        return
    vid = SESLER[karakter.split("_")[0]]
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{vid}"
    veri = json.dumps({
        "text": metin,
        "model_id": "eleven_v4",
        "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}
    }).encode()
    req = urllib.request.Request(url, data=veri, headers={
        "xi-api-key": KEY,
        "Content-Type": "application/json",
        "Accept": "audio/mpeg",
    })
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            open(cikti, "wb").write(r.read())
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs hatası ({karakter}): {e.code} {e.read().decode()[:300]}")


def uret(paket_yol):
    if not KEY:
        sys.exit("ELEVENLABS_API_KEY secret'ı eksik.")
    paket = json.load(open(paket_yol, encoding="utf-8"))
    kuyruk_yol = "paylasim/kuyruk.json"
    kuyruk = json.load(open(kuyruk_yol, encoding="utf-8")) if os.path.exists(kuyruk_yol) else []
    mevcut = {x["dosya"] for x in kuyruk}

    for bol in paket["bolumler"]:
        ad = bol["ad"]
        if os.path.exists(f"final/{ad}.mp4"):
            print(f"Atlandı (zaten var): {ad}")
            continue
        klasor = f"bolumler/{ad}"
        os.makedirs(f"{klasor}/ses", exist_ok=True)
        for i, b in enumerate(bol["beats"]):
            if b.get("konusan") and b.get("metin"):
                dosya = f"ses/{i+1:02d}_{b['konusan']}.mp3"
                tts(b["konusan"], b.get("ses_metin", b["metin"]), f"{klasor}/{dosya}")
                b["ses"] = dosya
                b.pop("ses_metin", None)

        aciklama = bol.pop("aciklama", "")
        tarih = bol.pop("tarih", None)
        json.dump(bol, open(f"{klasor}/bolum.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        json.dump({}, open(f"{klasor}/sesler.json", "w", encoding="utf-8"))

        print(f"Render başlıyor: {ad}", flush=True)
        subprocess.run(["python3", "scripts/render.py", f"{klasor}/bolum.json"], check=True)
        os.makedirs("final", exist_ok=True)
        os.replace(f"{klasor}/cikti/{ad}.mp4", f"final/{ad}.mp4")

        hedef = f"final/{ad}.mp4"
        if aciklama and hedef not in mevcut:
            kayit = {"dosya": hedef, "aciklama": aciklama + ETIKET}
            if tarih:
                kayit["tarih"] = tarih
            kuyruk.append(kayit)
            mevcut.add(hedef)
            json.dump(kuyruk, open(kuyruk_yol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"Bitti: {ad}", flush=True)


if __name__ == "__main__":
    for p in sys.argv[1:]:
        uret(p)
