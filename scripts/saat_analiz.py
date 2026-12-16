"""Buffer'da gonderilmis paylasimlarin metriklerinden en iyi yarim saatlik dilimleri bulur.
Env: BUFFER_TOKEN, OUT (json yolu). Org'daki tum kanallar kullanilir.
Skor (medyan, tek viral video sapitmasin): goruntulenme / ayni kanalin medyan goruntulenmesi (platformlar arasi karsilastirilabilir).
hazir=True ancak en az 3 dilimde >= MIN_N paylasim olunca. Planlayicilar bu dosyayi okur."""
import json, os, statistics, sys, urllib.request
from datetime import datetime, timedelta, timezone
TR = timezone(timedelta(hours=3)); MIN_N = 5; GUN = 60

def gql(q, v=None):
    r = urllib.request.Request("https://api.buffer.com", json.dumps({"query": q, "variables": v or {}}).encode(),
        {"Authorization": "Bearer " + os.environ["BUFFER_TOKEN"], "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(r, timeout=60))
    if d.get("errors"): sys.exit("GQL HATA: " + json.dumps(d["errors"], ensure_ascii=False)[:1500])
    return d["data"]

def dilim(dt): return f"{dt.hour:02d}:{30 if dt.minute >= 30 else 0:02d}"

def ozet(kayit):  # kayit: [(kanal, datetime, views)]
    med = {c: statistics.median([v for k, _, v in kayit if k == c]) or 1 for c in {k for k, _, _ in kayit}}
    sl = {}
    for c, t, v in kayit: sl.setdefault(dilim(t), []).append(v / med[c])
    slot = {k: {"n": len(v), "skor": round(statistics.median(v), 3)} for k, v in sorted(sl.items())}
    yeterli = [k for k, s in slot.items() if s["n"] >= MIN_N]
    return {"guncelleme": datetime.now(TR).strftime("%Y-%m-%d %H:%M"), "paylasim": len(kayit),
            "hazir": len(yeterli) >= 3, "en_iyi": sorted(yeterli, key=lambda k: -slot[k]["skor"])[:4], "slotlar": slot}

_t = [("a", datetime(2026, 1, 1, 20, h % 2 * 30, tzinfo=TR), 10 + h) for h in range(12)]
assert ozet(_t)["slotlar"]["20:30"]["n"] == 6 and not ozet(_t)["hazir"]

def analiz():
    org = gql("{account{organizations{id}}}")["account"]["organizations"][0]["id"]
    bas = (datetime.now(TR) - timedelta(days=GUN)).isoformat()
    kayit, after = [], None
    while True:
        d = gql('query($o:OrganizationId!,$a:String,$s:DateTime){posts(input:{organizationId:$o,filter:{status:[sent],dueAt:{start:$s}}},first:100,after:$a){edges{node{channelId sentAt metrics{type value}}}pageInfo{endCursor hasNextPage}}}',
                {"o": org, "a": after, "s": bas})["posts"]
        for e in d["edges"]:
            n = e["node"]; m = {x["type"]: x["value"] for x in (n.get("metrics") or [])}
            if n["sentAt"] and "views" in m:
                kayit.append((n["channelId"], datetime.fromisoformat(n["sentAt"].replace("Z", "+00:00")).astimezone(TR), m["views"]))
        if not d["pageInfo"]["hasNextPage"]: break
        after = d["pageInfo"]["endCursor"]
    return ozet(kayit)

if __name__ == "__main__":
    r = analiz(); json.dump(r, open(os.environ["OUT"], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({k: r[k] for k in ("paylasim", "hazir", "en_iyi")}, ensure_ascii=False))
