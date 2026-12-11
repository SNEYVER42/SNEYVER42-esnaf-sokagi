"""Kuyruktaki sıradaki videoyu Instagram'a Reels olarak paylaşır (AI etiketi açık).

Ortam: IG_USER_ID, IG_TOKEN (Instagram API with Instagram Login, uzun ömürlü token).
    python3 scripts/paylas.py          # paylaş
    python3 scripts/paylas.py --kuru   # isteği gösterir, göndermez
"""
import json, os, sys, time, urllib.parse, urllib.request
from datetime import datetime, timezone, timedelta

API = "https://graph.instagram.com/v25.0"
REPO_RAW = "https://raw.githubusercontent.com/SNEYVER42/SNEYVER42-esnaf-sokagi/main/"
KUYRUK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "paylasim", "kuyruk.json")


def istek(yol, veri=None):
    url = f"{API}/{yol}"
    if veri is None:
        with urllib.request.urlopen(url, timeout=60) as r:
            return json.load(r)
    body = urllib.parse.urlencode(veri).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=body, method="POST"), timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"API hatası {e.code}: {e.read().decode()[:500]}")


def main():
    kuru = "--kuru" in sys.argv
    kuyruk = json.load(open(KUYRUK))
    sira = next((v for v in kuyruk if not v.get("paylasildi")), None)
    if not sira:
        print("Kuyrukta paylaşılacak video yok.")
        return
    yerel = os.path.join(os.path.dirname(KUYRUK), "..", sira["dosya"])
    if not os.path.exists(yerel):
        sys.exit(f"Video depoda yok: {sira['dosya']}")
    uid, tok = os.environ.get("IG_USER_ID"), os.environ.get("IG_TOKEN")
    veri = {"media_type": "REELS", "video_url": REPO_RAW + sira["dosya"], "caption": sira["aciklama"],
            "share_to_feed": "true", "is_ai_generated": "true", "access_token": tok or "<IG_TOKEN>"}
    if kuru:
        print(json.dumps({k: v for k, v in veri.items() if k != "access_token"}, ensure_ascii=False, indent=1))
        return
    if not uid or not tok:
        sys.exit("IG_USER_ID / IG_TOKEN secret'ları eksik.")
    kap = istek(f"{uid}/media", veri)["id"]
    for _ in range(60):  # video işlenene kadar en çok 15 dk bekle
        d = istek(f"{kap}?fields=status_code,status&access_token={tok}")
        if d.get("status_code") == "FINISHED":
            break
        if d.get("status_code") in ("ERROR", "EXPIRED"):
            sys.exit(f"Video işlenemedi: {d}")
        time.sleep(15)
    else:
        sys.exit("Video 15 dakikada işlenmedi.")
    yayin = istek(f"{uid}/media_publish", {"creation_id": kap, "access_token": tok})
    sira.update(paylasildi=True, media_id=yayin["id"],
                tarih=datetime.now(timezone(timedelta(hours=3))).strftime("%Y-%m-%d %H:%M"))
    json.dump(kuyruk, open(KUYRUK, "w"), ensure_ascii=False, indent=1)
    print("Paylaşıldı:", sira["dosya"], yayin)


if __name__ == "__main__":
    main()
