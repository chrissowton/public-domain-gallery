import json, os, shutil
from PIL import Image

REPO = "/home/claude/public-domain-gallery"
OUT = "/home/claude/site"
sel = json.load(open("/home/claude/selected_full.json"))
os.makedirs(OUT + "/img", exist_ok=True)
os.makedirs(OUT + "/thumb", exist_ok=True)

lib = []
for r in sel:
    p = f"{REPO}/library/img/{r['id']}.jpg"
    if not os.path.exists(p):
        print("missing", r["id"], r["title"])
        continue
    w, h = Image.open(p).size
    o = {"id": r["id"], "t": r["title"], "a": r["artist"], "ab": r.get("artistBorn"), "ad": r.get("artistDied"),
         "d": r.get("date"), "c": r.get("collection"), "l": r.get("location"), "mv": r.get("movement"),
         "g": r.get("genre"), "md": r.get("medium"), "dp": r.get("depicts"),
         "h": round(r["heightCm"], 1) if r.get("heightCm") else None,
         "w": round(r["widthCm"], 1) if r.get("widthCm") else None,
         "wk": r.get("enwiki"), "p": r["period"], "ar": round(w / h, 4)}
    lib.append({k: v for k, v in o.items() if v not in (None, [], "")})
    shutil.copyfile(p, f"{OUT}/img/{r['id']}.jpg")
    shutil.copyfile(f"{REPO}/library/thumb/{r['id']}.jpg", f"{OUT}/thumb/{r['id']}.jpg")

# library order: by period, then date
order = ["Medieval and early Renaissance", "Renaissance", "Baroque and Golden Age", "Rococo and Enlightenment", "Romantic era", "Impressionist era and after"]
import re
def yr(o):
    m = re.search(r"\d{3,4}", o.get("d", "") or "")
    return int(m.group()) if m else 0
lib.sort(key=lambda o: (order.index(o["p"]), yr(o)))

by = {}
for o in lib:
    by.setdefault((o["t"], o.get("a")), o["id"])
    by.setdefault((o["t"], None), o["id"])

def ids(pairs):
    res = []
    for t, a in pairs:
        q = by.get((t, a)) or by.get((t, None))
        if q: res.append(q)
        else: print("starter miss:", t, a)
    return res

L, M, V, R, B, J, A = "Leonardo da Vinci", "John Everett Millais", "Vincent van Gogh", "Rembrandt", "Sandro Botticelli", "John William Waterhouse", "Artemisia Gentileschi"
starters = [
    {"title": "Masterpieces", "rooms": [
        {"name": "The Renaissance", "c": 0, "items": ids([("Mona Lisa", L), ("The Birth of Venus", B), ("Arnolfini Portrait", "Jan van Eyck"), ("The Garden of Earthly Delights", "Hieronymus Bosch"), ("The Ambassadors", "Hans Holbein the Younger"), ("The Hunters in the Snow", "Pieter Bruegel the Elder"), ("Venus of Urbino", "Titian")])},
        {"name": "The Golden Age", "c": 1, "items": ids([("Girl with a Pearl Earring", "Johannes Vermeer"), ("The Night Watch", R), ("Las Meninas", "Diego Velázquez"), ("The Milkmaid", "Johannes Vermeer"), ("Judith Slaying Holofernes", A)])},
        {"name": "Revolutions", "c": 2, "items": ids([("Liberty Leading the People", "Eugène Delacroix"), ("Wanderer above the Sea of Fog", "Caspar David Friedrich"), ("The Raft of the Medusa", "Théodore Géricault"), ("The Third of May 1808", "Francisco Goya"), ("Impression, Sunrise", "Claude Monet"), ("The Starry Night", V), ("The Kiss", "Gustav Klimt")])},
    ]},
    {"title": "The Pre-Raphaelites", "rooms": [
        {"name": "The Brotherhood", "c": 0, "items": ids([("Christ in the House of His Parents", M), ("Ophelia", M), ("The Light of the World", "William Holman Hunt"), ("The Blind Girl", M), ("The Last of England", "Ford Madox Brown")])},
        {"name": "Enchantresses", "c": 3, "items": ids([("Beata Beatrix", "Dante Gabriel Rossetti"), ("Proserpine", "Dante Gabriel Rossetti"), ("The Beguiling of Merlin", "Edward Burne-Jones"), ("The Lady of Shalott", J), ("Echo and Narcissus", J), ("Circe Offering the Cup to Ulysses", J), ("Hylas and the Nymphs", J), ("Flaming June", "Frederic Leighton")])},
    ]},
    {"title": "Women at the Easel", "rooms": [
        {"name": "Artemisia Gentileschi", "c": 0, "items": ids([("Judith Slaying Holofernes", A), ("Susanna and the Elders", A), ("Self-Portrait as the Allegory of Painting", A), ("Judith and Her Maidservant", A), ("Allegory of Inclination", A)])},
        {"name": "Those who followed", "c": 4, "items": ids([("Marie Antoinette and Her Children", "Élisabeth Louise Vigée Le Brun"), ("The Stolen Kiss", "Marguerite Gérard"), ("Beauty Revealed", "Sarah Goodridge"), ("The Horse Fair", "Rosa Bonheur"), ("The Child's Bath", "Mary Cassatt")])},
    ]},
    {"title": "Nights and Storms", "rooms": [
        {"name": "Storms", "c": 5, "items": ids([("The Storm on the Sea of Galilee", R), ("The Ninth Wave", "Ivan Aivazovsky"), ("The Slave Ship", "J. M. W. Turner"), ("Rain, Steam and Speed – The Great Western Railway", "J. M. W. Turner"), ("The Sea of Ice", "Caspar David Friedrich"), ("The Monk by the Sea", "Caspar David Friedrich")])},
        {"name": "Night", "c": 2, "items": ids([("The Starry Night", V), ("Café Terrace at Night", V), ("The Night Café", V), ("Moonlit Night on the Dnieper", "Arkhip Kuindzhi"), ("Nocturne in Black and Gold – The Falling Rocket", "James McNeill Whistler"), ("The Fighting Temeraire", "J. M. W. Turner")])},
    ]},
]
json.dump({"paintings": lib, "starters": starters}, open(OUT + "/library.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(len(lib), os.path.getsize(OUT + "/library.json") // 1024, "KB")
