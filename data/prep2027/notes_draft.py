"""DRAFT notes for works that enter the library on or after 1 Jan 2027.
Not in src/notes/ and not merged: the library has no image or entry for these yet.
Spot x, y, r are PROVISIONAL guesses from the published descriptions; the image has not been
seen. On the day: add the image, run scripts/batch/ov.py, fix the circles, then copy into a
batch file (see docs/painting-batch-process.md). Ids are Wikidata Q-ids.
"""
N = {}
def sp(x, y, r, t, d): return (x, y, r, t, d)

N['Q16738840'] = dict(  # Jean Metzinger, Au Vélodrome (1912), Peggy Guggenheim Collection; enwiki "Au Vélodrome"
    src=[["Au Vélodrome (Wikipedia)", "https://en.wikipedia.org/wiki/Au_V%C3%A9lodrome"]],
    about="""A racing cyclist fills the canvas, his body so transparent that the crowd in the stands shows through his head, neck and arm. Jean Metzinger painted him in 1912 as the Paris–Roubaix race came to its finish, and the rider is usually identified as the winner that year, Charles Crupelandt. It is generally regarded as the first modernist painting of a named sporting event and its champion, combining Cubist structure with Futurist speed.

The picture stayed in Metzinger's studio until it was sent to New York and shown at the Carroll Galleries in 1915. The collector John Quinn bought it in 1916, and at his estate sale in 1927 it sold for only seventy dollars. Peggy Guggenheim acquired it from the dealer J. B. Neumann in 1945.""",
    spots=[
        sp(.5,.35,.2,"A transparent racer","The rider's head and arm are rendered almost see-through, so the spectators behind show through. Metzinger used transparency to merge near and far, a Cubist device that also suggests the blur of a body in fast motion."),
        sp(.22,.7,.14,"Handlebars in two positions","The handlebars and frame appear twice, superimposed. They record consecutive instants, as if one photograph had been subtracted from the next, so that the road shows through where the bicycle was a moment earlier."),
        sp(.7,.2,.2,"The mosaic crowd","The audience is built from small mosaic-like cubes, recalling the divisionist technique Metzinger had used a few years earlier, when critics first compared his strokes to little tiles."),
        sp(.3,.85,.12,"Sand and collage","The surface combines oil with sand and collaged paper, giving the canvas a granular texture. The materials tie the picture to the experiments of Picasso and Braque, though Metzinger's subject is distinctly modern: sport and speed."),
        sp(.18,.5,.12,"The Hell of the North","The cyclist's race is Paris–Roubaix, nicknamed the Hell of the North for its punishing cobbled roads. Painting the finish gave Metzinger a way to show time and movement, his idea of a fourth dimension in art."),
    ])

N['Q6508028'] = dict(  # Jean Metzinger, Le goûter / Tea Time (1911), Philadelphia Museum of Art; enwiki "Tea Time (Metzinger)"
    src=[["Tea Time (Metzinger) (Wikipedia)", "https://en.wikipedia.org/wiki/Tea_Time_(Metzinger)"]],
    about="""A half-draped woman lifts a spoon from her cup of tea, her face broken into facets and seen at once from the front and in profile. Jean Metzinger painted Le Goûter in 1911 and showed it that autumn at the Salon d'Automne in Paris. It is smaller and calmer than the radical Cubism of Picasso and Braque, and its sitter is built from simple cones, cubes and spheres in muted colours.

The critic Louis Vauxcelles mocked it as the Mona Lisa with a spoon, and André Salmon repeated the joke more kindly as the Mona Lisa of Cubism. It was reproduced in Du Cubisme in 1912 and later joined the Arensberg Collection in Philadelphia.""",
    spots=[
        sp(.45,.2,.14,"A face in facets","The head is divided into geometric planes and seen both frontally and in profile. This is Metzinger's idea of multiple viewpoints: the painter moves around the sitter, and the picture gathers several moments into one image."),
        sp(.55,.5,.1,"The teaspoon","The raised spoon gave the painting its nickname. Critics who ridiculed it as the Mona Lisa with a spoon helped make it one of the best known Cubist pictures in Paris, more famous in 1911 than Picasso's work."),
        sp(.55,.82,.13,"Cup seen from two sides","The cup is shown from above and from the side at once, as though the artist had walked round it. This deliberate shift of viewpoint is the clearest sign of the Cubist method in an otherwise quiet scene."),
        sp(.2,.25,.13,"A vase in the background","A vase stands on a shelf in the upper left, while a square shape behind the sitter echoes the stretcher. Metzinger kept the picture nearly square so the figure and the frame would work as one geometry."),
        sp(.5,.62,.2,"Divisionist touch","The brushwork recalls Metzinger's divisionist years around 1903 to 1907, when critics described his small mosaic-like strokes as cubes. The mosaic habit carried over into the faceted forms of his Cubist work."),
    ])
