"""Buffer'da planlı gönderinin videosunu yeni final/ dosyasıyla değiştirir; saat ve metin aynı kalır.
python3 buffer_degistir.py bak | python3 buffer_degistir.py 11 13 ..."""
import json, os, re, sys
import paylas as p
kuyruk = json.load(open(p.KUYRUK))
if sys.argv[1] == "bak":   # yalnız okur
    print([a["name"] for a in p.gql('query { __type(name: "Mutation") { fields { name } } }')["__type"]["fields"]])
    print(p.gql('query { __type(name: "EditPostInput") { inputFields { name type { name kind ofType { name } } } } }'))
    sys.exit()
p.REPO_RAW = f"https://raw.githubusercontent.com/{os.environ['GITHUB_REPOSITORY']}/{os.environ['SHA']}/"   # dal adresi önbellekte eski videoyu verebilir
org, kanallar = p.baglan()
for n in map(int, sys.argv[1:]):
    v = next(x for x in kuyruk if int(re.search(r"b(\d+)", x["dosya"])[1]) == n)
    aid = p.yukle(org, v["dosya"])
    for servis, pid in v["buffer"].items():
        q = p.gql(f"query {{ post(input: {{ id: {p.s(pid)} }}) {{ status dueAt }} }}")["post"]
        if q["status"] != "scheduled": print(n, servis, "ATLANDI, durum:", q["status"]); continue
        r = p.gql(f"""mutation {{ editPost(input: {{ id: {p.s(pid)}, assets: [{{ video: {{ id: {p.s(aid)} }} }}] }}) {{ ... on PostActionSuccess {{ post {{ id status dueAt assets {{ source }} }} }} ... on MutationError {{ message }} }} }}""")["editPost"]
        print(n, servis, "önce", q["dueAt"], "→", json.dumps(r)[:400])
