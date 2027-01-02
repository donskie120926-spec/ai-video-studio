"""Cover pictures (1080x1920) for the episodes. Text stays in the middle zone that every app shows."""
import os, sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); W, HH = 1080, 1920
F = lambda n: ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", n)
sys.path.insert(0, f"{H}/../01-hindi-ka-pa-rito-bababa/tools")
from plastic import Sheet
from curtains import SHEETS
def hung(path):                         # the picture with the clear plastic let down, kept off the people by colour
    im = cv2.imread(path).astype(np.float32); d = cv2.GaussianBlur(im, (0, 0), 1.2); sc = type("S", (), dict(W=im.shape[1], H=im.shape[0], mode="", glass=np.clip((d[..., :1]-d[..., 2:]-12)/8, 0, 1)))
    for i, q in enumerate(SHEETS.get(os.path.basename(path)[:-4], ())): im = Sheet(sc, *q, seed=i+1)(im, 1.)
    return Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)[..., ::-1])
def make(src, out, ep, lines, crop, top=1200, wide=900, plain=None):   # plain = the same picture without signs, used behind the text
    im = hung(f"{H}/../{src}"); p = Image.open(f"{H}/../{plain}").convert("RGB") if plain else im; im.paste(p.crop((0, im.height*3//4, im.width, im.height)), (0, im.height*3//4)); x, y, w = crop; h = w*HH/W; k = im.width/720; im = im.crop([round(v*k) for v in (x, y, x+w, y+h)]).resize((W, HH), Image.LANCZOS)
    sh = Image.new("L", (1, HH)); [sh.putpixel((0, j), int(215*max(0, min(1, (j-top+190)/280)))) for j in range(HH)]; im = Image.composite(Image.new("RGB", im.size, (8, 10, 20)), im, sh.resize(im.size))
    lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay); yy = top
    for t, c in lines:
        n = 190
        while d.textlength(t, font=F(n)) > wide: n -= 2
        d.text((W/2, yy), t, font=F(n), anchor="mt", fill=c, stroke_width=10, stroke_fill=(10, 10, 18)); yy += int(n*.73)+44
    f = F(50); t = f"EPISODE {ep}"; q = d.textlength(t, font=f); d.rounded_rectangle((W/2-q/2-34, top-120, W/2+q/2+34, top-36), 18, fill=(178, 34, 30), outline=(240, 196, 92), width=4); d.text((W/2, top-78), t, font=f, anchor="mm", fill=(255, 226, 140))
    g = lay.getchannel("A").filter(ImageFilter.GaussianBlur(16)); im.paste((0, 0, 0), mask=g.point(lambda v: int(v*.7))); im.paste(lay, mask=lay); im.save(f"{H}/{out}", quality=93); print(out, yy)
Y, WH = (255, 205, 60), (255, 255, 255)
make("01-hindi-ka-pa-rito-bababa/frames/final/c1b.png", "ep1_thumbnail.jpg", 1, [("10 TAON NANG", WH), ("PATAY", Y), ("ANG DRAYBER", WH)], (0, 0, 716))
make("02-sino-ang-nagbayad/frames/final/d1.png", "ep2_thumbnail.jpg", 2, [("SINO ANG", WH), ("NAGBAYAD?", Y)], (8, 88, 666), 1416, 800)
make("03-sino-ang-magmamaneho/frames/final/e1.png", "ep3_thumbnail.jpg", 3, [("SINO ANG", WH), ("MAGMAMANEHO?", Y)], (30, 137, 640), 1370, 940, "03-sino-ang-magmamaneho/frames/e1_v2.png")
make("04-sino-ang-kasama-ko/frames/final/f0.png", "ep4_thumbnail.jpg", 4, [("SINO ANG", WH), ("KASAMA KO?", Y)], (70, 150, 610), 1370, 940)
make("05-ang-unang-pasahero/frames/final/g1.png", "ep5_thumbnail.jpg", 5, [("SINO ANG", WH), ("BATANG ITO?", Y)], (25, 90, 666), 1370, 940, "05-ang-unang-pasahero/frames/g1_v2.png")
