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

def sleeve(im):         # the bare forearm becomes Mia's yellow jacket cuff
    a = arr(im); lum = (a@np.array([.3, .59, .11]))[..., None]/255
    m = mask(im.size, [(-5, 1080), (62, 1000), (122, 1100), (108, 1152), (64, 1222), (36, 1290), (-5, 1290)], 1.6)
    r_, g, b = a[..., 0], a[..., 1], a[..., 2]
    skin = np.clip((r_-b)/(r_+1)*7-.55, 0, 1)*np.clip((r_-34)/20, 0, 1)
    skin = np.asarray(Image.fromarray((skin*255).astype("uint8")).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(2))).astype(float)[..., None]/255
    w = m*skin; y = np.clip(lum*2.05-.13, 0, 1)*np.array([222, 160, 58])
    d = Image.new("L", im.size, 0); p = ImageDraw.Draw(d)
    for q, t in (([(62, 1000), (100, 1048), (122, 1100)], 5), ([(44, 1022), (84, 1072), (106, 1130)], 3)): p.line([(x*K, v*K) for x, v in q], fill=255, width=int(t*K/2), joint="curve")
    d = np.asarray(d.filter(ImageFilter.GaussianBlur(1.2))).astype(float)[..., None]/255
    return img((a*(1-w)+y*w)*(1-.72*d*np.clip(m*3, 0, 1)))

def no_divider(im, edges, gar, base=9999, slope=0., right_only=9999):
    """Erase the centre post of the windshield. edges = [(y, xl, xr), ...] just outside the post, top to bottom;
    gar = polygon around the garland that hangs in front of it (kept). Above `base` the blurry view is grown inward
    from the glass; below it (hood, frame) rows are bridged along `slope`."""
    import cv2
    a = arr(im).astype(np.float32); H, W = a.shape[:2]; R, G, B = a[..., 0], a[..., 1], a[..., 2]
    e = np.array(edges, float)*K; y0, y1 = int(e[0, 0]), min(H, int(e[-1, 0])+1); ys = np.arange(y0, y1)
    xl = np.interp(ys, e[:, 0], e[:, 1]); xr = np.interp(ys, e[:, 0], e[:, 2])
    post = np.zeros((H, W), np.uint8)
    for y, l, r in zip(ys, xl, xr): post[y, int(l):int(r)+1] = 1
    roi = np.zeros((H, W), np.uint8); cv2.fillPoly(roi, [np.array([(x*K, y*K) for x, y in gar], np.int32)], 1)
    k = ((((R > 66) & (R > B+2)) | ((G > R+1) & (G > B+3) & (G > 26))) & (roi > 0)).astype(np.uint8)
    ell = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
    k = cv2.morphologyEx(cv2.morphologyEx(k, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), cv2.MORPH_CLOSE, ell(7))
    n, lab, st, _ = cv2.connectedComponentsWithStats(k); k = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 250]).astype(np.uint8)
    keep = cv2.dilate(k, ell(7))*roi
    # 1. grow the blurred view inward (Laplace, sideways first) at quarter size
    gx = [x for x, _ in gar]; X0, X1 = int(min(min(gx)*K, xl.min())-60), int(max(max(gx)*K, xr.max())+60); X0 = max(0, X0); X1 = min(W, X1)
    sm = cv2.medianBlur(a[y0:y1, X0:X1].astype(np.uint8), 21).astype(np.float32); h, w = (y1-y0)//4, (X1-X0)//4
    unk = np.maximum(cv2.dilate(post, ell(9)), cv2.dilate(k, ell(21)))[y0:y1, X0:X1]
    unk = np.maximum(unk, cv2.dilate(((a.mean(2)[y0:y1, X0:X1] < 42)).astype(np.uint8), ell(15)))
    u = cv2.resize(unk, (w, h), interpolation=cv2.INTER_AREA) > 0; f = cv2.resize(sm, (w, h), interpolation=cv2.INTER_AREA)
    u[:, 0] = u[:, -1] = False; f[u] = f[~u].mean(0)
    for _ in range(5000):
        q = np.pad(f, ((1, 1), (1, 1), (0, 0)), "edge")
        f[u] = ((q[1:-1, :-2]+q[1:-1, 2:])*.42+(q[:-2, 1:-1]+q[2:, 1:-1])*.08)[u]
    fill = a.copy(); fill[y0:y1, X0:X1] = cv2.resize(f, (X1-X0, y1-y0), interpolation=cv2.INTER_CUBIC)
    # 2. hood and frame
    if base < 9999:
        med = lambda x, y: np.median(a[min(H-1, y), np.clip(x-7, 0, W-1):np.clip(x+8, 1, W)], axis=0)
        L = np.array([med(int(x)-8, int(y)) for x, y in zip(xl, ys)]); Q = np.array([med(int(x)+8, int(y)) for x, y in zip(xr, ys)]); N = len(ys)-1
        for i, y in enumerate(ys):
            v = np.clip((y-base*K)/(6*K), 0, 1)
            if v == 0: continue
            x = np.arange(int(xl[i]), int(xr[i])+1); t = np.clip((x-xl[i])/(xr[i]-xl[i]), 0, 1); t = (t*t*(3-2*t))[:, None]
            li = np.clip(np.round(i+slope*(xl[i]-x)), 0, N).astype(int); ri = np.clip(np.round(i+slope*(xr[i]-x)), 0, N).astype(int)
            if y > right_only*K: t = t*0+1
            fill[y, x] = fill[y, x]*(1-v)+(L[li]*(1-t)+Q[ri]*t)*v
    fill += cv2.GaussianBlur(np.random.default_rng(7).normal(0, 5, (H, W)).astype(np.float32), (0, 0), .9)[..., None]
    if right_only < 9999: keep[int((right_only-20)*K):] |= cv2.dilate(((R > B+28) & (R > 88)).astype(np.uint8), ell(7))[int((right_only-20)*K):]
    m = cv2.GaussianBlur(post.astype(np.float32), (0, 0), 2.2)*np.clip(1-cv2.GaussianBlur(keep.astype(np.float32), (0, 0), .8), 0, 1)
    return img(a*(1-m[..., None])+fill*m[..., None])
def fix_c1a(im): return no_divider(hand_tone(im), [(309, 493, 531), (500, 493, 526), (512, 488, 534), (530, 478, 548), (556, 484, 540)],
    [(484, 306), (566, 306), (566, 430), (528, 430), (526, 392), (508, 376), (494, 371), (484, 350)], 497, .1)
def fix_c2a(im): return no_divider(im, [(244, 351, 371), (520, 351, 371), (537, 343, 380), (561, 348, 374)],
    [(341, 240), (392, 240), (392, 325), (369, 325), (368, 301), (356, 288), (341, 276)], 500)
def fix_c4b(im): return no_divider(brown_eyes(im), [(684, 278, 353), (1180, 270, 350), (1240, 264, 354), (1275, 258, 360)],
    [(236, 676), (460, 676), (460, 1002), (357, 1002), (354, 899), (330, 884), (309, 866), (290, 850), (236, 840)])
def fix_c5b(im): return no_divider(im, [(313, 519, 565), (590, 518, 557), (605, 512, 562), (630, 505, 578), (664, 512, 572)],
    [(510, 306), (610, 306), (610, 486), (559, 486), (558, 436), (544, 423), (532, 412), (510, 400)], 588, .1, 618)

S = {  # source, fix, sign quad, mode, options
 "c1a": ("c1a_v1", fix_c1a, [(105, 189), (420, 173), (420, 229), (105, 240)], "board", dict(light=.78)),
 "c1h": ("c1b_v3", sleeve, [(136, 1172), (290, 1162), (290, 1192), (136, 1202)], "ink", dict(ink=GOLD), (0, 742, 300, 1275)),
 "c1b": ("c1b_v3", None, [(150, 16), (510, 10), (510, 56), (150, 62)], "ink", dict(ink=GOLD), (0, 0, 720, 840)),
 "c2a": ("c2a_v2", fix_c2a, [(134, 160), (344, 152), (344, 190), (134, 200)], "board", dict(light=.8)),
 "c2b": ("c2b_v1", one_bag, [(170, 990), (550, 990), (550, 1046), (170, 1046)], "ink", dict(ink=GOLD)),
 "c3a": ("c3a_v1", None, [(424, 479), (576, 465), (576, 493), (424, 505)], "board", dict(light=.75)),
 "c3b": ("c3b_v2", None, [(150, 1060), (570, 1060), (570, 1122), (150, 1122)], "ink", dict(ink=GOLD)),
 "c4a": ("c4a_v1", None, [(14, 985), (262, 985), (262, 1072), (14, 1072)], "ink", dict(ink=GOLD)),
 "c4b": ("c4b_v1", fix_c4b, [(130, 160), (590, 160), (590, 236), (130, 236)], "board", dict(light=.85)),
 "c4c": ("c4c_v1", None, [(392, 968), (706, 1068), (706, 1120), (392, 1020)], "ink", dict(ink=GOLD)),
 "c5a": ("c5a_v1", None, [(508, 452), (668, 494), (658, 592), (506, 540)], "ink", dict(ink=(44, 32, 28))),
 "c5b": ("c5b_v1", fix_c5b, [(130, 114), (520, 103), (520, 169), (130, 184)], "board", dict(light=.85)),
 "c6a": ("c6a_v1", None, [(170, 1018), (550, 1018), (550, 1074), (170, 1074)], "ink", dict(ink=GOLD)),
 "c6x": ("c6x_v1", None, [(394, 742), (502, 727), (501, 765), (392, 782)], "ink", dict(ink=(250, 214, 120))),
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
