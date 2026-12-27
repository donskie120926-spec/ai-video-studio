"""Signs, and the name MIA on the helmet, inside the Episode 4 pictures -> frames/final/."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f"{H}/../../01-hindi-ka-pa-rito-bababa/tools")
from finish_frames import paint, GOLD, K
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = f"{H}/../frames"; os.makedirs(f"{F}/final", exist_ok=True); E3 = f"{H}/../../03-sino-ang-magmamaneho/frames/final/e4.png"
S = {"f0": [], "f1": [([(262, 226), (458, 226), (458, 256), (262, 256)], dict(ink=(226, 184, 104))), ([(190, 1010), (530, 1010), (530, 1072), (190, 1072)], dict(ink=GOLD))],
     "f2": [([(206, 472), (280, 462), (282, 568), (205, 577)], dict(ink=(74, 46, 26)))],
     "f3": [([(500, 142), (678, 139), (672, 304), (499, 290)], dict(ink=(70, 52, 40)))],
     "f4": [([(290, 396), (538, 356), (536, 407), (290, 448)], dict(ink=(244, 200, 100)))]}
MIA = {"f0": (436, 748, 84, 22, .86), "f1": (158, 752, 64, -2, .80), "f2": (628, 528, 92, 10, .80)}      # centre, width, tilt, strength
def name(im, x, y, w, deg, a):       # white marker letters, a little arched and worn
    n = 900; t = Image.new("L", (n, 420), 0); d = ImageDraw.Draw(t); f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 300)
    for c, cx, r, dy in (("M", 190, 7, 14), ("I", 445, -1, 0), ("A", 690, -7, 14)):
        l = Image.new("L", t.size, 0); ImageDraw.Draw(l).text((cx, 210+dy), c, font=f, fill=255, anchor="mm"); t.paste(255, (0, 0), l.rotate(r, center=(cx, 210), resample=Image.BICUBIC))
    s = w*K/n; t = t.resize((int(n*s*2), int(420*s*2)), Image.LANCZOS).rotate(-deg, expand=True, resample=Image.BICUBIC); t = t.resize((t.width//2, t.height//2), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.8)).point(lambda v: int(v*a))
    im.paste((226, 224, 214), (int(x*K-t.width/2), int(y*K-t.height/2)), t); return im
if __name__ == "__main__":
    for n, signs in S.items():
        im = Image.open(E3 if n == "f0" else f"{F}/{n}_v1.png").convert("RGB")
        if n == "f2":                  # the scribbles on the notice board go away first
            q = [(x*K, y*K) for x, y in [(203, 477), (273, 467), (275, 568), (202, 576)]]; m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(q, fill=255); im.paste(im.filter(ImageFilter.GaussianBlur(26)), (0, 0), m.filter(ImageFilter.GaussianBlur(5)))
        for q, o in signs: im = paint(im, [(x*K, y*K) for x, y in q], "ink", **o)
        if n in MIA: im = name(im, *MIA[n])
        im.save(f"{F}/final/{n}.png")
