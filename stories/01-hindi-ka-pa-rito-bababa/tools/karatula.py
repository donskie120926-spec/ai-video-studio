"""Paint the "Animadong Pinoy Tales" signboard into a scene.
paint(img, quad, mode, light) : quad = TL,TR,BR,BL in image pixels.
mode "board" = painted jeepney board; "ink" = letters only, onto a blank surface."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, sys
TEXT = "Animadong Pinoy Tales"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

def texture(w, h, mode, ink=(60, 34, 24)):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if mode == "board":
        d.rounded_rectangle((0, 0, w-1, h-1), h*0.10, fill=(38, 20, 18, 255))
        d.rounded_rectangle((h*.04, h*.04, w-h*.04, h-h*.04), h*0.08, fill=(142, 34, 30, 255))
        d.rounded_rectangle((h*.11, h*.11, w-h*.11, h-h*.11), h*0.06, outline=(232, 184, 74, 255), width=max(2, int(h*.028)))
    lines = [TEXT] if w/h > 3.4 else ["Animadong", "Pinoy Tales"]
    size = h
    while True:
        f = ImageFont.truetype(FONT, size)
        if max(d.textlength(t, font=f) for t in lines) < w*.86 and size*1.12*len(lines) < h*.80: break
        size -= 2
    lh = size*1.12; y = h/2-lh*(len(lines)-1)/2
    for t in lines:
        if mode == "board":
            d.text((w/2+size*.05, y+size*.06), t, font=f, fill=(40, 10, 10, 255), anchor="mm")
            d.text((w/2, y), t, font=f, fill=(250, 214, 110, 255), anchor="mm", stroke_width=max(1, size//40), stroke_fill=(90, 30, 16, 255))
        else:
            d.text((w/2, y), t, font=f, fill=ink+(225,), anchor="mm")
        y += lh
    return im

def paint(img, quad, mode="board", light=1.0, tint=(1, 1, 1), ink=(60, 34, 24)):
    q = np.array(quad, float)
    wpx = (np.linalg.norm(q[1]-q[0])+np.linalg.norm(q[2]-q[3]))/2
    hpx = (np.linalg.norm(q[3]-q[0])+np.linalg.norm(q[2]-q[1]))/2
    w, h = int(wpx*2), int(hpx*2)
    src = np.array([(0, 0), (w, 0), (w, h), (0, h)], float)
    A, b = [], []
    for (x, y), (u, v) in zip(q, src):
        A += [[x, y, 1, 0, 0, 0, -u*x, -u*y], [0, 0, 0, x, y, 1, -v*x, -v*y]]; b += [u, v]
    c = np.linalg.solve(np.array(A), np.array(b))
    lay = np.asarray(texture(w, h, mode, ink).filter(ImageFilter.GaussianBlur(1.1)).transform(img.size, Image.PERSPECTIVE, tuple(c), Image.BICUBIC)).astype(float)
    base = np.asarray(img.convert("RGB")).astype(float)
    a = lay[..., 3:]/255; col = lay[..., :3]
    if mode == "board":  # take the painted light and grain of the surface it hangs on
        L = np.asarray(img.convert("L").filter(ImageFilter.GaussianBlur(img.width*.03))).astype(float)
        m = a[..., 0] > .5; L = L/max(1, L[m].mean())
        rng = np.random.default_rng(4)
        g = Image.fromarray((rng.random((img.height//3, img.width//3))*255).astype("uint8")).resize(img.size, Image.BICUBIC)
        g = 1+(np.asarray(g).astype(float)/255-.5)*.16
        col = col*light*np.clip(L, .6, 1.5)[..., None]*g[..., None]*np.array(tint)
    return Image.fromarray(np.clip(base*(1-a)+col*a, 0, 255).astype("uint8"))
