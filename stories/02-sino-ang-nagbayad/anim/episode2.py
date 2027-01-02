"""Episode 2: Sino ang Nagbayad? 60 s. python3 episode2.py [masks | still T... | part N M [blocks] | sound | join NAME]"""
import os, sys, subprocess, json
H = os.path.dirname(os.path.abspath(__file__)); A1 = f"{H}/../../01-hindi-ka-pa-rito-bababa/anim"; TMP = os.environ.get("OUT", "/tmp/claude-0/s/336841729364/scratchpad/ep2"); os.environ["OUT"] = TMP; os.makedirs(TMP, exist_ok=True); sys.path.insert(0, A1)
import hug
import engine; engine.FINALS.insert(0, f"{H}/../frames/final")
import story as st, clip1
from story import *
from sfx import SR, rain, engine as motor, coin, hit, rustle, band, slow, add
CUT = dict(hook=0, fog=3.2, run=6.2, mir=10.6, seat=13.6, plead=21., shed=24.2, wheelman=26.2, ask=28.6, stop=31.9, glass=37., memo=39.4, turn=43.4, bye=47.6, door=51., hold=53.5, empty=56., end=60.); NAMES = list(CUT)
M, T_, N_ = "mia_A", "tatay_A", "nanay_A"
VO = [(M, .18, .85, .30, "mia"), (M, 1., 2.2, 1.12, "mia"), (M, 2.98, 3.6, 7.0, "mia"), (T_, .2, 1.4, 11.3, "tatay"), (N_, .2, 2.1, 14.3, "nanay"), (N_, 2.75, 4.16, 16.75, "nanay"), (M, 4.7, 6.45, 18.8, "mia"), (M, 6.55, 8.5, 21.5, "mia"),
      (T_, 2.7, 4.08, 24.6, "tatay"), (T_, 4.24, 5.45, 26.5, "tatay"), (M, 9.42, 11.6, 29., "mia"), (T_, 6.8, 8.98, 33.1, "tatay"), (T_, 9.12, 10.3, 35.6, "tatay"), (M, 12.38, 13.28, 37.8, "mia"), (T_, 11.5, 12.25, 44.9, "tatay"), (T_, 13.6, 15.28, 48.4, "tatay")]
st.TAKES = f"{H}/../audio/takes"; st.WT = json.load(open(f"{H}/../audio/word_timings.json")); st.VO = VO; st.CUT = dict(c4a=21., c4b=24.2)
st.GROUPS = {(M, 1.): [2, 1], (M, 4.7): [2, 1], (N_, .2): [2, 1, 1], (M, 9.42): [3, 2], (T_, 6.8): [4, 3]}; st.KEY = {"barya?", "Nay!", "nagbayad,", "ka.", "uuwi.", "isauli", "puwede.", "Nagbayad", "pinauwi", "nagbayad", "Sampung", "Sino?", "Ako.", "nanay", "bumalik?"}
st.CAPS = st.caps(); FULL = [(0, 0), (720, 0), (720, 1275), (0, 1275)]
RS, RB = 32.4, 38.7                    # the rain stops, then runs backwards until the memory ends
def rt(t):
    if t < RS: return t
    if t < RS+1.1: q = t-RS; return RS+q-q*q/2.2
    p = RS+.55
    if t < RB: return p+.02*(t-RS-1.1)
    q = t-RB; b = p+.02*(RB-RS-1.1)-(q*q/2 if q < .9 else .405+(q-.9)*.9)
    return b if t < CUT["hold"] else b+(t-CUT["hold"])*1.9
JAW = ("jaw", 258, 767, -12, 14.5)       # Mia's shout in profile: the whole jaw closes, not only the lip line
_lips = Scene.lips
def lips(s, mx, my, e, o):
    if e[0] != "jaw": return _lips(s, mx, my, e, o)
    _, x, y, deg, h = e; L = s.local(mx, my, x, y, 60, deg, 60)
    if L is None: return
    sl, u, v, c, q = L; w = sm(-58, -15, u)*(1-sm(26, 70, u)); o = 1-(1-min(o, 1.))*w; cut = 2*h*(1-o); vn = -h+2*h*o      # upper lip stays, lower lip and chin rise
    v2 = np.where(v <= -h, v, np.where(v <= vn, -h+(v+h)/np.maximum(o, .05), v+cut*(1-sm(48, 132, v)))); s.back(mx, my, x, y, sl, u, v2, c, q)
Scene.lips = lips
def noteeth(im, a):                    # the teeth go into shadow as the mouth closes
    if a < .02: return im
    x0, y0, x1, y1 = [int(v*K) for v in (238, 742, 278, 792)]; p = im[y0:y1, x0:x1]; Y, X = np.mgrid[y0:y1, x0:x1].astype(F32)/K
    m = poly((y1-y0, x1-x0), [(a_-x0/K, b_-y0/K) for a_, b_ in MOUTH], 1.2)*np.clip((p.min(2)-80)/30, 0, 1)*np.clip((p.min(2)/(p.max(2)+1)-.6)/.12, 0, 1); m = cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5))), (0, 0), .8)[..., None]*F32(a); im[y0:y1, x0:x1] = p*(1-m)+np.array([34, 28, 66], F32)*m; return im
MOUTH = [(244, 756), (258, 750), (270, 746.5), (271.5, 756), (271, 772), (273, 780), (262, 784), (245, 786), (241.5, 778)]
def mk(n):
    if n == "d1": return Scene("d1", mode="still", windows=[[(0, 118), (148, 118), (152, 488), (0, 498)]], rain=.6, blobs=[(500, 520, 150, 330), (330, 610, 80, 55), (190, 880, 190, 200)], eyes=[(412, 393, 13, 8, 5.5, 6, 6, .7), (466, 393, 18, -4, 6.5, 7, 7, .8)], mouth=(457, 448, 12, 3, 2.4, 4, 24))
    if n == "d2": return Scene("d2", mode="still", windows=[FULL], solid=[[(200, 320), (640, 60), (720, 40), (720, 380), (480, 480), (230, 545)]], rain=1.1, blobs=[(150, 800, 150, 230), (440, 560, 60, 130), (560, 290, 130, 150), (90, 800, 70, 110)], eyes=[(497, 292, 15, -8, 4.5, 6, 7, .8), (553, 275, 19, -8, 6, 7, 7, .8)], mouth=JAW)
    if n == "d3": return Scene("d3", windows=[[(0, 179), (60, 190), (124, 202), (121, 400), (114, 590), (100, 628), (0, 636)], [(177, 198), (225, 207), (340, 230), (463, 256), (463, 600), (350, 607), (300, 614), (165, 614), (170, 360)], [(498, 268), (634, 300), (634, 480), (626, 585), (616, 594), (575, 598), (500, 600)], [(661, 306), (720, 318), (720, 590), (660, 588)]], solid=[[(160, 445), (165, 420), (176, 396), (196, 376), (220, 367), (246, 366), (275, 373), (300, 386), (309, 397), (290, 440), (250, 470), (215, 520), (150, 520), (137, 500), (150, 474)], [(358, 425), (385, 396), (440, 390), (475, 405), (500, 450), (510, 510), (470, 530), (365, 470)]], occ=[[(120, 350), (345, 350), (345, 645), (110, 645)], [(338, 370), (590, 370), (590, 645), (330, 645)]], hide=[[(120, 350), (345, 350), (345, 645), (110, 645)], [(338, 370), (590, 370), (590, 645), (330, 645)]],
        vp=(-260, 440), speed=.55, blobs=[(250, 560, 120, 240), (460, 590, 120, 240), (400, 550, 65, 55), (500, 470, 30, 75)], eyes=[hug.N.eye((290, 458, 13, -10, 6, 8, 7, .8)), hug.M.eye((434, 466, 17, 6, 8, 9, 7, .8))])
    if n == "d4": return Scene("d4", mode="still", windows=[FULL], rain=.5, blobs=[(290, 560, 190, 210), (450, 850, 170, 160), (60, 700, 60, 200)])
    if n == "d5": return Scene("d5", windows=[[(112, 320), (118, 280), (140, 262), (332, 264), (332, 303), (690, 305), (692, 268), (720, 268), (720, 672), (620, 664), (128, 640), (114, 590)], [(0, 244), (40, 258), (54, 300), (74, 660), (70, 688), (0, 722)]], solid=[[(0, 466), (24, 478), (30, 520), (24, 582), (0, 588)], [(100, 640), (130, 618), (196, 598), (302, 596), (302, 670), (100, 670)], [(302, 604), (345, 616), (396, 656), (396, 680), (302, 680)]],
        occ=[[(455, 300), (535, 300), (535, 430), (455, 430)], [(100, 590), (420, 590), (420, 680), (100, 680)]], hide=[[(450, 296), (540, 296), (540, 430), (450, 430)]], vp=(497, 528), speed=.85, blobs=[(500, 370, 45, 70), (180, 800, 70, 90), (345, 810, 50, 85)])
S = {}
def scene(n):
    if n not in S:
        while len(S) > 2: S.pop(next(iter(S)))
        S[n] = mk(n) if n[0] == "d" else st.mk(n); S[n].paint = n in ("d1", "d2", "d3", "c4a", "c4b", "c4c", "c5b", "c6a")
    return S[n]
def fogjeep(s, t, cam, a0, dim):       # the jeep in the fog, horn at a0
    def post(im, t):
        hon = np.exp(-((t-a0-.08)/.12)**2)+np.exp(-((t-a0-.45)/.2)**2)
        for x, y in ((133, 739), (185, 739)): im = glow(im, x, y, 26, (255, 236, 180), .45+.5*hon); im = glow(im, x-20, y+20, 90, (255, 220, 160), .11+.2*hon)
        return im
    f = s.frame(t, cam, shake=.35, post=post); x = np.arange(OW)/OW; g = 1-sm(a0, a0+1.6, t)*.65
    hz = np.interp(np.arange(OH)/OH, [.2, .5, .66, .85], [.1, .42, .42, .1])[:, None]*(1+.5*np.sin(6.283*(x*1.1-t*.09))+.3*np.sin(6.283*(x*2.3+t*.06)+1))[None]
    return (f+(np.array([205, 190, 176], F32)-f)*(hz*g)[..., None].astype(F32))*F32(dim)
def walker(im, t, a, b):               # Tatay against the light, seen from behind, walking away
    p = (t-a)/(b-a); z = 1-.30*p; h = 350*z; cx, fy = 345+3*np.sin(t*4.4), 742-52*p; k = 2.; W, Hh = int(260*k), int(400*k); m = np.zeros((Hh, W), np.uint8); q = lambda pts: np.round(np.array([((x*h/350+130)*k*8, (y*h/350+388)*k*8) for x, y in pts])).astype(np.int32); sw = np.sin(t*4.4*1.)
    P = lambda pts, v=255: cv2.fillPoly(m, [q(pts)], v, cv2.LINE_AA, 3)
    la, lb = 10*max(0, sw), 10*max(0, -sw)
    P([(-33, -175), (-2, -175), (-6, -90), (-8, -la), (-27, -la), (-27, -90)]); P([(2, -175), (33, -175), (28, -90), (27, -lb), (8, -lb), (6, -90)])
    P([(-14, -292), (14, -292), (44, -280), (50, -250), (42, -165), (-42, -165), (-50, -250), (-44, -280)])
    s_ = 7*sw; P([(-50, -276), (-38, -276), (-42, -215), (-44+s_, -152), (-56+s_, -152), (-57, -220)]); P([(50, -276), (38, -276), (42, -215), (44+s_, -152), (56+s_, -152), (57, -220)])
    c = q([(0, -318)])[0]; cv2.ellipse(m, (int(c[0]/8), int(c[1]/8)), (int(19*k*h/350), int(25*k*h/350)), 0, 0, 360, 255, -1, cv2.LINE_AA); P([(-9, -300), (9, -300), (13, -284), (-13, -284)])
    m = cv2.GaussianBlur(m, (0, 0), 7).astype(F32)/255; m = (sm(.36, .62, m)*255).astype(np.uint8)      # rounds the shapes like cloth
    y0, x0 = int((fy-388)*K), int((cx-130)*K); w2, h2 = int(260*K), int(400*K); m = cv2.GaussianBlur(cv2.resize(m, (w2, h2)), (0, 0), 3.4).astype(F32)/255*F32((1-sm(.5, .95, p))*sm(-.02, .06, p)*.86)
    yy = np.linspace(0, 1, h2)[:, None, None]; col = np.array([74, 60, 54], F32)+np.array([96, 100, 104], F32)*(sm(.45, 1., yy)+.55*abs(np.linspace(-1, 1, w2))[None, :, None]*2.2*.5).astype(F32); sl = np.s_[y0:y0+h2, x0:x0+w2]; m = m[..., None]; im[sl] = im[sl]*(1-m)+col*m; return im
def steer(im, a):                      # turns the steering wheel (and the towel on it) by a degrees
    if abs(a) < .02: return im
    cx, cy, R = 252, 732, 205; x0, y0, x1, y1 = [int(v*K) for v in (cx-R, cy-R, cx+R, cy+R)]; x0 = max(0, x0); Y, X = np.mgrid[y0:y1, x0:x1].astype(F32); dx, dy = X-cx*K, (Y-cy*K)*1.18; r = np.hypot(dx, dy)/K; w = np.radians(a)*(1-sm(168, 203, r)); c, q = np.cos(w), np.sin(w)
    w2 = (sm(596, 612, Y/K)); w = w*w2; c, q = np.cos(w), np.sin(w); sx = cx*K+dx*c+dy*q; sy = cy*K+(-dx*q+dy*c)/1.18; im[y0:y1, x0:x1] = cv2.remap(im, sx.astype(F32), sy.astype(F32), cv2.INTER_LINEAR); return im
def card(im, t):
    p = sm(58.0, 58.35, t)
    if p <= 0: return im
    o = im.copy(); d = ImageDraw.Draw(o); F = lambda n: ImageFont.truetype(FONT, n); y = int(14*(1-p)); k = dict(anchor="mm", stroke_fill=(12, 14, 22))
    d.text((OW/2, 300+y), "ITUTULOY...", font=F(132), fill=(255, 205, 60), stroke_width=10, **k); d.text((OW/2, 435+y), "Episode 3", font=F(62), fill="white", stroke_width=7, **k); d.text((OW/2, 525+y), "Sino ang Magmamaneho?", font=F(66), fill="white", stroke_width=8, **k); return Image.blend(im, o, float(p))
OP = {}
def op(w, i):
    if w not in OP: OP[w] = st.openness(w)
    return OP[w][i]
def shot(t, i):
    n = next(a for a, b in zip(NAMES, NAMES[1:]) if CUT[a] <= t < CUT[b]); u = t-CUT[n]; L = CUT[NAMES[NAMES.index(n)+1]]-CUT[n]; k = u/L; w = lambda s, f=1.: wob(t, s, f); br = lambda p, q=0: np.sin(t*2*np.pi/p+q); C = lambda a, b: ease([(0, a), (1, b)], k)
    mia, tat, nay = (op(x, i) for x in ("mia", "tatay", "nanay")); lamp = 1+.018*w(21, 2.2)-.05*max(0, w(22, 3)-.75); warm = .45+.4*w(23, .4)
    if n == "hook":
        s = scene("d1"); warm = -.25; bl = blinks(t, (.62, 2.6), .2); tr = .7*np.sin(t*37)*max(0, .3+w(12, 1.5))
        cam = ease([(0, (372, 540, 372, 0)), (.85, (372, 545, 384, 0)), (1.75, (322, 625, 636, 0)), (3.3, (312, 640, 612, -.4))], t)
        f = s.frame(t, cam, [(.6*w(11, .8), 1.4*br(1.7)-1.2*mia), (1.6*w(13, 1.6)+tr, 1.8*w(14, 1.7)+tr), (0, 0)], [bl, bl], mouth=.45+2.2*mia, gain=.90*(1+.3*np.exp(-t*7)), shake=.7)
    if n == "fog":
        s = scene("c6x"); f = fogjeep(s, t, C((330, 690, 640, 0), (300, 710, 470, .3)), 3.45, .84); warm = -.25
    if n == "run":
        s = scene("d2"); bl = blinks(t, (7.9,), .24); nb = blinks(t, (8.5, 10.1), .34); rr = 1-sm(6.9, 7.6, t); st_ = abs(np.sin(t*8.5)); mo = min(1., .27+.05*br(1.5)+.85*mia)
        cam = ease([(6.2, (268, 800, 500, 1.2)), (7.6, (292, 770, 520, .4)), (9.3, (430, 480, 560, 0)), (10.7, (436, 455, 530, -.4))], t)
        f = s.frame(t, cam, [(2.5*np.sin(t*8.5)*rr+.6*w(15), (7*st_-3)*rr+1.8*br(1.5)-2.5*mia), (.6*w(16, 1.5), 3*st_*rr+.6*w(17, 1.5)), (.8*w(18, .5), 1.4*br(3.2)), (3*np.sin(t*2.7), 2*st_*rr)], [nb, nb], mouth=mo, gain=lamp, shake=1.+1.6*rr, over=.12, post=lambda im, t: tear(glow(noteeth(im, 1-sm(.4, .75, mo)), 620, 118, 120, (255, 190, 90), .06), [(556, 284), (562, 305), (556, 335), (548, 362)], (t-8.7)/2., 2.3))
    if n in ("mir", "stop"):
        s = scene("c4b"); a = n == "mir"; bl = blinks(t, (10.95, 13.1, 34.9, 36.6), .28); e = 0 if a else .30*sm(36.6, 37, t); j = sm(11.05, 11.25, t) if a else 0
        f = s.frame(t, C((360, 640, 690, 0), (364, 600, 580, .4)) if a else C((362, 620, 640, 0), (366, 585, 520, -.5)), [((6*np.sin(t*2.4)+3*w(34))*(1 if a else 1-.8*sm(RS, RS+1, t)), (1.2 if a else .8)*br(2.6)-1.5*tat)], [max(bl, e)]*2, gain=lamp*(1+.10*j if a else 1), shake=1.1 if a else 1-.8*sm(RS-.2, RS+.7, t), tr=rt(t), tv=rt(t), post=None if a else lambda im, t: tear(im, [(484, 516), (487, 545), (487, 585), (484, 604)], (t-34.6)/2.3, 3.2))
        if not a: warm = .1
    if n in ("seat", "hold"):
        s = scene("d3"); a = n == "seat"; nb = blinks(t, (13.9, 16.4, 18.5, 20.4, 54.9), .32); mb = blinks(t, (15.3, 17.9, 54.2, 55.3), .26); sob = .9*np.sin(t*15)*max(0, .2+w(102, 1.1))
        m = 1.
        cam = ease([(13.6, (354, 660, 690, 0)), (17.6, (330, 600, 500, .3)), (18.9, (372, 590, 490, 0)), (21.1, (384, 582, 450, -.3))], t) if a else C((358, 650, 690, 0), (352, 620, 600, 0))
        jolt = 0 if a else np.exp(-max(0, t-55.2)*6)*(t >= 55.2)
        def post(im, t):
            im = tear(im, hug.N.l([(281, 470), (276, 490), (270, 515), (262, 545)]), ((t-15.4) if a else (t-53.7))/2.1, 1.7); return tear(im, hug.M.l([(440, 480), (441, 505), (446, 530)]), ((t-19.3) if a else (t-54.4))/1.7, 1.6)
        f = s.frame(t, cam, [(.9*w(41, .5)+1.2*nay-3*jolt, 1.8*br(3.3)-1.2*nay), (.8*w(42, .6)-3*jolt+sob*.5, 1.6*br(2.4, 1)+sob-1.5*(mia if t > 18.6 else 0)), (.8*w(43, 1.), 1.2*w(44, 1.)+1.2*np.sin(t*1.8)), (2.2*np.sin(t*1.9), 0)], [nb, mb], mouth=m, gain=lamp*(1 if a else .8+.2*sm(54.9, 55.3, t)), shake=1+3*jolt, tr=rt(t), tv=t if a else 60+max(0, t-55.2)**1.6*1.5, post=post)
        if a: f = sweep(f, t, 16.2, 1.2, a=.45)
        else: f = sweep(f, t, 55.1, .9, a=.9)
    if n in ("plead", "ask"):
        s = scene("c4a"); a = n == "plead"; bl = blinks(t, (21.3, 23.6, 28.9, 31.4), .24); tr = .8*np.sin(t*41)*max(0, w(91, 1.3)); z = t-21.4 if a else t-28.7
        post = lambda im, t: tear(tear(im, [(506, 412), (512, 455), (512, 520), (506, 585), (496, 618)], z/2.3, 3.4), [(322, 412), (318, 460), (322, 520), (344, 582)], (z-.9)/2.2, 3.2)
        f = s.frame(t, C((352, 640, 690, 0), (358, 620, 640, -.5)) if a else C((338, 618, 646, .4), (336, 600, 596, -.4)), [(1.5*w(92, .9)+tr, 2.2*br(2.)-2.5*mia+tr), (3.5*np.sin(t*1.7), 0), (0, 3*br(2.))], [bl, bl], mouth=.34+.74*mia, gain=lamp, shake=1.4, post=post); f = sweep(f, t, 22.6, 1.1, a=.6)
    if n == "shed":
        s = scene("c3a"); bl = blinks(t, (25.2,), .24)
        f = s.frame(t, C((400, 560, 560, 0), (372, 560, 500, -.4)), [(3*k+.8*w(71, .6), 1.5*br(2.6)), (1.6*np.sin(t*1.8), 0), (.6*w(72, 1.4), .9*w(73, 1.2))], [bl], mouth=.4, gain=lamp, tv=.15+.6*k, post=lambda im, t: glow(im, 520, 560, 95+40*k, (255, 176, 70), .30+.30*k))
    if n == "wheelman":
        s = scene("A"); bl = blinks(t, (27.7,), .3); f = s.frame(t, C((548, 372, 330, 0), (556, 362, 286, .3)), [(0, 1.5*br(3)), (6*np.sin(t*3), 0), (0, 0)], [bl, bl], gain=lamp, tv=t*1.1); f = sweep(f, t, 26.1, 1.3, a=.7)
    if n == "glass":
        s = scene("c4c"); bl = blinks(t, (37.45,), .2); f = s.frame(t, C((366, 610, 640, 0), (374, 585, 545, .3)), [(1.*w(93, .6)+3*k, 1.6*br(3)), (1.*w(94, 1.2), .9*w(95, 1.3))], [bl, bl*.8], mouth=.5+2.2*mia, gain=lamp, shake=.3, tr=rt(t)); warm = 0
        f = f+(np.array([190, 225, 255], F32)-f)*F32(.95*sm(38.95, 39.4, t)**1.5)
    if n == "memo":
        s = scene("d4"); g = sm(41.6, 42.6, t); warm = .5; r = 1-sm(39.4, 41.2, t)
        f = s.frame(t, C((330, 640, 690, 0), (350, 690, 520, -.5)), [(-26*r-7*g+.8*w(51, .8), -30*r-10*g+.8*w(52, .8)), (.8*w(53, .9), 1.2*w(54, .9)+2*g), (2*np.sin(t*1.5), 0)], shake=.4, tr=rt(t)*1.5, over=.10, post=lambda im, t: glow(glow(im, 370, 775, 24, (255, 248, 220), .9*np.exp(-((t-41.5)/.22)**2)), 415, 380, 210, (255, 196, 110), .10+.04*np.sin(t*2)))
        f = motes(f, t, 40, (255, 225, 160), .6, 150); f = f*F32([.94, .98, 1.03]); f = f+(np.array([190, 225, 255], F32)-f)*F32(max(1-sm(39.4, 40., t), sm(42.95, 43.4, t)**1.5))
    if n == "turn":
        s = scene("c5b"); bl = blinks(t, (44.1, 46.3), .4); f = s.frame(t, C((335, 560, 600, 0), (292, 505, 452, -.4)), [(.7*w(97, .5)-.6*tat, 1.6*br(3.6)+1.4*tat), (0, 2.2*br(3.6)), (2*np.sin(t*2.1), 0)], [bl, bl], mouth=.6+1.7*tat, gain=lamp, shake=.35, tr=rt(CUT["memo"]+3), tv=33, post=lambda im, t: tear(im, [(232, 484), (229, 510), (230, 550), (238, 585)], (t-45.3)/2.2, 2.3))
        f = f+(np.array([190, 225, 255], F32)-f)*F32(1-sm(43.4, 43.9, t))
    if n == "bye":
        s = scene("c6a"); td = blinks(t, (48.2, 50.3), .4); mb = blinks(t, (49.1,), .26); warm = .35
        def post(im, t):
            im = tear(im, [(238, 350), (232, 372), (228, 395)], (t-48.8)/1.6, 2.); im = tear(im, [(541, 448), (540, 480), (534, 520)], (t-48.2)/2.2, 2.2); q = np.exp(-((t-47.95)/.16)**2); return glow(glow(im, 358, 612, 16, (255, 250, 235), .8*q), 380, 330, 250, (255, 247, 232), .06+.05*k)
        f = s.frame(t, C((364, 620, 690, 0), (352, 570, 570, .3)), [(.8*w(98, .5)+1.2*tat, 1.8*br(3.5)+1.2*tat), (.7*w(99, .6), 1.6*br(3)), (.6*w(100, 1.2), 1.1*w(101, 1.1)-2*np.sin(np.pi*sm(47.7, 48.7, t)))], [td, mb], mouth=.7+1.*tat, shake=.25, post=post); f = motes(f, t, 34, (255, 244, 215), .6, 60); f = f+(255-f)*F32(max(1-sm(47.6, 47.95, t), .9*sm(50.7, 51., t)))
    if n == "door":
        s = scene("c2b"); p = sm(51., 53.3, t); warm = .2
        def post(im, t): im = im*(1-s.lola)+s.gone*s.lola; im = walker(im, t, 51., 53.4); return glow(im, 345, 480, 260, (255, 246, 226), .10+.22*p)
        f = s.frame(t, C((360, 630, 680, 0), (360, 590, 590, .3)), [(1.*w(61, .7), 1.5*br(2.6)), (0, 0)], post=post, shake=.35); f = motes(f, t, 46, (255, 240, 205), .75, 170); f = f+(255-f)*F32(.9*(1-sm(51., 51.4, t))); f = f*F32(1-sm(53.1, 53.5, t))
    if n == "empty":
        s = scene("d5"); a = 9*np.sin((t-56.7)*2.1)*sm(56.7, 57.6, t)+1.2*w(71, 1.5); warm = -.05; dim = 1-.18*sm(57.9, 58.4, t)
        f = s.frame(t, ease([(56., (300, 700, 470, 0)), (57.1, (330, 690, 520, .2)), (58.2, (360, 625, 690, 0)), (60.2, (366, 615, 660, .4))], t), [(6*np.sin(t*2.6)+2*w(34), 0), (3*np.sin(t*2.4), 1.*w(72, 2)), (3.4*np.sin(t*2.4+.5), 1.*w(73, 2))], gain=lamp*dim*(1+.4*np.exp(-(t-56)*5)), shake=1.3, tv=t*1.15, tr=t, post=lambda im, t: steer(im, a)); f = sweep(f, t, 57.2, 1.2, a=.5)
    return card(st.caption(Image.fromarray(grade(f, i, warm)[..., ::-1]), t), t)
def sound():
    n = int(D*SR); T = np.arange(n)/SR; v = st.track().astype(float); e = np.sqrt(np.convolve(v**2, np.ones(4800)/4800, "same")); act = e > e.max()*.12; duck = np.convolve((e > e.max()*.08).astype(float), np.ones(9600)/9600, "same"); cur = lambda *k: np.interp(T, *zip(*k))
    def room(x, d=1.2, w=.3, seed=2):
        h = np.random.default_rng(seed).normal(0, 1, int(d*SR))*np.exp(-np.arange(int(d*SR))/SR*5/d); h /= np.sqrt((h**2).sum()); L = len(x)+len(h); return np.concatenate([x, np.zeros(len(h))])*(1-w)+np.fft.irfft(np.fft.rfft(x, L)*np.fft.rfft(h, L), L)*w
    R = rain(D+1)[:n]; r1 = R*cur((0, .38), (3.15, .38), (3.25, .9), (6.15, .9), (6.25, 1.35), (10.5, 1.35), (10.65, .8), (RS, .8), (RS+.8, .06), (RS+1.1, 0), (53.4, 0), (54.5, .25), (55.9, .5), (56., 1), (60, 1)); r2 = R[::-1]*cur((0, 0), (RB, 0), (RB+.8, .75), (39.5, 1.1), (42.9, 1.1), (43.6, .12), (47, .05), (47.5, 0), (60, 0))*(1+.25*np.sin(6.283*.45*T))
    f0 = cur((0, 24), (10.6, 24), (13.6, 30), (21, 34), (24, 33), (28.6, 22), (31.9, 22), (RS+1, 17), (55, 17), (55.2, 22), (55.7, 44), (56.4, 36), (60, 46)); g = cur((0, 0), (3.2, 0), (3.6, .55), (6.2, .7), (10.6, .8), (13.6, .95), (24, 1), (28, .55), (31.9, .5), (RS+.8, .08), (47, .05), (47.6, 0), (55.1, 0), (55.3, 1.5), (56, 1.2), (60, 1.5))
    ph = 6.283*np.cumsum(f0*(1+.03*slow(n, 5, .6)+.006*slow(n, 6, 9)))/SR; en = sum(np.sin(ph*k+k*k)*a for k, a in ((1, .5), (2, 1), (3, .55), (4, .7), (6, .35), (8, .25), (10, .13), (12, .1)))*(1+.22*np.sin(ph/2)); en = en/np.sqrt((en**2).mean())*.85+.4*band(n, 60, 260, 7)
    f = np.zeros(n); A = lambda x, at, q: add(f, x, at, q)
    def chime(fs, d, q=2.2): t = np.arange(int(d*SR))/SR; return room(sum(np.sin(6.283*x*t+i)*np.exp(-t*q)*np.minimum(t/.01, 1)*(t > i*.11)/(1+i*.3) for i, x in enumerate(fs)), 2.2, .55)
    A(hit(1.4), 0., .085); A(hit(1.6), 1.62, .06)
    for x in (.9, 2.55): t = np.arange(int(.11*SR))/SR; A(np.sin(6.283*988*t)*np.minimum(1, np.minimum(t, .11-t)/.008), x, .010)
    for x, d in ((3.42, .16), (3.72, .5)): t = np.arange(int(d*SR))/SR; A(room(sum(np.tanh(1.8*np.sin(6.283*z*t)) for z in (415, 523))*np.minimum(1, np.minimum(t, d-t)/.012), 1.5, .45), x, .050)
    for k, x in enumerate(np.arange(6.2, 7.5, .3)): A(band(int(.16*SR), 250, 3800, 70+k)*np.exp(-np.arange(int(.16*SR))/SR*28), x, .030)      # wet running steps
    t = np.arange(int(.4*SR))/SR; A(room(sum(np.sin(6.283*z*t)*np.exp(-t*q) for z, q in ((180, 18), (410, 26), (760, 34))), .5, .25), 7.35, .030)      # hand on the steel bar
    A(hit(1.), 10.62, .07); A(rustle(.5, 13), 13.7, .012); A(hit(1.4), 21.02, .06); w = band(int(1.1*SR), 200, 1500, 21)*np.sin(np.linspace(0, np.pi, int(1.1*SR)))**2; A(w, 16.3, .012); A(w, 22.7, .014); A(w, 26.2, .014)
    A(chime((659, 988), 2.4), 24.25, .008); A(hit(2.6), RS+.7, .10); w = band(int(1.2*SR), 250, 3200, 22)*np.linspace(0, 1, int(1.2*SR))**3; A(w, 38.2, .020); A(hit(2.2), 39.4, .055)
    pad = lambda fs, d: (lambda t: room(sum(np.sin(6.283*x*(1+.0015*np.sin(t*2+i))*t+i) for i, x in enumerate(fs))*np.sin(np.pi*t/d)**1.2, 1.5, .5))(np.arange(int(d*SR))/SR)
    A(pad((220, 262, 330, 440), 4.6), 39.2, .0060); A(coin(2), 41.45, .024); A(chime((1318, 1976, 2637), 2), 41.5, .010); A(hit(2.6), 44.85, .085); A(pad((262, 330, 392, 523), 6.4), 47.3, .0066); A(coin(3, .4, .9), 47.95, .020); A(rustle(.4, 15), 47.8, .010)
    for k in range(4): t = np.arange(int(.12*SR))/SR; A(np.sin(6.283*95*t)*np.exp(-t*30), 51.25+k*.5, .035*(1-k*.2))      # footsteps going away
    A(chime((988, 1319, 1568, 1976, 2637), 2.8, 1.3), 52.1, .012); A(band(int(.7*SR), 90, 500, 81)*np.exp(-np.arange(int(.7*SR))/SR*7), 55.2, .055); A(hit(2.2), 55.98, .12)
    r = np.random.default_rng(9)
    for x in np.arange(56.8, 59.4, .47): t = np.arange(int(.2*SR))/SR; A(np.sin(6.283*(330+60*np.sin(t*18))*t)*np.sin(np.pi*t/.2)**2, x+r.uniform(-.06, .06), .008)      # the wheel creaks
    t = np.arange(int(2.*SR))/SR; A(room(sum(np.sin(6.283*z*t)*a for z, a in ((110, 1), (164.8, .6), (174.6, .5), (220, .3)))*np.minimum(t/.03, 1)*np.exp(-t*1.4), 1.6, .4), 58., .020)
    t = np.arange(int(.32*SR))/SR; th = np.sin(6.283*(62*t-28*t*t))*np.exp(-t*13)*np.minimum(t/.004, 1)
    for x in (2.35, 2.6, 12.5, 12.75, 13.2, 13.45, 57.3, 57.55, 58.6, 58.85, 59.5): A(th, x, .065)
    bed = ((r1+r2)*.0125+en*.0095*g)*(1-.3*duck)+band(n, 150, 2500, 41, -.3)*.0022; o = v+bed+f; o[-2400:] *= np.linspace(1, 0, 2400); db = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9); print("voice %.1f  bed under voice %.1f  effects under voice %.1f dB" % (db(v[act]), db(bed[act]), db(f[act]))); o.astype(F32).tofile(f"{TMP}/a.f32")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", f"{TMP}/a.f32", "-af", "volume=10.4dB,alimiter=limit=0.82:level=disabled:release=80", "-ar", "48000", "-ac", "2", f"{TMP}/a.wav"], check=True)
    print(subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{TMP}/a.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr[-420:])
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "masks":
        for n in ("d1", "d2", "d3", "d5"): s = mk(n); g = s.im*(1-s.glass*.6)+np.array([255, 0, 255])*s.glass*.6; cv2.imwrite(f"{TMP}/m_{n}.jpg", cv2.resize(np.hstack([g, s.plate]).astype(np.uint8), None, fx=.26, fy=.26))
    if c == "still":
        for t in map(float, sys.argv[2:]): shot(t, int(round(t*FPS))).save(f"{TMP}/s{t:05.2f}.jpg", quality=92)
    if c == "part":
        n, m = int(sys.argv[2]), int(sys.argv[3])
        for b in ([int(x) for x in sys.argv[4].split(",")][n::m] if len(sys.argv) > 4 else range(n, 30, m)):
            p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-threads", "1", "-pix_fmt", "yuv420p", f"{TMP}/p{b:03d}.mp4"], stdin=subprocess.PIPE)
            for i in range(b*60, b*60+60): p.stdin.write(np.asarray(shot(i/FPS, i)).tobytes())
            p.stdin.close(); assert p.wait() == 0
    if c == "sound": sound()
    if c == "join":
        ps = [f"{TMP}/p{b:03d}.mp4" for b in range(30)]; assert all(map(os.path.exists, ps)); open(f"{TMP}/l", "w").write("".join(f"file '{p}'\n" for p in ps))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{TMP}/l", "-i", f"{TMP}/a.wav", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", "60", "-movflags", "+faststart", f"{H}/../out/{sys.argv[2]}.mp4"], check=True)
