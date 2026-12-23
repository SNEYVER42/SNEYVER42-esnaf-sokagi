"""Buffer'da planlı gönderinin videosunu yeni final/ dosyasıyla değiştirir; saat ve metin aynı kalır.
python3 buffer_degistir.py bak | python3 buffer_degistir.py 11 13 ...
19=50: 19'un gönderisine 50'nin videosu ve metni geçer, 19 sıraya döner."""
import json, os, re, sys
import paylas as p
kuyruk = json.load(open(p.KUYRUK))
if sys.argv[1] == "bak":   # yalnız okur
    tip = p.gql('query { __type(name: "PostMetadata") { possibleTypes { name fields { name type { kind ofType { kind } } } } } }')["__type"]["possibleTypes"]
    alan = " ".join(f"... on {t['name']} {{ {' '.join(t['name'][:2] + '_' + a['name'] + ': ' + a['name'] for a in t['fields'] if a['name'] in ('type', 'isAiGenerated', 'shouldShareToFeed'))} }}" for t in tip if t["name"].startswith(("Insta", "Tik")))
    simdi = p.datetime.now().strftime("%Y-%m-%d")
    for v in kuyruk:
        if v.get("planlandi", "")[:10] >= simdi:
            for servis, pid in v["buffer"].items():
                q = p.gql(f"query {{ post(input: {{ id: {p.s(pid)} }}) {{ status dueAt text assets {{ source }} metadata {{ {alan} }} }} }}")["post"]
                print(v["dosya"], servis, q["status"], q["dueAt"], q["metadata"], "metin aynı:", q["text"].strip() == v["aciklama"].strip(), (q["assets"][0]["source"] or "")[-24:])
    sys.exit()
p.REPO_RAW = f"https://raw.githubusercontent.com/{os.environ['GITHUB_REPOSITORY']}/{os.environ['SHA']}/"   # dal adresi önbellekte eski videoyu verebilir
org, kanallar = p.baglan()
bul = lambda n: next(x for x in kuyruk if int(re.search(r"b(\d+)", x["dosya"])[1]) == n)
for a in sys.argv[1:]:
    n, _, m = a.partition("="); v = bul(int(n)); y = bul(int(m)) if m else v
    if m and (y.get("planlandi") or not v.get("planlandi")): sys.exit(f"{a}: {m} zaten planlı ya da {n} planlı değil")
    metin = f"text: {p.s(y['aciklama'])}, " if m else ""; tamam = []
    aid = p.yukle(org, y["dosya"])
    for servis, pid in v["buffer"].items():
        q = p.gql(f"query {{ post(input: {{ id: {p.s(pid)} }}) {{ status dueAt }} }}")["post"]
        if q["status"] != "scheduled": print(n, servis, "ATLANDI, durum:", q["status"]); continue
        r = p.gql(f"""mutation {{ editPost(input: {{ id: {p.s(pid)}, {metin}assets: [{{ video: {{ id: {p.s(aid)} }} }}] }}) {{ ... on PostActionSuccess {{ post {{ id status dueAt assets {{ source }} }} }} ... on MutationError {{ message }} }} }}""")["editPost"]
        print(n, servis, "önce", q["dueAt"], "→", json.dumps(r)[:400]); tamam.append("post" in r)
    if m:
        if tamam != [True] * len(v["buffer"]): sys.exit(f"{a} yarım kaldı: {tamam}")
        y["planlandi"], y["buffer"] = v.pop("planlandi"), v.pop("buffer"); json.dump(kuyruk, open(p.KUYRUK, "w"), ensure_ascii=False, indent=1)
