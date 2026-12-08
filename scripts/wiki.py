"""Fetch plain-text Wikipedia articles listed in data/wiki.request into data/wiki/<id>.txt"""
import json, os, time, urllib.parse, urllib.request
req = json.load(open("data/wiki.request"))
os.makedirs("data/wiki", exist_ok=True)
UA = {"User-Agent": "GalleryMakerFactCheck/1.0 (github library bot)"}
for qid, title in req.items():
    url = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query", "prop": "extracts", "explaintext": 1, "redirects": 1,
        "titles": title, "format": "json", "formatversion": 2})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                d = json.load(r)
            page = d["query"]["pages"][0]
            open(f"data/wiki/{qid}.txt", "w").write(page.get("title", "") + "\n\n" + page.get("extract", ""))
            break
        except Exception as e:
            print(qid, title, e); time.sleep(3)
    time.sleep(0.5)
print("done", len(os.listdir("data/wiki")))
