"""Small paint fixes plus the "Animadong Pinoy Tales" sign -> frames/final/. Coordinates are on a 720 px wide preview."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from karatula import paint
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
from concurrent.futures import ProcessPoolExecutor
F = os.path.join(os.path.dirname(__file__), "..", "frames"); K = 1536/720
GOLD = (196, 150, 72)
arr = lambda im: np.asarray(im.convert("RGB")).astype(float)
img = lambda a: Image.fromarray(np.clip(a, 0, 255).astype("uint8"))
def mask(size, poly, blur):
    m = Image.new("L", size, 0); ImageDraw.Draw(m).polygon([(x*K, y*K) for x, y in poly], fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(blur))).astype(float)[..., None]/255
def rect(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

def hand_tone(im):      # Mia's hand was paler than her face
    a = arr(im); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    w = np.clip((r-g)/(r+1)*8-.7, 0, 1)*np.clip(1.9-(g-b)/(r+1)*9, 0, 1)*np.clip((r-70)/40, 0, 1)
    w = np.asarray(Image.fromarray((w*255).astype("uint8")).filter(ImageFilter.GaussianBlur(3))).astype(float)[..., None]/255
    w = w*mask(im.size, [(170, 635), (420, 630), (590, 790), (500, 930), (170, 720)], 6)
    return img(a*(1-w)+a*np.array([.93, .83, .72])*w)
def one_bag(im):        # Lola carries one bag, not two
    a = arr(im); s = int(26*K)
    return img(a*(1-(m := mask(im.size, [(273, 512), (296, 512), (294, 552), (296, 588), (273, 588)], 2.2)))+np.roll(a, s, 1)*m)
def brown_eyes(im):     # Tatay's irises came out red
    a = arr(im); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    w = (np.clip((r-g)/(r+1)*4-1.2, 0, 1)*np.clip(1.5-(g-b)/(r+1)*8, 0, 1))[..., None]
    w = w*np.clip(mask(im.size, rect(268, 488, 336, 520), 3)+mask(im.size, rect(410, 486, 492, 520), 3), 0, 1)
    lum = (a@np.array([.3, .59, .11]))[..., None]
    return img(a*(1-w)+lum*np.array([1.45, .92, .66])*w)
def glow(im):           # the light of the paid fare swallows the coin already in his palm
    a = arr(im); y, x = np.mgrid[0:im.height, 0:im.width]
    d = np.hypot((x-424*K)/(30*K), (y-779*K)/(17*K)); w = np.clip(1.25-d, 0, 1)[..., None]**1.1
    return img(a+(255-a)*np.array([1, .98, .92])*w*.97)

def red_seat(im):       # the front backrest beside Tatay matches the red two-passenger bench of the other scenes
    a = arr(im); lum = (a@np.array([.3, .59, .11]))[..., None]/255
    m = mask(im.size, [(462, 842), (468, 760), (482, 708), (496, 695), (520, 692), (722, 703), (722, 868), (600, 852)], 2.2)
    w = m*np.clip((.5-lum)/.12, 0, 1); y = np.clip(lum*1.55+.012, 0, 1)*np.array([255, 92, 84])
    return img(a*(1-w)+y*w)

def one_pane(im):       # exterior jeep: no post in the small front windshield
    import cv2
    a = np.asarray(im.convert("RGB")).copy(); m = np.zeros(a.shape[:2], np.uint8)
    cv2.fillPoly(m, [np.array([(x*K, y*K) for x, y in [(271.6, 644.8), (277.4, 643.6), (269.2, 681.2), (263.2, 682)]], np.int32)], 255)
    return Image.fromarray(cv2.inpaint(a, m, 5, cv2.INPAINT_TELEA))

def red_bench(im):      # the green seat back takes the dark red of the other scenes
    a = arr(im); lum = (a@np.array([.3, .59, .11]))[..., None]/255
    w = mask(im.size, [(398, 850), (408, 824), (430, 811), (470, 806), (640, 814), (690, 830), (693, 862), (650, 1040), (636, 1068), (610, 1074), (392, 1060)], 2)
    return img(a*(1-w)+np.clip(lum*1.15, 0, 1)*np.array([214, 78, 68])*w)

S = {  # source, fix, sign quad, mode, options
 "c1a": ("c1a_v2", hand_tone, [(105, 189), (420, 173), (420, 229), (105, 240)], "board", dict(light=.78)),
 "c1b": ("c1b_v4", None, [(150, 16), (510, 10), (510, 56), (150, 62)], "ink", dict(ink=GOLD)),
 "c2a": ("c2a_v4", red_bench, [(388, 151), (556, 158), (556, 188), (388, 183)], "board", dict(light=.8)),
 "c2b": ("c2b_v1", one_bag, [(170, 990), (550, 990), (550, 1046), (170, 1046)], "ink", dict(ink=GOLD)),
 "c3a": ("c3a_v1", None, [(424, 479), (576, 465), (576, 493), (424, 505)], "board", dict(light=.75)),
 "c3b": ("c3b_v3", None, [(150, 1060), (570, 1060), (570, 1122), (150, 1122)], "ink", dict(ink=GOLD)),
 "c4a": ("c4a_v1", None, [(14, 985), (262, 985), (262, 1072), (14, 1072)], "ink", dict(ink=GOLD)),
 "c4b": ("c4b_v2", None, [(130, 160), (590, 160), (590, 236), (130, 236)], "board", dict(light=.85)),
 "c4c": ("c4c_v1", None, [(392, 968), (706, 1068), (706, 1120), (392, 1020)], "ink", dict(ink=GOLD)),
 "c5a": ("c5a_v1", None, [(508, 452), (668, 494), (658, 592), (506, 540)], "ink", dict(ink=(44, 32, 28))),
 "c5b": ("c5b_v2", red_seat, [(130, 114), (520, 103), (520, 169), (130, 184)], "board", dict(light=.85)),
 "c6a": ("c6a_v1", None, [(170, 1018), (550, 1018), (550, 1074), (170, 1074)], "ink", dict(ink=GOLD)),
 "c6x": ("c6x_v1", one_pane, [(394, 742), (502, 727), (501, 765), (392, 782)], "ink", dict(ink=(250, 214, 120))),
 "c6b": ("c6b_v2", None, [(198, 110), (354, 104), (356, 222), (198, 228)], "ink", dict(ink=(70, 52, 40))),
}
def one(n):
    src, fix, q, mode, o, *crop = S[n]
    im = Image.open(f"{F}/{src}.png").convert("RGB")
    if fix: im = fix(im)
    im = paint(im, [(x*K, y*K) for x, y in q], mode, **o)
    if crop: im = im.crop([round(v*K) for v in crop[0]])
    im.save(f"{F}/final/{n}.png")
    t = Image.new("RGB", (480, 850), (18, 18, 22)); s = min(480/im.width, 850/im.height)
    m = im.resize((round(im.width*s), round(im.height*s)), Image.LANCZOS); t.paste(m, ((480-m.width)//2, (850-m.height)//2)); return t
if __name__ == "__main__":
    os.makedirs(f"{F}/final", exist_ok=True)
    with ProcessPoolExecutor(4) as ex: t = list(ex.map(one, S))
    W = Image.new("RGB", (480*5, 850*3), (18, 18, 22))
    for i, m in enumerate(t): W.paste(m, (480*(i % 5), 850*(i//5)))
    W.save(f"{F}/../storyboard_v2.jpg", quality=90)
