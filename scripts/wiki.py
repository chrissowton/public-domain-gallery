"""Fetch plain-text Wikipedia articles listed in data/wiki.request into data/wiki/<id>.txt"""
import json, os, time, urllib.parse, urllib.request
req = json.load(open("data/wiki.request"))
os.makedirs("data/wiki", exist_ok=True)
UA = {"User-Agent": "GalleryMakerFactCheck/1.0 (github library bot)"}
for qid, title in req.items():
    if qid.startswith("_"):
        continue
    if os.path.exists(f"data/wiki/{qid}.txt"):
        continue
    lang = "en"
    if len(title) > 3 and title[2] == ":" and title[:2] in ("pt", "es", "ca"):
        lang, title = title[:2], title[3:]
    url = "https://%s.wikipedia.org/w/api.php?" % lang + urllib.parse.urlencode({
        "action": "query", "prop": "extracts", "explaintext": 1, "redirects": 1,
        "titles": title, "format": "json", "formatversion": 2})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                d = json.load(r)
            page = d["query"]["pages"][0]
            open(f"data/wiki/{qid}.txt", "w").write(page.get("title", "") + "\n\n" + page.get("extract", ""))
            break
        except Exception as e:
            print(qid, title, e); time.sleep(20 * (attempt + 1))
    time.sleep(4)
print("done", len(os.listdir("data/wiki")))
