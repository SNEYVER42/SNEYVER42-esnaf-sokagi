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


def main():
    kuru = "--kuru" in sys.argv
    if "--kontrol" in sys.argv:  # paylaşmadan bağlantıyı dener
        org = gql("query { account { organizations { id } } }")["account"]["organizations"][0]["id"]
        print("Buffer bağlantısı tamam. Kanallar:", [k["service"] for k in gql(f"query {{ channels(input: {{ organizationId: {s(org)} }}) {{ id service }} }}")["channels"]])
        return
    kuyruk = json.load(open(KUYRUK))
    sira = next((v for v in kuyruk if not v.get("paylasildi")), None)
    if not sira:
        print("Kuyrukta paylaşılacak video yok.")
        return
    if not os.path.exists(os.path.join(os.path.dirname(KUYRUK), "..", sira["dosya"])):
        sys.exit(f"Video depoda yok: {sira['dosya']}")
    url = REPO_RAW + sira["dosya"]
    if kuru:
        print("video:", url)
        for sv in ("instagram", "tiktok"):
            print(sv, meta(sv))
        print(sira["aciklama"])
        return
    if not KEY:
        sys.exit("BUFFER_API_KEY secret'ı eksik.")

    org = gql("query { account { organizations { id } } }")["account"]["organizations"][0]["id"]
    kanallar = [k for k in gql(f"query {{ channels(input: {{ organizationId: {s(org)} }}) {{ id service }} }}")["channels"] if meta(k["service"])]
    if not kanallar:
        sys.exit("Buffer'da Instagram/TikTok kanalı yok.")

    asset = post(UPLOAD, {"url": url, "metadata": {"name": os.path.basename(sira["dosya"]), "organizationId": org}}, {"Prefer": "wait=60"})
    aid, bekle = asset["id"], 5
    while asset.get("status") != "ready":
        if asset.get("status") == "failed":
            sys.exit(f"Video Buffer'a yüklenemedi: {asset}")
        time.sleep(bekle)
        bekle = min(bekle * 2, 60)
        asset = gql(f"query {{ assets(input: {{ organizationId: {s(org)}, ids: [{s(aid)}] }}) {{ edges {{ node {{ id status type }} }} }} }}")["assets"]["edges"][0]["node"]

    sonuc = {}
    for k in kanallar:
        m = f"""mutation {{ createPost(input: {{ text: {s(sira['aciklama'])}, channelId: {s(k['id'])}, schedulingType: automatic, mode: shareNow,
            assets: [{{ video: {{ id: {s(aid)} }} }}], metadata: {meta(k['service'])} }}) {{
            ... on PostActionSuccess {{ post {{ id }} }} ... on MutationError {{ message }} }} }}"""
        r = gql(m)["createPost"]
        sonuc[k["service"]] = r.get("post", {}).get("id") or f"HATA: {r.get('message')}"
    print(sonuc)
    if not any(not str(v).startswith("HATA") for v in sonuc.values()):
        sys.exit("Hiçbir platformda paylaşılamadı.")
    sira.update(paylasildi=True, buffer=sonuc, tarih=datetime.now(timezone(timedelta(hours=3))).strftime("%Y-%m-%d %H:%M"))
    json.dump(kuyruk, open(KUYRUK, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
