"""Kuyruktaki sıradaki videoyu Buffer API ile Instagram (Reels) ve TikTok'a paylaşır, AI etiketi açık.

Ortam: BUFFER_API_KEY (Buffer > Settings > API, kişisel anahtar).
    python3 scripts/paylas.py          # paylaş
    python3 scripts/paylas.py --kuru   # istekleri gösterir, göndermez
"""
import json, os, sys, time, urllib.request
from datetime import datetime, timezone, timedelta

GQL = "https://api.buffer.com"
UPLOAD = "https://uploads.buffer.com/uploads/url"
REPO_RAW = "https://raw.githubusercontent.com/SNEYVER42/SNEYVER42-esnaf-sokagi/main/"
KUYRUK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "paylasim", "kuyruk.json")
KEY = os.environ.get("BUFFER_API_KEY", "")


def post(url, veri, ek=None):
    h = {"Content-Type": "application/json", "Authorization": f"Bearer {KEY}", **(ek or {})}
    req = urllib.request.Request(url, data=json.dumps(veri).encode(), headers=h, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Buffer hatası {e.code}: {e.read().decode()[:500]}")


def gql(q):
    d = post(GQL, {"query": q})
    if d.get("errors"):
        sys.exit(f"GraphQL hatası: {d['errors']}")
    return d["data"]


def s(x):  # JSON dizesi geçerli bir GraphQL dize sabitidir
    return json.dumps(x, ensure_ascii=False)


def meta(servis):
    if servis == "instagram":
        return "{ instagram: { type: reel, shouldShareToFeed: true, isAiGenerated: true } }"
    if servis == "tiktok":
        return "{ tiktok: { isAiGenerated: true } }"
    return None


def yukle(org, dosya):
    asset = post(UPLOAD, {"url": REPO_RAW + dosya, "metadata": {"name": os.path.basename(dosya), "organizationId": org}}, {"Prefer": "wait=60"})
    aid, bekle = asset["id"], 5
    while asset.get("status") != "ready":
        if asset.get("status") == "failed":
            sys.exit(f"Video Buffer'a yüklenemedi: {asset}")
        time.sleep(bekle)
        bekle = min(bekle * 2, 60)
        asset = gql(f"query {{ assets(input: {{ organizationId: {s(org)}, ids: [{s(aid)}] }}) {{ edges {{ node {{ id status type }} }} }} }}")["assets"]["edges"][0]["node"]
    return aid


def gonder(kanallar, metin, aid, zaman=None):
    mod = f"mode: customScheduled, dueAt: {s(zaman)}" if zaman else "mode: shareNow"
    sonuc = {}
    for k in kanallar:
        m = f"""mutation {{ createPost(input: {{ text: {s(metin)}, channelId: {s(k['id'])}, schedulingType: automatic, {mod},
            assets: [{{ video: {{ id: {s(aid)} }} }}], metadata: {meta(k['service'])} }}) {{
            ... on PostActionSuccess {{ post {{ id }} }} ... on MutationError {{ message }} }} }}"""
        r = gql(m)["createPost"]
        sonuc[k["service"]] = r.get("post", {}).get("id") or f"HATA: {r.get('message')}"
    return sonuc


def baglan():
    org = gql("query { account { organizations { id } } }")["account"]["organizations"][0]["id"]
    kanallar = [k for k in gql(f"query {{ channels(input: {{ organizationId: {s(org)} }}) {{ id service }} }}")["channels"] if meta(k["service"])]
    if not kanallar:
        sys.exit("Buffer'da Instagram/TikTok kanalı yok.")
    return org, kanallar


LIMIT = 10  # Buffer ücretsiz plan: kanal başına en fazla 10 planlı gönderi


def planla(kuyruk):
    """Bekleyen videoları Buffer'da günde bir, 20:00-22:00 arası rastgele saate planlar.
    Buffer'daki planlı gönderi sayısı LIMIT'i geçmez; kalanlar sonraki çalışmaya (3 günde bir) kalır.
    Kuyruk kaydında "tarih" (YYYY-MM-DD) varsa video o günden önce planlanmaz."""
    import random
    tr = timezone(timedelta(hours=3))
    simdi = datetime.now(tr)
    gun = simdi.date() if simdi.hour < 19 else simdi.date() + timedelta(days=1)
    planli = [datetime.strptime(v["planlandi"][:10], "%Y-%m-%d").date() for v in kuyruk if v.get("planlandi")]
    if planli:  # zaten planlı günlerin arkasına ekle, aynı güne iki video düşmesin
        gun = max(gun, max(planli) + timedelta(days=1))
    simdi_s = simdi.strftime("%Y-%m-%d %H:%M")
    bos = LIMIT - sum(1 for v in kuyruk if v.get("planlandi", "") > simdi_s)
    bekleyen = [v for v in kuyruk if not v.get("paylasildi") and not v.get("planlandi")
                and os.path.exists(os.path.join(os.path.dirname(KUYRUK), "..", v["dosya"]))]
    print(f"Buffer'da boş yer: {bos}, bekleyen video: {len(bekleyen)}")
    if bos <= 0 or not bekleyen:
        return
    org, kanallar = baglan()
    for v in bekleyen[:bos]:
        if v.get("tarih"):
            gun = max(gun, datetime.strptime(v["tarih"], "%Y-%m-%d").date())
        an = datetime(gun.year, gun.month, gun.day, 20, 0, tzinfo=tr) + timedelta(minutes=random.randint(0, 119))
        sonuc = gonder(kanallar, v["aciklama"], yukle(org, v["dosya"]), an.isoformat(timespec="seconds"))
        print(v["dosya"], an.strftime("%d.%m %H:%M"), sonuc)
        if all(str(x).startswith("HATA") for x in sonuc.values()):
            sys.exit("Planlama hatası, durdu.")
        v.update(planlandi=an.strftime("%Y-%m-%d %H:%M"), buffer=sonuc)
        json.dump(kuyruk, open(KUYRUK, "w"), ensure_ascii=False, indent=1)  # her adımda kaydet
        gun += timedelta(days=1)


def main():
    kuru = "--kuru" in sys.argv
    if "--kontrol" in sys.argv:  # paylaşmadan bağlantıyı dener
        print("Buffer bağlantısı tamam. Kanallar:", [k["service"] for k in baglan()[1]])
        return
    kuyruk = json.load(open(KUYRUK))
    if "--planla" in sys.argv:
        return planla(kuyruk)
    bugun = datetime.now(timezone(timedelta(hours=3))).strftime("%Y-%m-%d")
    if any(v.get("planlandi", "")[:10] >= bugun for v in kuyruk):  # Buffer'da planlı paylaşım varken cron ekstra paylaşmaz
        print("Buffer'da planlı paylaşım var; günlük paylaşım atlandı.")
        return
    sira = next((v for v in kuyruk if not v.get("paylasildi") and not v.get("planlandi")), None)
    if not sira:
        print("Kuyrukta paylaşılacak video yok.")
        return
    if not os.path.exists(os.path.join(os.path.dirname(KUYRUK), "..", sira["dosya"])):
        sys.exit(f"Video depoda yok: {sira['dosya']}")
    if kuru:
        print("video:", REPO_RAW + sira["dosya"], "\n", sira["aciklama"])
        return
    if not KEY:
        sys.exit("BUFFER_API_KEY secret'ı eksik.")
    org, kanallar = baglan()
    sonuc = gonder(kanallar, sira["aciklama"], yukle(org, sira["dosya"]))
    print(sonuc)
    if all(str(v).startswith("HATA") for v in sonuc.values()):
        sys.exit("Hiçbir platformda paylaşılamadı.")
    sira.update(paylasildi=True, buffer=sonuc, tarih=datetime.now(timezone(timedelta(hours=3))).strftime("%Y-%m-%d %H:%M"))
    json.dump(kuyruk, open(KUYRUK, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
