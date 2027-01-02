"""Animates painted stills: moving view behind glass, rain, blinks, lip-sync, breathing, hair, handheld camera.
Scene coordinates are on a 720 px wide preview of the still. Every frame depends only on its time t (seeded rng)."""
import cv2, numpy as np, os, sys
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from karatula import paint
cv2.setNumThreads(1)
OW, OH, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__)); K = 1536/720
F32 = np.float32
FINALS = [f"{HERE}/../frames/final"]      # later episodes add their own folder
sm = lambda a, b, x: (lambda q: q*q*(3-2*q))(np.clip((x-a)/(b-a), 0, 1))
def ease(keys, t):      # [(time, value or tuple), ...] with smooth steps
    if t <= keys[0][0]: return np.array(keys[0][1], float)
    for (a, x), (b, y) in zip(keys, keys[1:]):
        if t <= b: return np.array(x, float)+(np.array(y, float)-np.array(x, float))*sm(a, b, t)
    return np.array(keys[-1][1], float)
def wob(t, seed, f=1.):  # smooth noise about -1..1
    r = np.random.default_rng(seed); p = r.uniform(0, 6.28, 4); return float(sum(np.sin(6.283*f*m*t+q)*w for m, q, w in zip((.31, .73, 1.37, 2.9), p, (.45, .3, .17, .08))))
def poly(shape, pts, blur=0):
    m = np.zeros(shape, np.uint8); cv2.fillPoly(m, [np.round(np.array(pts)*K).astype(np.int32)], 255, cv2.LINE_AA)
    return (cv2.GaussianBlur(m, (0, 0), blur) if blur else m).astype(F32)/255

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))
from plastic import Sheet
from curtains import ROLLS, SHEETS
CALM = ("c5b", "e1", "f1", "g1")      # talks in the jeep: the camera does not tremble
MIRROR = set()      # pictures shown the other way round (Episodes 3-5: Mia sits on the left of who she talks to)

class Scene:
    name = None; flip = False        # scenes built without a picture file have no name
    def __init__(s, name, windows=(), solid=(), occ=(), vp=(360, 400), flow=1, speed=.8, blue=14, blobs=(), hand=None, hide=(), eyes=(), mouth=None, lamp=None, rain=1., signs=(), mode="flow", med=15):
        im = cv2.imread(next(p for p in (f"{d}/{name}{'_m' if name in MIRROR else ''}.png" for d in FINALS) if os.path.exists(p)))
        for q, o in signs: im = np.asarray(paint(Image.fromarray(im[..., ::-1]), [(x*K, y*K) for x, y in q], "ink", **o))[..., ::-1].copy()
        s.flip = name in MIRROR; s.im = im.astype(F32); s.H, s.W = im.shape[:2]; sh = (s.H, s.W)
        s.vp = np.array(vp)*K; s.flow = flow; s.speed = speed; s.eyes = eyes; s.mouth = mouth; s.lamp = lamp; s.rain = rain
        g = np.zeros(sh, F32)
        for w in windows: g = np.maximum(g, poly(sh, w))
        if len(windows) and mode != "still":
            for w in ROLLS.get(name, ()): g = np.maximum(g, poly(sh, w["p"]))      # the view where the rolled plastic used to be
        for w in solid: g *= 1-poly(sh, w)
        d = im[..., 0].astype(int)-im[..., 2]; non = (d < blue).astype(np.uint8); non = cv2.morphologyEx(non, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
        o = np.zeros(sh, np.uint8)
        for w in occ: o |= (poly(sh, w) > .5).astype(np.uint8)
        g *= 1-cv2.GaussianBlur((non & o).astype(F32), (0, 0), 1.)
        s.glass = cv2.GaussianBlur(g, (0, 0), .8)[..., None]
        # the view alone: occluders filled from the glass, streaks and drops taken off
        k = 4; h, w = s.H//k, s.W//k; f = cv2.resize(cv2.medianBlur(im, 15), (w, h), interpolation=cv2.INTER_AREA).astype(F32)
        m = (cv2.erode(cv2.resize(g, (w, h), interpolation=cv2.INTER_AREA), np.ones((5, 5))) > .97).astype(F32)
        for q in hide: m *= 1-cv2.resize(poly(sh, q), (w, h), interpolation=cv2.INTER_AREA)
        num, den = f*m[..., None], m.copy(); acc = num.copy(); aw = den.copy()
        for r in (3, 8, 20, 50, 120):
            q = 10.**-(3*np.log2(r)); acc += cv2.GaussianBlur(num, (0, 0), r)*q; aw += cv2.GaussianBlur(den, (0, 0), r)*q
        s.plate = cv2.resize(acc/np.maximum(aw, 1e-20)[..., None], (s.W, s.H), interpolation=cv2.INTER_CUBIC)
        s.mode = mode; s.paint = False
        s.drops = np.clip(s.im-cv2.medianBlur(im, 15).astype(F32)-6, 0, 90)*.55
        if mode == "pan": s.plate = np.where(cv2.erode((g > .97).astype(np.uint8), np.ones((5, 5)))[..., None] > 0, s.im, s.plate)
        if mode == "crawl":
            hp = np.clip(s.im-cv2.medianBlur(im, 41).astype(F32)-7, 0, 255); hp *= (hp.max(2, keepdims=True) > 14); hp = cv2.GaussianBlur(hp, (0, 0), .7)*s.glass; s.drops = hp; s.plate = s.im-hp
        if mode in ("still", "pan"): s.drops = np.zeros((1, 1, 3), F32)
        if mode == "still": s.plate = s.im
        # smooth body weights: (centre x, y, radius x, y)
        y, x = np.mgrid[0:s.H:4, 0:s.W:4].astype(F32)/K
        s.wts = [np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2)**1.5) for cx, cy, rx, ry in blobs]
        if hand is not None:
            hm = cv2.resize(poly(sh, hand), (s.W//4, s.H//4), interpolation=cv2.INTER_AREA); s.wts.append(np.clip(cv2.GaussianBlur(cv2.dilate(hm, np.ones((15, 15))), (0, 0), 22)*1.25, 0, 1))
        r = np.random.default_rng(5); n = 260; s.rp = r.uniform(0, 1, (n, 5))
        s.dr = r.uniform(0, 1, (26, 4)); s.sheets = [Sheet(s, *q, seed=i+1) for i, q in enumerate(SHEETS.get(name, ()))]
    def view(s, t):
        if s.mode in ("still", "crawl"): return s.plate
        if s.mode == "pan":      # t runs 0..1 along s.path: (dx, dy, zoom) of the view
            dx, dy, z = ease(s.path, t); return cv2.warpAffine(s.plate, np.array([[z, 0, (dx+s.vp[0]/K*(1-z))*K], [0, z, (dy+s.vp[1]/K*(1-z))*K]], F32), (s.W, s.H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        out = 0
        for j in (0, 1):
            p = (t*s.speed+j*.5) % 1; w = 1-abs(2*p-1); z = 1+.30*(p-.5); z = z if s.flow > 0 else 1/z
            M = np.array([[z, 0, s.vp[0]*(1-z)], [0, z, s.vp[1]*(1-z)+3*wob(t, 9, 2)]], F32)
            out = out+cv2.warpAffine(s.plate, M, (s.W, s.H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)*F32(w)
        return out
    def rainlayer(s, t, bias=0.):
        L = np.zeros((s.H//2, s.W//2), np.uint8); L2 = L.copy()
        for a, b, c, d, e in s.rp:
            near = c > .72; sp = (1.5 if near else 1.05)*(.85+.3*d); ln = (70 if near else 34)*(.7+.6*e)
            y = ((b+sp*t*1.35) % 1.15-.08)*s.H/2; x = ((a+.08*sp*t*-1) % 1)*s.W/2
            cv2.line(L if near else L2, (int(x*8), int(y*8)), (int((x-ln*.13)*8), int((y+ln)*8)), int((150 if near else 95)*(.6+.4*e)), 1, cv2.LINE_AA, 3)
        L = cv2.GaussianBlur(L, (0, 0), .9)
        out = cv2.resize(cv2.max(L, L2), (s.W, s.H), interpolation=cv2.INTER_LINEAR).astype(F32)
        return out[..., None]*np.array([1., .93, .85], F32)*.75*s.rain
    def frame(s, t, cam, body=(), blink=(), mouth=1., gain=1., post=None, shake=1., tv=None, tr=None, over=0.):
        """cam = (centre x, centre y, width in scene units, tilt in degrees); body = [(dx, dy)] for each weight map."""
        if s.name == "c5b": cam = (368, 600, 690, 0)      # Tatay speaks: wheel, mirror and seats stand still
        lim = lambda c, h, full: min(max(c, h), full-h) if 2*h < full else full/2; cam = (lim(cam[0], cam[2]/2+3, s.W/K), lim(cam[1], cam[2]*8/9+4, s.H/K))+tuple(cam[2:])   # the view stays inside the picture
        tr = t if tr is None else tr; dr = s.drops
        if s.mode == "crawl": o = int(tr*60*K) % s.H; dr = np.roll(dr, o, 0)
        ra = s.rainlayer(tr) if s.rain else 0.
        src = s.view(t if tv is None else tv)+dr+ra; np.clip(src, 0, 255, src); src = s.im*(1-s.glass)+src*s.glass+(ra*F32(over) if over else 0)
        if s.paint:
            for e, b in zip(s.eyes, blink):
                if b > .03: s.paintlid(src, e, float(b))
        b4 = src.copy() if s.name == "c2b" and s.sheets else None
        for q in s.sheets: src = q(src, t)       # the clear plastic, let down against the rain
        if b4 is not None:                       # her hair is in front of the plastic
            if not hasattr(s, "hair"): x0, y0, x1, y1 = s.hb = [int(v*K) for v in (505, 465, 718, 540)]; h = cv2.morphologyEx((s.im[y0:y1, x0:x1].max(2) < 88).astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9))); n, l, st, _ = cv2.connectedComponentsWithStats(h); h = cv2.morphologyEx((l == 1+st[1:, 4].argmax()).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((25, 25))); s.hair = cv2.GaussianBlur(cv2.dilate(h, np.ones((5, 5))).astype(F32), (0, 0), 1.2)[..., None]
            x0, y0, x1, y1 = s.hb; src[y0:y1, x0:x1] = src[y0:y1, x0:x1]*(1-s.hair)+b4[y0:y1, x0:x1]*s.hair
        if post: src = post(src, t)
        cx, cy, w, rot = cam; shake = 0 if s.name in CALM else shake; cx += shake*.9*wob(t, 1, 1.1); cy += shake*(1.3*wob(t, 2, 1.3)+.35*np.sin(t*47)*max(0, wob(t, 3, .8))); rot += .16*shake*wob(t, 4, .8)
        z = w*K/OW; c, q = np.cos(np.radians(rot))*z, np.sin(np.radians(rot))*z
        X, Y = np.meshgrid(np.arange(0, OW+4, 4, dtype=F32), np.arange(0, OH+4, 4, dtype=F32))
        mx = cx*K+(X-OW/2)*c-(Y-OH/2)*q; my = cy*K+(X-OW/2)*q+(Y-OH/2)*c
        dx, dy = 0, 0
        for wt, (a, b) in zip(s.wts, body):
            v = cv2.remap(wt, (mx/4).astype(F32), (my/4).astype(F32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); dx, dy = dx+a*K*v, dy+b*K*v
        up = lambda a: cv2.warpAffine(np.asarray(a, F32), np.array([[4, 0, 0], [0, 4, 0]], F32), (OW, OH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        mx, my = up(mx-dx), up(my-dy)
        for e, b in zip(s.eyes, blink):
            if b > .01 and not s.paint: s.lid(mx, my, e, b)
        if s.mouth and abs(mouth-1) > .01: s.lips(mx, my, s.mouth, mouth)
        o = cv2.remap(src, mx, my, cv2.INTER_CUBIC if z < 1 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        if s.flip: o = o[:, ::-1]
        return np.clip(o, 0, 255)*gain
    def local(s, mx, my, x, y, hw, deg, ext):
        r = (hw*1.5+ext)*K; m = (abs(mx-x*K) < r) & (abs(my-y*K) < r)
        ys, xs = np.where(m.any(1))[0], np.where(m.any(0))[0]
        if not len(ys) or not len(xs): return None
        sl = np.s_[ys[0]:ys[-1]+1, xs[0]:xs[-1]+1]; c, q = np.cos(np.radians(deg)), np.sin(np.radians(deg)); X, Y = mx[sl]/K-x, my[sl]/K-y
        return sl, X*c+Y*q, -X*q+Y*c, c, q
    def back(s, mx, my, x, y, sl, u, v, c, q): mx[sl] = (u*c-v*q+x)*K; my[sl] = (u*q+v*c+y)*K
    def lid(s, mx, my, e, b):     # e = (x, y, half width, tilt, lid height above centre, lower lid below, skin above, lash)
        x, y, hw, deg, ht, hb, skin, lash = e; L = s.local(mx, my, x, y, hw, deg, skin+ht)
        if L is None: return
        sl, u, v, c, q = L; k = np.clip(1-(u/hw)**2, 0, 1); k2 = np.clip(1.25-abs(u/hw), 0, .25)*4; k2 = k2*k2*(3-2*k2)
        vt = -ht*k+lash; vb = hb*k+lash*.4; vl = vt+b*np.maximum(vb-vt, 0)*k2; v0 = -ht*k-skin
        v = np.where((v > v0) & (v < vl), v0+(v-v0)*(vt-v0)/np.maximum(vl-v0, 1e-3), v); s.back(mx, my, x, y, sl, u, v, c, q)
    def paintlid(s, im, e, b):   # a painted eyelid (skin above blends to skin below) with a lash line on its edge
        x, y, hw, deg, ht, hb, skin, lash = e; R = max(hw*1.5, ht+skin, hb+8)+8; x0, y0, x1, y1 = [int(q*K) for q in (x-R, y-R, x+R, y+R)]; Y, X = np.mgrid[y0:y1, x0:x1].astype(F32)/K; c, q = np.cos(np.radians(deg)), np.sin(np.radians(deg)); X -= x; Y -= y; u = X*c+Y*q; v = -X*q+Y*c
        key = (x, y)
        if not hasattr(s, "tone"): s.tone = {}
        if key not in s.tone:
            p = cv2.GaussianBlur(s.im[y0:y1, x0:x1], (0, 0), 2); l = p.sum(2); t = []
            for m in ((v < -ht-skin*.25) & (v > -ht-skin) & (abs(u) < hw*.8), (v > hb+2.5) & (v < hb+8) & (abs(u) < hw*.8)):
                z = m & (l >= np.percentile(l[m], 45)) & (l <= np.percentile(l[m], 92)); t.append(np.median(p[z], axis=0))
            s.tone[key] = t
        up, lo = s.tone[key]; w = hw*1.06; k = np.sqrt(np.clip(1-(u/w)**2, 0, 1)); top = -(ht+lash*2.2)*k-.6; bot = (hb+1.2)*k+.4; cl = np.clip(1-(u/hw)**2, 0, 1); edge = top+(bot-top)*b if b < .97 else bot
        in_ = np.clip((v-top)*1.1+.3, 0, 1)*np.clip((edge-v)*1.1+.3, 0, 1)*np.clip((w-abs(u))*.7, 0, 1); g = np.clip((v+ht)/(ht+hb), 0, 1)[..., None]; col = (up*(1-g)+lo*g)*(1-.10*np.exp(-((v-edge)/(hb*.5))**2))[..., None]
        line = (hb*.74*cl if b >= .97 else np.minimum(edge, hb*.74*cl)); th = hw*.062*(.35+.65*cl); ln = np.clip((th-abs(v-line))*1.4+.4, 0, 1)*np.clip((hw*1.02-abs(u))*.8, 0, 1)*min(1, b*4)
        sl = np.s_[y0:y1, x0:x1]; a = (cv2.GaussianBlur(in_.astype(F32), (0, 0), .8)*min(1, b*6))[..., None]; o = im[sl]*(1-a)+col.astype(F32)*a; a = (ln*.92).astype(F32)[..., None]; im[sl] = o*(1-a)+(up*.16+np.array([14, 10, 16])).astype(F32)*a
    def lips(s, mx, my, e, o):    # e = (x, y, half width, tilt, upper lip above centre, lower lip below, chin distance)
        x, y, hw, deg, a, b, D = e; L = s.local(mx, my, x, y, hw, deg, D)
        if L is None: return
        sl, u, v, c, q = L; k = np.clip(1-(u/hw)**2, 0, 1); f = np.exp(-np.maximum(abs(u/hw)-.55, 0)**2*3)
        vu = -a*k; vl = b*k; vn = vu+o*(vl-vu); sh = (vl-vn); s2 = np.where(v > vn, v+sh*np.clip((D-v)/np.maximum(D-vn, 1e-3), 0, 1), v)
        s2 = np.where((v > vu) & (v <= vn), vu+(v-vu)/max(o, .02), s2); s.back(mx, my, x, y, sl, u, s2, c, q)

Y0, X0 = np.mgrid[0:OH, 0:OW].astype(F32); VIG = (1-.34*np.clip(np.hypot((X0-OW/2)/(OW*.78), (Y0-OH/2)/(OH*.66)), 0, 1.3)**2.6)[..., None]
GR = np.random.default_rng(3).normal(0, 1, (OH//2+64, OW//2+64)).astype(F32)
def grade(f, i, warm=0.):
    r = np.random.default_rng(1000+i); a, b = r.integers(0, 64, 2); g = cv2.resize(GR[a:a+OH//2, b:b+OW//2], (OW, OH), interpolation=cv2.INTER_LINEAR)[..., None]
    b_ = cv2.resize(np.clip(f-165, 0, 90), (OW//8, OH//8), interpolation=cv2.INTER_AREA); b_ = cv2.resize(cv2.GaussianBlur(b_, (0, 0), 5), (OW, OH))
    f = f+b_*.45; f = f*VIG*(1+warm*np.array([-.03, .012, .05], F32))+g*2.4
    return np.clip(f, 0, 255).astype(np.uint8)
def blinks(t, at, d=.24):          # quick close, slower open
    v = 0
    for a in at: v = max(v, min(sm(a, a+d*.32, t), 1-sm(a+d*.5, a+d*1.15, t)))
    return v
