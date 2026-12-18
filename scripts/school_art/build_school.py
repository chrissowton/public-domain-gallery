"""Build the sample school gallery: draws the 48 pupil pictures and writes app/school.json.

    python3 scripts/school_art/build_school.py            # all 48 pictures + school.json
    python3 scripts/school_art/build_school.py --json     # only school.json (no drawing)
    python3 scripts/school_art/build_school.py 3 17 30    # redraw just those pictures (by number 1-48)

Everything is invented: the school, the pupils, the teachers and every picture (drawn by code, see kidart.py).
The pictures live in app/school/img and app/school/th and in app/school.json. They are NOT in app/library.json,
so they never reach the painting library, search, tags, artist pages or the sitemap (see docs/school-gallery.md).
"""
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))

import scenes2  # noqa: E402
import scenes6  # noqa: E402
from kidart import Canvas  # noqa: E402

SCHOOL = "Thistledown Lane Primary School"
MEDIA = {"crayon": "Wax crayon", "felt": "Felt-tip pen", "paint": "Poster paint", "collage": "Collage, coloured paper and glue",
         "pencil": "Pencil crayon", "pastel": "Chalk pastel", "wash": "Watercolour and pen"}

# (scene, title, pupil, medium, orientation, paper, size, what the pupil says)
Y2 = [
    ("my_family", "My Family", "Ella", "crayon", "L", "white", "A3", "That is my mum and my dad and me and my brother Ted. We are holding hands because we are a family."),
    ("my_mummy", "My Mum", "Amara", "felt", "P", "white", "A3", "My mum is the best at hugs. I drew hearts all round her because I love her."),
    ("dad_beach", "Me and Dad at the Beach", "Joshua", "crayon", "L", "white", "A3", "We made a sandcastle with a flag on top. Dad has a beard and the sea was very cold."),
    ("my_grandad", "My Grandad", "Harvey", "felt", "P", "white", "A3", "Grandad is seventy-four. He wears his blue hat and he walks with a stick."),
    ("baby_brother", "My Baby Brother", "Priya", "crayon", "L", "white", "A3", "He cries a lot but I still like him. This is me pushing his pram."),
    ("best_friend", "Me and My Best Friend", "Mia", "paint", "L", "white", "A3", "Zara is my best friend. We hold hands every playtime and we have hearts on our hair."),
    ("swing", "Me on the Swing", "Tobias", "felt", "L", "white", "A3", "I go really high on the swing. The red bits are my shoes."),
    ("nana_birthday", "Happy Birthday Nana", "Freya", "crayon", "L", "white", "A3", "It was Nana's birthday and she had a big pink cake. We had balloons and flags."),
    ("family_picnic", "Our Picnic", "Kofi", "paint", "L", "white", "A3", "We had a picnic in the park and the sun came out. I painted the sandwiches and an apple."),
    ("big_sister", "My Big Sister", "Ruby", "collage", "P", "white", "A3", "I made my sister Zainab out of paper. Her hair is dark red and her dress is orange."),
    ("me_and_dog", "Me and Rex", "Noah", "pencil", "L", "white", "A4", "Rex pulls on his lead. He has brown spots and floppy ears."),
    ("holiday_plane", "Going on Holiday", "Layla", "crayon", "L", "white", "A3", "We went on an aeroplane to Spain. I sat by the window and saw the clouds."),
    ("my_house", "My House", "Oliver", "felt", "L", "white", "A3", "My house is number twelve. We have a blue door and a big apple tree."),
    ("our_street", "Our Street", "Chloe", "crayon", "L", "white", "A3", "These are all the houses on our street. The green car belongs to next door."),
    ("cat_biscuit", "My Cat Biscuit", "Ava", "felt", "L", "white", "A4", "Biscuit is orange and she sleeps all day. She has stripes on her back."),
    ("big_fish", "The Big Fish", "Ibrahim", "paint", "L", "white", "A3", "I saw a big fish at the aquarium. I painted the sea very blue."),
    ("rex_dog", "Max the Dog", "Lucas", "crayon", "L", "white", "A3", "Max lives in a red kennel. He is my nan's dog and he likes sausages."),
    ("zoo", "At the Zoo", "Sophia", "crayon", "L", "white", "A3", "The giraffe is the tallest, then the lion, then the elephant who is grey."),
    ("rainbow_house", "My Rainbow House", "Isla", "crayon", "L", "white", "A3", "If I lived in a rainbow house every wall would be a different colour."),
    ("garden_rabbit", "The Rabbit in Our Garden", "Henry", "pencil", "L", "white", "A4", "A rabbit comes into our garden and eats the carrots. I drew it in pencil crayon."),
    ("butterfly_garden", "Butterfly Garden", "Esme", "collage", "L", "white", "A3", "I cut out all the shapes myself and stuck them down with glue."),
    ("snail_race", "The Snail Race", "Jacob", "paint", "L", "white", "A3", "The orange snail is winning. Snails are slow so the race takes all day."),
    ("dinosaur", "Dinosaur!", "Archie", "felt", "L", "white", "A3", "It is a T-rex and it has sharp teeth. ROAR!"),
    ("birds_tree", "Birds in My Tree", "Rosie", "crayon", "L", "white", "A3", "The birds have a nest with three blue eggs in it."),
]
Y6 = [
    ("self_portrait", "Self-Portrait", "Imani", "pencil", "P", "white", "A3", "I looked in the mirror and measured my face with my pencil. The hardest part was making both eyes match."),
    ("my_grandma", "My Grandma", "Callum", "pastel", "P", "white", "A3", "I drew Grandma's glasses first because they make her look like her. I used the side of the pastel for the background."),
    ("best_friends", "Best Friends", "Sienna", "paint", "L", "white", "A3", "I painted me and my best friend side by side. We mixed the skin colours ourselves instead of using one from the pot."),
    ("goalscorer", "Goal!", "Mason", "felt", "L", "white", "A3", "I drew the moment just after the kick so you can see the keeper stretching. I wanted it to feel fast."),
    ("ballet", "Ballet", "Poppy", "wash", "P", "white", "A3", "Ballet is my favourite thing. I drew the pose in pencil first and the dress last."),
    ("family_dinner", "Sunday Lunch", "Amir", "felt", "L", "white", "A3", "Everyone is at the table. I gave each person a different expression."),
    ("relay", "Sports Day", "Jasmine", "paint", "L", "white", "A3", "The red track is long, so I used white lines to show the lanes. The baton is gold."),
    ("our_teacher", "Our Teacher", "Ethan", "pencil", "P", "white", "A3", "I drew our teacher at the whiteboard. I did his beard with lots of tiny lines."),
    ("playground", "Playtime", "Evie", "felt", "L", "white", "A3", "There is always a game going on in our playground: hopscotch, skipping and football."),
    ("school_band", "Our School Band", "Rohan", "felt", "L", "white", "A3", "I play drums in the school band, so I drew the kit in the middle."),
    ("skateboard", "Kickflip!", "Dev", "pencil", "L", "white", "A3", "I drew the buildings first so the skater would look really high up."),
    ("swimming", "Swimming Lesson", "Nia", "wash", "L", "white", "A3", "Water was hard to draw. I used lots of light blue lines for the lanes."),
    ("seaside", "Seaside", "Harriet", "paint", "L", "white", "A3", "The lighthouse is on a rock. I used white paint for the waves with a nearly dry brush."),
    ("autumn_woods", "Autumn Walk", "Finn", "pastel", "L", "white", "A3", "I used the side of the chalk to make the leaves. The path gets narrower to look far away."),
    ("city_night", "City at Night", "Anaya", "pastel", "P", "black", "A3", "Black paper makes the windows glow. I added the reflections in the river last."),
    ("horse_field", "My Favourite Horse", "Grace", "pencil", "L", "white", "A3", "I love horses but they are hard to draw. The legs took four goes."),
    ("sunflowers", "Sunflowers", "Leon", "paint", "P", "white", "A3", "We looked at a famous painting of sunflowers and then made our own. Mine is in bright poster paint."),
    ("volcano", "Mount Vesuvius", "Jayden", "paint", "L", "white", "A3", "We learned about volcanoes in history. I painted the sky red so it feels hot."),
    ("our_village", "Our Village", "Bethany", "wash", "L", "white", "A3", "This is the village near my school. I put the church in the middle because it is the tallest building."),
    ("bonfire_night", "Bonfire Night", "Tariq", "pastel", "L", "black", "A3", "I used chalk on black paper so the fireworks would glow."),
    ("balloons", "Up, Up and Away", "Matilda", "felt", "P", "white", "A3", "Each balloon has a different pattern. I made the hills with felt-tip lines going in different directions."),
    ("under_sea", "Under the Sea", "Kai", "collage", "L", "white", "A3", "Everything is cut from coloured paper. I layered the waves so the fish look like they are swimming through them."),
    ("windmill", "The Windmill", "Alfie", "paint", "L", "white", "A3", "I painted the sky in stripes from dark to light, like a sunset."),
    ("rainy_day", "Rainy Day", "Zara", "wash", "P", "white", "A3", "I painted the sky and the buildings with lots of water so they look wet."),
]

ROOMS = [
    dict(name="Me and My Family", yg="Year 2", items=Y2[:12], c=0,
         intro="In the autumn term, Year 2 were asked to draw the people who matter most to them. The results are bold, funny and full of feeling: mums with enormous smiles, dads taller than the house, a baby in a pram, a grandad with his stick. Notice how size shows importance, and how names are written beside the people they belong to. Most of these are in wax crayon and felt tip, with a few in paint and collage."),
    dict(name="Houses, Pets and Animals", yg="Year 2", items=Y2[12:], c=1,
         intro="Next, Year 2 turned to the places and creatures they know best. Houses have a door, a few windows and smoke curling from the chimney, and the cat is always bigger than the sofa. A dinosaur has arrived uninvited and a rainbow has moved in next door. Look for the strips of blue sky and green grass along the edges of the paper. They are a Year 2 habit, and a very good one."),
    dict(name="People and Portraits", yg="Year 6", items=Y6[:12], c=2,
         intro="By Year 6 the pupils look harder before they draw. These portraits and figures were sketched in pencil first, then built up with pencil crayon, paint and pastel. Faces now have eyes with highlights and a shadowed cheek, and bodies lean into a kick or rise into a leap. Some proportions are still bravely their own. Each picture shows a young artist learning to see, then trusting what they have seen."),
    dict(name="Places and Nature", yg="Year 6", items=Y6[12:], c=3,
         intro="The older pupils take on whole places: a lighthouse in a bright sea, an avenue of autumn trees, a city after dark, a volcano in mid-eruption. Look at how they build distance, with overlapping hills, smaller trees behind larger ones and a horizon line, and at how colour carries the mood, from the warm bands of a sunset to fireworks glowing on black paper. These are confident pictures by pupils who know what they want to say."),
]

BOARDS = dict(
    name="Thistledown Lane Primary School\nPupil Art Show\nYear 2 and Year 6, autumn term\n\u201cLook closely. Make boldly.\u201d\n\nThistledown Lane is an imaginary school with imaginary pupils. Every picture in this gallery was made for this sample.",
    welcome="Welcome to our art show\n\nWe are proud of every picture on these walls. Art at Thistledown Lane is not about getting it right. It is about looking carefully, trying something and finishing a picture you are happy to show. Year 2 and Year 6 each have two rooms, so you can see how drawing grows between the ages of six and eleven. Take your time, step up close and read the labels: each one names the artist, their year group and the materials they used.\n\nMrs Harlow, Headteacher",
    art="Our art programme\n\nEvery class has an art lesson each week and a longer project each term. Pupils work in crayon, felt tip, pencil crayon, paint, pastel and collage, and keep a sketchbook from their first term in Year 1. In the autumn, Year 2 draw the people and places they love and Year 6 study portraits and landscapes. Work goes up on the corridor walls through the year, and once a year it is hung here for families.\n\nArt lead: Mr Bhatt",
)

GALLERY = dict(
    title=SCHOOL, cat="Schools", strap="A pupil art show, hung like a museum",
    blurb="Four rooms of pupil art from an imaginary primary school: Year 2 drawings of families, houses and animals, then Year 6 portraits, figures and places, in crayon, felt tip, pencil crayon, paint, pastel and collage. It shows what a school's own gallery could look like.",
    accent="#d98e1f", style="scandinavian", hang="centre",
)


def a_size(size, orient):
    short, long_ = (21.0, 29.7) if size == "A4" else (29.7, 42.0)
    return (long_, short) if orient == "P" else (short, long_)  # (height, width) in cm


def all_pictures():
    out = []
    n = 0
    for yg, lst in (("Year 2", Y2), ("Year 6", Y6)):
        for i, (scene, title, pupil, med, orient, paper, size, say) in enumerate(lst):
            n += 1
            pid = f"SCH-{'Y2' if yg == 'Year 2' else 'Y6'}-{i + 1:02d}"
            out.append(dict(n=n, id=pid, scene=scene, title=title, pupil=pupil, yg=yg, med=med, orient=orient, paper=paper, size=size, say=say))
    return out


def draw(p, out_dir):
    from PIL import Image
    W, H = (1400, 990) if p["orient"] == "L" else (990, 1400)
    r = random.Random(p["id"])
    y2 = p["yg"] == "Year 2"
    med = p["med"]
    lmed = med if med in ("pencil", "pastel", "crayon") else ("paint" if (med == "paint" and y2) else "felt")
    paper = {"white": "white", "black": (30, 30, 36)}.get(p["paper"], p["paper"])
    cv = Canvas(W, H, seed=r.randrange(10 ** 6), paper=paper, fmed=med, lmed=lmed, wob=r.uniform(1.25, 1.8) if y2 else r.uniform(.55, .85), tooth=r.uniform(.85, 1.1))
    cv.ws = r.uniform(.88, 1.25) if y2 else r.uniform(.9, 1.1)
    fn = getattr(scenes2 if y2 else scenes6, p["scene"])
    fn(cv)
    if y2 and p["scene"] not in ("best_friend", "my_family"):
        cv.text(f"{p['pupil'].upper()} Y2", W - 330, H - 52, 32, "black", med="pencil", w=5)
    im = cv.finish()
    big = im.copy()
    big.thumbnail((1400, 1400))
    big.save(os.path.join(out_dir, "img", p["id"] + ".jpg"), quality=84, optimize=True, progressive=True)
    th = im.copy()
    th.thumbnail((300, 300), Image.LANCZOS)
    th.save(os.path.join(out_dir, "th", p["id"] + ".webp"), "WEBP", quality=70, method=4)
    return W / H


def build_json(pics):
    recs = []
    for p in pics:
        h, w = a_size(p["size"], p["orient"])
        W, H = (1400, 990) if p["orient"] == "L" else (990, 1400)
        recs.append(dict(id=p["id"], t=p["title"], a=f"{p['pupil']}, {p['yg']}", md=[MEDIA[p["med"]] + (" on black paper" if p["paper"] == "black" else "")],
                         lb=MEDIA[p["med"]], h=h, w=w, ar=round(W / H, 4), c=[SCHOOL], yg=p["yg"], say=p["say"],
                         img=f"school/img/{p['id']}.jpg", th=f"school/th/{p['id']}.webp", sch=1, hs=1.3 if p['size'] == 'A4' else 1.6))
    by = {r["id"]: r for r in recs}
    rooms = []
    for k, rm in enumerate(ROOMS):
        yg = rm["yg"]
        ids = [p["id"] for p in pics if p["yg"] == yg and p["title"] in [x[1] for x in rm["items"]]]
        tb = [dict(t=rm["intro"], wl="R", u=1.0, y=1.55, w=1.3, h=1.5)]
        if k == 0:  # the school's own boards form a small lobby at the entrance end of the first room
            tb.append(dict(t=BOARDS["welcome"], wl="R", u=2.5, y=1.55, w=1.4, h=1.6))
            tb.append(dict(t=BOARDS["name"], wl="L", u=1.0, y=1.55, w=1.3, h=1.5))
            tb.append(dict(t=BOARDS["art"], wl="L", u=2.5, y=1.55, w=1.4, h=1.6))
        rooms.append(dict(name=rm["name"], c=rm["c"], items=ids, intro=rm["intro"], tb=tb, mt=True, fr="oak"))
    g = dict(GALLERY)
    g["rooms"] = rooms
    g["school"] = True
    return dict(v=1, note="Invented school, invented pupils, pictures drawn by code. See docs/school-gallery.md.", school=SCHOOL, paintings=recs, gallery=g)


def main():
    args = sys.argv[1:]
    pics = all_pictures()
    out_dir = os.path.join(ROOT, "app", "school")
    os.makedirs(os.path.join(out_dir, "img"), exist_ok=True)
    os.makedirs(os.path.join(out_dir, "th"), exist_ok=True)
    if "--json" not in args:
        pick = {int(a) for a in args if a.isdigit()}
        for p in pics:
            if pick and p["n"] not in pick:
                continue
            draw(p, out_dir)
            print("drew", p["n"], p["id"], p["title"], flush=True)
    data = build_json(pics)
    with open(os.path.join(ROOT, "app", "school.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    print("wrote app/school.json:", len(data["paintings"]), "pictures,", len(data["gallery"]["rooms"]), "rooms")


if __name__ == "__main__":
    main()
