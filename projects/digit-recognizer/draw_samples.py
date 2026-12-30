"""Draw 20 test digits with code, in place of a person's handwriting. Run: python draw_samples.py"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from digits import HERE

# Each digit is one or more pen strokes. Points are (x, y) in a box from 0 to 1.
STYLE_A = {
    0: [[(.5, .05), (.2, .2), (.12, .5), (.22, .82), (.5, .95), (.8, .8), (.88, .5), (.78, .18), (.5, .05)]],
    1: [[(.5, .05), (.5, .95)]],
    2: [[(.15, .25), (.35, .06), (.7, .08), (.82, .3), (.6, .6), (.15, .94), (.88, .94)]],
    3: [[(.18, .12), (.55, .04), (.8, .22), (.68, .42), (.42, .48), (.75, .58), (.85, .78), (.55, .96), (.15, .86)]],
    4: [[(.62, .05), (.12, .62), (.9, .62)], [(.66, .35), (.66, .96)]],
    5: [[(.82, .06), (.28, .06), (.22, .45), (.6, .42), (.85, .65), (.65, .93), (.18, .9)]],
    6: [[(.7, .05), (.35, .3), (.16, .65), (.32, .94), (.68, .92), (.82, .7), (.6, .52), (.22, .64)]],
    7: [[(.12, .07), (.88, .07), (.42, .96)]],
    8: [[(.72, .16), (.45, .05), (.24, .22), (.5, .46), (.8, .72), (.52, .95), (.2, .75), (.5, .46), (.76, .24), (.72, .16)]],
    9: [[(.78, .28), (.5, .06), (.2, .26), (.42, .5), (.76, .34), (.76, .6), (.62, .96)]],
}
STYLE_B = {
    0: [[(.62, .04), (.3, .3), (.2, .72), (.4, .96), (.7, .7), (.8, .3), (.62, .04), (.4, .12)]],
    1: [[(.22, .3), (.55, .05), (.5, .95)], [(.2, .95), (.82, .95)]],
    2: [[(.2, .2), (.5, .04), (.78, .25), (.5, .65), (.2, .88), (.36, .78), (.6, .95), (.92, .85)]],
    3: [[(.15, .06), (.82, .06), (.45, .4), (.82, .62), (.62, .93), (.15, .9)]],
    4: [[(.2, .08), (.16, .52), (.82, .5)], [(.8, .05), (.7, .96)]],
    5: [[(.3, .08), (.24, .45), (.6, .44), (.78, .68), (.55, .94), (.15, .9)], [(.3, .08), (.9, .04)]],
    6: [[(.45, .03), (.2, .5), (.25, .9), (.6, .96), (.75, .72), (.5, .58), (.22, .72)]],
    7: [[(.1, .15), (.15, .06), (.85, .06), (.5, .5), (.35, .96)], [(.28, .5), (.76, .46)]],
    8: [[(.5, .48), (.22, .28), (.48, .04), (.74, .24), (.5, .48), (.2, .74), (.5, .96), (.82, .74), (.5, .48)]],
    9: [[(.76, .12), (.4, .06), (.2, .3), (.45, .48), (.76, .12), (.72, .96)]],
}


def smooth(points):
    """Round the corners of a stroke a little."""
    points = np.array(points)
    for _ in range(2):
        a, b = points[:-1], points[1:]
        middle = np.stack([0.8 * a + 0.2 * b, 0.2 * a + 0.8 * b], axis=1).reshape(-1, 2)
        points = np.concatenate([points[:1], middle, points[-1:]])
    return points


rng = np.random.default_rng(7)
folder = HERE / "my_digits"
folder.mkdir(exist_ok=True)
for name, style in (("a", STYLE_A), ("b", STYLE_B)):
    for digit, strokes in style.items():
        # Paper that is a little darker on one side, as in a photo.
        light = np.linspace(225, 200, 480)[None, :] + rng.normal(0, 3, (480, 480))
        photo = Image.fromarray(light.clip(0, 255).astype(np.uint8)).convert("RGB")
        pen = ImageDraw.Draw(photo)
        size = rng.uniform(150, 260)
        corner = rng.uniform(60, 470 - size, 2)
        width = int(rng.integers(7, 13))
        for stroke in strokes:
            line = [tuple(corner + p * [size * 0.75, size] + rng.normal(0, 1, 2)) for p in smooth(stroke)]
            pen.line(line, fill=(40, 45, 110), width=width, joint="curve")
        photo.filter(ImageFilter.GaussianBlur(1)).save(folder / f"{digit}_{name}.png")
