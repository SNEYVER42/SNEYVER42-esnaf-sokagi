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


def kayitli(org, kanallar):
    """Buffer'da zaten olan (planlı/gönderilmiş/taslak/hatalı) gönderilerin video adları ve metinleri."""
    adlar, metinler, after = set(), set(), None
    ids = [k["id"] for k in kanallar]
    while True:
        a = f", after: {s(after)}" if after else ""
        d = gql(f"""query {{ posts(input: {{ organizationId: {s(org)}, filter: {{ channelIds: {s(ids)}, status: [scheduled, sent, draft, error] }} }}, first: 100{a}) {{
            edges {{ node {{ text assets {{ source }} }} }} pageInfo {{ endCursor hasNextPage }} }} }}""")["posts"]
        for e in d["edges"]:
            n = e["node"]
            metinler.add((n.get("text") or "").strip())
            adlar |= {(x.get("source") or "").split("?")[0].rsplit("/", 1)[-1] for x in n.get("assets") or []}
        if not d["pageInfo"]["hasNextPage"]:
            return adlar, metinler
        after = d["pageInfo"]["endCursor"]


def tekrar(v, kuyruk, adlar, metinler):
    """TEKRAR KORUMASI: video Buffer'da ya da kuyrukta zaten planlı/paylaşılmışsa True."""
    ad = os.path.basename(v["dosya"])
    if ad in adlar or v["aciklama"].strip() in metinler:
        return True
    return any(u is not v and u["dosya"] == v["dosya"] and (u.get("planlandi") or u.get("paylasildi")) for u in kuyruk)


def ele(kuyruk, bekleyen, adlar, metinler):
    """Tekrar olanları 'atlandi' diye işaretler, kalanları döndürür."""
    temiz = []
    for v in bekleyen:
        if tekrar(v, kuyruk, adlar, metinler):
            v["atlandi"] = "Buffer'da/kuyrukta zaten var"
            print("TEKRAR, atlandı:", v["dosya"])
        else:
            temiz.append(v)
    json.dump(kuyruk, open(KUYRUK, "w"), ensure_ascii=False, indent=1)
    return temiz


def depoda(dosya):
    """Video depoda var mı? (checkout videoları indirmez; git ağacına bakılır)"""
    import subprocess
    return bool(subprocess.run(["git", "ls-tree", "--name-only", "HEAD", dosya], capture_output=True, text=True,
                               cwd=os.path.join(os.path.dirname(KUYRUK), "..")).stdout.strip())


def esitle(kuyruk, simdi):
    """Planlı gönderilerin Buffer'daki eski açıklamasını kuyruktakiyle yeniler."""
    sinir = (simdi + timedelta(minutes=15)).strftime("%Y-%m-%d %H:%M")
    metin = {i: v["aciklama"].strip() for v in kuyruk if v.get("planlandi", "") > sinir for i in (v.get("buffer") or {}).values()}
    org, kanallar = baglan()
    for e in gql(f"""query {{ posts(input: {{ organizationId: {s(org)}, filter: {{ channelIds: {s([k["id"] for k in kanallar])}, status: [scheduled] }} }}, first: 100) {{
            edges {{ node {{ id dueAt text }} }} }} }}""")["posts"]["edges"]:
        p = e["node"]
        if metin.get(p["id"], (p.get("text") or "").strip()) == (p.get("text") or "").strip():
            continue
        r = gql(f"mutation {{ editPost(input: {{ id: {s(p['id'])}, mode: customScheduled, dueAt: {s(p['dueAt'])}, text: {s(metin[p['id']])} }}) {{ __typename ... on MutationError {{ message }} }} }}")["editPost"]
        print("metin yenilendi:", p["dueAt"], metin[p["id"]][:40], r)


def aksam(g):
    """O gün için 17:30-20:25 arası karışık saat (kullanıcı, 29.12.2026: 20:30'u geçmesin)."""
    import random
    return g.replace(hour=17, minute=30, second=0, microsecond=0) + timedelta(minutes=random.randint(0, 175))


def saat_duzelt(kuyruk, simdi):
    """17:30-20:30 dışındaki planlı gönderileri aynı gün aralığın içine çeker; aynı günün öbür videosuna en az 45 dk uzak durur."""
    oku = lambda t: datetime.strptime(t, "%Y-%m-%d %H:%M").replace(tzinfo=simdi.tzinfo)
    for v in kuyruk:
        if not v.get("planlandi") or not v.get("buffer") or oku(v["planlandi"]) < simdi + timedelta(minutes=15) or "17:30" <= v["planlandi"][11:] <= "20:30":
            continue
        e = oku(v["planlandi"])
        obur = [oku(u["planlandi"]) for u in kuyruk if u is not v and u.get("planlandi", "")[:10] == v["planlandi"][:10]]
        uygun = [y for y in (aksam(e) for _ in range(50)) if y > simdi + timedelta(minutes=15) and all(abs(y - o) >= timedelta(minutes=45) for o in obur)]
        if not uygun:
            continue
        y = uygun[0]
        for i in v["buffer"].values():
            r = gql(f"mutation {{ editPost(input: {{ id: {s(i)}, mode: customScheduled, dueAt: {s(y.isoformat())} }}) {{ __typename ... on MutationError {{ message }} }} }}")["editPost"]
            print("saat:", v["dosya"], e.strftime("%d.%m %H:%M"), "->", y.strftime("%H:%M"), r)
            if r["__typename"] != "PostActionSuccess":
                sys.exit("Saat değiştirilemedi, durdu.")
        v["planlandi"] = y.strftime("%Y-%m-%d %H:%M")
        json.dump(kuyruk, open(KUYRUK, "w"), ensure_ascii=False, indent=1)


LIMIT = 10  # Buffer ücretsiz plan: kanal başına en fazla 10 planlı gönderi


def planla(kuyruk):
    """Bekleyen videoları Buffer'da günde bir, 17:30-20:30 arası rastgele saate planlar.
    Buffer'daki planlı gönderi sayısı LIMIT'i geçmez; kalanlar ertesi günün çalışmasına kalır.
    Kuyruk kaydında "tarih" (YYYY-MM-DD) varsa video o günden önce planlanmaz."""
    tr = timezone(timedelta(hours=3))
    simdi = datetime.now(tr)
    gun = simdi.date() if simdi.hour < 17 else simdi.date() + timedelta(days=1)
    dolu = {datetime.strptime(v["planlandi"][:10], "%Y-%m-%d").date() for v in kuyruk if v.get("planlandi")}
    simdi_s = simdi.strftime("%Y-%m-%d %H:%M")
    saat_duzelt(kuyruk, simdi)
    esitle(kuyruk, simdi)
    bos = LIMIT - sum(1 for v in kuyruk if v.get("planlandi", "") > simdi_s)
    bekleyen = [v for v in kuyruk if not v.get("paylasildi") and not v.get("planlandi") and not v.get("atlandi")
                and depoda(v["dosya"])]
    if bos <= 0 or not bekleyen:
        print(f"Buffer'da boş yer: {bos}, bekleyen video: {len(bekleyen)}")
        return
    org, kanallar = baglan()
    bekleyen = ele(kuyruk, bekleyen, *kayitli(org, kanallar))
    print(f"Buffer'da boş yer: {bos}, bekleyen video: {len(bekleyen)}")
    sabit = lambda v: v.get("sabit", "") > simdi_s   # "sabit" (YYYY-MM-DD HH:MM): dolu güne de tam bu saate planlanır, sırada öne geçer
    for v in sorted(bekleyen, key=lambda v: not sabit(v))[:bos]:
        g = max(gun, datetime.strptime(v["tarih"], "%Y-%m-%d").date()) if v.get("tarih") else gun
        while not sabit(v) and g in dolu:  # ilk boş güne koy: aynı güne iki video düşmez, arada boş gün kalmaz
            g += timedelta(days=1)
        dolu.add(g)
        an = aksam(datetime(g.year, g.month, g.day, tzinfo=tr))
        if sabit(v):
            an = datetime.strptime(v["sabit"], "%Y-%m-%d %H:%M").replace(tzinfo=tr)
        sonuc = gonder(kanallar, v["aciklama"], yukle(org, v["dosya"]), an.isoformat(timespec="seconds"))
        print(v["dosya"], an.strftime("%d.%m %H:%M"), sonuc)
        if all(str(x).startswith("HATA") for x in sonuc.values()):
            sys.exit("Planlama hatası, durdu.")
        v.update(planlandi=an.strftime("%Y-%m-%d %H:%M"), buffer=sonuc)
        json.dump(kuyruk, open(KUYRUK, "w"), ensure_ascii=False, indent=1)  # her adımda kaydet


def main():
    kuru = "--kuru" in sys.argv
    if "--kontrol" in sys.argv:  # paylaşmadan bağlantıyı dener
        org, kanallar = baglan()
        adlar, metinler = kayitli(org, kanallar)
        print("Buffer bağlantısı tamam. Kanallar:", [k["service"] for k in kanallar], "| Buffer'daki gönderi metni:", len(metinler), "| video adı örnek:", sorted(adlar)[:5])
        return
    kuyruk = json.load(open(KUYRUK))
    if "--planla" in sys.argv:
        return planla(kuyruk)
    bugun = datetime.now(timezone(timedelta(hours=3))).strftime("%Y-%m-%d")
    if any(v.get("planlandi", "")[:10] >= bugun for v in kuyruk):  # Buffer'da planlı paylaşım varken cron ekstra paylaşmaz
        print("Buffer'da planlı paylaşım var; günlük paylaşım atlandı.")
        return
    sira = next((v for v in kuyruk if not v.get("paylasildi") and not v.get("planlandi") and not v.get("atlandi")), None)
    if not sira:
        print("Kuyrukta paylaşılacak video yok.")
        return
    if not depoda(sira["dosya"]):
        sys.exit(f"Video depoda yok: {sira['dosya']}")
    if kuru:
        print("video:", REPO_RAW + sira["dosya"], "\n", sira["aciklama"])
        return
    if not KEY:
        sys.exit("BUFFER_API_KEY secret'ı eksik.")
    org, kanallar = baglan()
    if not ele(kuyruk, [sira], *kayitli(org, kanallar)):
        return
    sonuc = gonder(kanallar, sira["aciklama"], yukle(org, sira["dosya"]))
    print(sonuc)
    if all(str(v).startswith("HATA") for v in sonuc.values()):
        sys.exit("Hiçbir platformda paylaşılamadı.")
    sira.update(paylasildi=True, buffer=sonuc, tarih=datetime.now(timezone(timedelta(hours=3))).strftime("%Y-%m-%d %H:%M"))
    json.dump(kuyruk, open(KUYRUK, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
