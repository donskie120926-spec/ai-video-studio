"""Episode 4: Sino ang Kasama Ko? 60 s. python3 episode4.py [masks | still T... | part N M [blocks] | sound | join NAME]"""
import os, sys, subprocess, json
H = os.path.dirname(os.path.abspath(__file__)); TMP = os.environ.get("OUT", "/tmp/claude-0/s/336841729364/scratchpad/ep4"); os.environ["OUT"] = TMP; os.makedirs(TMP, exist_ok=True); sys.path.insert(0, f"{H}/../../03-sino-ang-magmamaneho/anim")
import episode3 as e3
from episode3 import *
H = os.path.dirname(os.path.abspath(__file__)); engine.FINALS.insert(0, f"{H}/../frames/final")
CUT = dict(hook=0, win=3.2, fog=6.3, deny=7.8, asked=9.8, why=12.9, blame=15.9, road=19.4, memo=23.4, helm=28.1, flash=30.7, know=31.6, home=35.6, hosp=39.6, dread=46.8, boy=51.2, brake=56., boy2=57.2, end=60.); NAMES = list(CUT)
M, E_, B_ = "mia_A", "elias_A", "bata_B"
VO = [(M, .1, 2.15, .45, "mia"), (E_, .1, 2.6, 3.65, "elias"), (M, 3.46, 4.8, 8.25, "mia"), (E_, 3.62, 6.3, 10.05, "elias"), (M, 5.94, 8.22, 13.3, "mia"), (E_, 7.16, 9.3, 16.4, "elias"), (E_, 10.44, 12.9, 25.3, "elias"), (M, 9.72, 12.35, 32.2, "mia"),
      (E_, 13.7, 16.35, 36.3, "elias"), (M, 13.56, 17.32, 41.9, "mia"), (E_, 16.98, 19.96, 47.5, "elias"), (B_, .04, 1.08, 54.6, "bata")]
st.TAKES = f"{H}/../audio/takes"; st.WT = json.load(open(f"{H}/../audio/word_timings.json")); st.VO = VO
st.GROUPS = {(M, .1): [4, 3], (E_, .1): [4, 3], (E_, 3.62): [2, 3], (M, 5.94): [3, 2], (E_, 7.16): [3, 4], (E_, 10.44): [5, 3], (M, 9.72): [1, 2], (E_, 13.7): [3, 3], (M, 13.56): [1, 3], (E_, 16.98): [3, 4]}
st.KEY = {"pangalan", "helmet", "gabing", "kilala.", "Hiniling", "makalimutan", "sisihin", "na.", "Elias...", "kababata", "nakauwi.", "buhay", "makakabalik.", "po!"}; st.CAPS = st.caps()
RS, RB = 20.4, 21.7                    # the rain stops, runs backwards, then hangs in the air until the hospital
def rt(t):
    if t < RS or t > 46: return t
    if t < RS+1.1: q = t-RS; return RS+q-q*q/2.2
    if t < RB: return RS+.55
    if t < 24: q = t-RB; return RS+.55-(q*q/2 if q < .9 else .405+(q-.9)*.9)
    return RS-1+.02*(t-24)
W1 = [[(0, 247), (48, 266), (50, 506), (32, 520), (0, 536)], [(73, 284), (138, 310), (136, 478), (72, 498)], [(190, 302), (238, 300), (248, 480), (188, 480)], [(253, 272), (262, 260), (452, 259), (463, 270), (463, 481), (253, 482)], [(476, 300), (530, 300), (538, 314), (538, 480), (476, 480)], [(579, 302), (640, 276), (640, 486), (612, 476), (579, 452)], [(667, 264), (720, 236), (720, 532), (676, 510), (667, 498)]]
def mk4(n):
    if n == "f0": return Scene("f0", mode="still", rain=0, blobs=[(395, 430, 175, 300), (450, 760, 120, 110), (110, 660, 60, 90)], eyes=[(330, 355, 18.5, -6, 8, 7.5, 7, .9), (409, 341, 21, -7, 7.5, 8, 7, .9)])
    if n == "f1": return Scene("f1", windows=W1, occ=[[(80, 390), (310, 390), (310, 530), (80, 530)], [(410, 318), (612, 318), (612, 530), (410, 530)]], hide=[[(84, 392), (304, 392), (304, 530), (84, 530)], [(414, 322), (608, 322), (608, 530), (414, 530)]], vp=(362, 418), flow=-1, speed=.9, blobs=[(515, 610, 180, 350), (195, 640, 160, 330), (158, 810, 95, 90)],
        eyes=[(482.5, 466, 16, 0, 5.5, 5.5, 7, .8), (548.5, 464.5, 16, -4, 5.5, 5., 7, .8), (217, 514, 16, -24, 8.5, 8, 6, .8), (266.5, 508, 8, -14, 9, 8.5, 5, .7)], mouth=(252.5, 565, 11.5, -29, 3.2, 4.2, 26))
    if n == "f2": return Scene("f2", mode="still", rain=0, blobs=[(110, 420, 200, 340), (600, 720, 130, 420), (600, 250, 100, 120)], eyes=[(462.5, 595, 13, 32, 9, 7, 5, .7)])
    if n == "f3": return Scene("f3", mode="still", rain=0, blobs=[(235, 420, 110, 230), (430, 810, 190, 120), (50, 620, 90, 480)], eyes=[(236, 357, 17.5, -5, 10, 11, 6, .8), (294.5, 362, 12.5, -10, 9.5, 10, 6, .8)], mouth=(254, 415.5, 14, -6, 4.8, 4.2, 25))
    if n == "f4": return Scene("f4", mode="still", windows=[[(0, 0), (720, 0), (720, 1275), (0, 1275)]], solid=[[(136, 400), (400, 220), (720, 150), (720, 1000), (320, 1000), (262, 900), (262, 640), (200, 500), (195, 440)]], rain=1., blobs=[(355, 640, 95, 260), (235, 490, 55, 90), (110, 560, 120, 130), (560, 90, 180, 110)],
        eyes=[(335, 577, 7.6, 0, 8.2, 8, 5, .6), (377.5, 577, 9.4, 4, 9.5, 9, 5, .6)], mouth=(350.5, 605.5, 7.2, 4, 2.6, 3.2, 21))
def scene(n):
    if n[0] != "f": return e3.scene(n)
    if n not in S:
        while len(S) > 2: S.pop(next(iter(S)))
        S[n] = mk4(n); S[n].paint = True
    return S[n]
def jawopen(im, g):                    # the memory: his smile in profile opens from the corner (172, 486)
    if g < .2: return im
    x0, y0, x1, y1 = [int(v*K) for v in (150, 455, 262, 575)]; Y, X = np.mgrid[y0:y1, x0:x1].astype(F32)/K; lip = 488+(X-174)*.714; dx = np.clip((X-170)/27, 0, 1); front = 1-sm(199, 209, X); m = g*dx*front; d = Y-lip
    low = 1-sm(28, 62, d); s = np.where(d > 0, np.maximum(d-m*low, 0), d); p = cv2.remap(im, (X*K).astype(F32), ((lip+s)*K).astype(F32), cv2.INTER_LINEAR)
    gap = np.clip(np.minimum(d, m-d)*1.6+.35, 0, 1)*(X > 171)*(1-sm(194, 197, X))*np.clip(m, 0, 1); gap = cv2.GaussianBlur(gap.astype(F32), (0, 0), .8)[..., None]; im[y0:y1, x0:x1] = p*(1-gap)+np.array([38, 30, 72], F32)*gap; return im
def card(im, t):
    p = sm(58.0, 58.35, t)
    if p <= 0: return im
    o = im.copy(); d = ImageDraw.Draw(o); F = lambda n: ImageFont.truetype(FONT, n); y = int(14*(1-p)); k = dict(anchor="mm", stroke_fill=(12, 14, 22))
    d.text((OW/2, 1420+y), "ITUTULOY...", font=F(132), fill=(255, 205, 60), stroke_width=10, **k); d.text((OW/2, 1548+y), "Episode 5", font=F(62), fill="white", stroke_width=7, **k); d.text((OW/2, 1636+y), "Ang Unang Pasahero", font=F(74), fill="white", stroke_width=8, **k); return Image.blend(im, o, float(p))
OP = {}
def op(w, i):
    if w not in OP: OP[w] = st.openness(w)
    return OP[w][i]
CW = (240, 232, 214)
def shot(t, i):
    n = next(a for a, b in zip(NAMES, NAMES[1:]) if CUT[a] <= t < CUT[b]); u = t-CUT[n]; L = CUT[NAMES[NAMES.index(n)+1]]-CUT[n]; k = u/L; w = lambda s, f=1.: wob(t, s, f); br = lambda p, q=0: np.sin(t*2*np.pi/p+q); C = lambda a, b: ease([(0, a), (1, b)], k)
    mia, eli, bata = (op(x, i) for x in ("mia", "elias", "bata")); lamp = 1+.018*w(21, 2.2)-.05*max(0, w(22, 3)-.75); warm = .45+.4*w(23, .4)
    if n in ("hook", "win"):
        s = scene("f0"); a = n == "hook"; g = 1.2+7.2*eli if eli > .05 and not a else 0; bl = blinks(t, (2.75, 4.9, 6.05), .28); warm = .1; gl = np.exp(-((t-.5)/.35)**2)
        cam = ease([(0, (424, 752, 190, 9)), (1.1, (418, 758, 236, 5)), (2.3, (400, 740, 330, 1)), (3.2, (374, 660, 560, 0))], t) if a else C((374, 500, 430, 0), (374, 545, 505, 0))
        f = s.frame(t, cam, [(.8*w(97, .5)+.8*eli, 1.6*br(3.4)+.8*eli), (.5*w(98), 1.3*br(3.4, .5)), (.4*w(99), .4*w(100))], [bl, bl], gain=lamp*(1+.35*np.exp(-t*6)), shake=.5, post=lambda im, t: glow(glow(talk(im, 381, 419, 31, -10.6, 2.2, g, 46), 436, 748, 60, (255, 240, 210), .22*gl), 238, 210, 190, (255, 206, 130), .07+.02*np.sin(t*2)))
        x = np.arange(OW)/OW; hz = np.interp(np.arange(OH)/OH, [0, .3, .62, 1], [.14, .02, .03, .2])[:, None]*(1+.5*np.sin(6.283*(x*1.1-t*.09))+.3*np.sin(6.283*(x*2.3+t*.06)+1))[None]*(.35 if a and t < 2 else 1); f = f+(np.array([205, 190, 176], F32)-f)*hz[..., None].astype(F32)
    if n == "fog": f = fogjeep(scene("c6x"), t, C((330, 700, 600, 0), (310, 712, 500, .3)), 6.5, 1.); warm = -.1
    if n in ("deny", "asked", "why", "blame", "home", "dread", "brake"):
        s = scene("f1"); still_ = n == "home"; dr = n == "dread"; j = np.exp(-max(0, t-56.15)*4.5)*(t >= 56.15)
        eb = blinks(t, (11.5, 14.6, 18.6, 36.1, 38.9, 47.2, 50.7), .3); mb = blinks(t, (9.6, 12.2, 15.7, 18.9, 57.0), .26); g = 1.1+7.*eli if eli > .05 else 0
        cam = {"deny": lambda: C((214, 640, 460, 0), (218, 615, 420, .2)), "asked": lambda: C((500, 575, 480, 0), (508, 555, 420, 0)), "why": lambda: C((362, 640, 690, 0), (350, 640, 640, -.3)), "blame": lambda: C((506, 560, 440, 0), (514, 530, 350, .2)),
               "home": lambda: C((512, 560, 460, 0), (518, 520, 340, 0)), "dread": lambda: ease([(46.8, (518, 520, 330, 0)), (48.8, (516, 535, 400, .8)), (51.2, (470, 600, 590, 1.6))], t), "brake": lambda: C((362, 620, 680, 1.4), (362, 600, 620, 0))}[n]()
        def post(im, t):
            im = talk(im, 519, 528.6, 22, -1, -1., g, 33)
            if n == "home": im = tear(im, [(548, 472), (550, 495), (549, 520), (543, 545)], (t-37.6)/2., 2.2)
            if n == "why": im = tear(im, [(212, 524), (211, 545), (214, 566)], (t-14.2)/1.8, 2.2)
            if n == "blame": im = tear(im, [(480, 473), (479, 498), (482, 525)], (t-17.6)/2., 2.)
            return im if not still_ else glow(im, 360, 340, 300, (255, 244, 220), .25*sm(37.5, 39.6, t))
        f = s.frame(t, cam, [(.6*w(41, .5)-3*j, 1.5*br(3.4)+.9*eli+10*j), (.8*w(42, .7)-4*j, 1.6*br(2.4, 1)-1.3*mia+14*j), (.5*w(43)-3*j, 1.3*br(2.4, 1)+6*j)], [eb, eb, mb, mb], mouth=min(1.15, .35+.85*mia), gain=lamp*(1-.16*max(0, np.sin(t*37))*(dr and 46.9 < t < 47.6)), shake=.35 if still_ else 1.+1.2*dr+4*j, tr=rt(t), tv=60. if still_ else t if n != "brake" else 80+1.2*(1-np.exp(-max(0, t-56)*3)), post=post)
        if n == "deny": f = f*F32(sm(7.8, 8., t))
        if n in ("asked", "blame"): f = sweep(f, t, CUT[n]+.9, 1.2, a=.5)
        if n == "why": f = sweep(f, t, 15.2, .9, a=.5)
        if still_: f = motes(f, t, 26, (255, 240, 205), .5*float(sm(36, 38, t)), 60); f = white(f, max(1-sm(35.6, 35.9, t), sm(39., 39.6, t)**1.4), CW)
        if dr: warm -= .55*sm(46.8, 48.5, t)
        if n == "brake": f = sweep(f, t, 56.05, .8, c=(255, 214, 140), a=.9)
    if n == "road":
        s = scene("c5a"); warm = -.35; fl = .75+.25*np.sin(t*9)*(t < RS)
        def post(im, t): im = glow(im, 254, 681, 16, (225, 235, 255), .7*fl); return glow(im, 350, 730, 110+60*sm(21.6, 23.4, t), (190, 205, 235), .12*fl+.5*sm(21.8, 23.4, t))
        f = s.frame(t, ease([(19.4, (420, 560, 580, 1.2)), (23.4, (390, 650, 560, -.6))], t), [(1.5*np.sin(t*2.2)*(1-sm(RS, RS+1, t)), 0)], shake=1.2*(1-.8*sm(RS, RS+1, t)), tr=rt(t), post=post, gain=1.12); f = white(f, sm(22.7, 23.4, t)**1.5, (255, 226, 178))
    if n in ("memo", "helm"):
        s = scene("f2"); warm = .55; bl = blinks(t, (24.9, 27.95), .26); g = 1.2+8.5*eli if eli > .05 else 0; fk = 1+.03*w(31, 2.5)
        cam = ease([(23.4, (350, 560, 680, 0)), (25.4, (330, 540, 610, 0)), (28.1, (300, 545, 520, -.4))], t) if n == "memo" else ease([(28.1, (500, 585, 470, .3)), (30.7, (560, 560, 330, .8))], t)
        f = s.frame(t, cam, [(.8*w(51, .5)+.6*eli, 1.4*br(3.2)+.5*eli), (.6*w(52, .5), 1.3*br(3.2, .4)), (2*np.sin(t*1.3), 0)], [bl], shake=.35, post=lambda im, t: glow(glow(jawopen(im, g), 358, 116, 150, (255, 170, 80), .20*fk), 628, 528, 70, (255, 240, 210), .20*np.exp(-((t-29.6)/.5)**2)))
        f = motes(f, t, 44, (255, 214, 140), .65, 40)*F32([.96, .99, 1.03]); f = white(f, max(1-sm(23.4, 24., t), sm(30.2, 30.7, t)**2), (255, 236, 200))
    if n == "flash":                   # the headlight, then nothing
        q = float(1-sm(30.72, 31.5, t)); x = np.exp(-(((X0-OW/2)/(OW*(.25+.9*q)))**2+((Y0-OH*.45)/(OH*(.18+.7*q)))**2)); f = (x[..., None]*np.array([236, 244, 255], F32)*F32(min(1, q*1.6))).astype(F32); warm = 0
    if n == "know":
        s = scene("c4a"); bl = max(blinks(t, (32.0, 35.1), .3), .35*sm(33.6, 34.2, t)*(1-sm(34.9, 35.2, t))); tr = .8*np.sin(t*41)*max(0, w(91, 1.3))
        f = s.frame(t, C((352, 640, 690, 0), (356, 600, 560, -.5)), [(1.2*w(92, .9)+tr, 2.2*br(1.9)-2.*mia+tr), (.5*np.sin(t*1.7), 0), (0, 3*br(2.))], [bl, bl], mouth=.30+.62*mia, gain=lamp, shake=.6, tr=rt(t), tv=60., post=lambda im, t: tear(tear(im, [(506, 412), (512, 455), (512, 520), (506, 585), (496, 618)], (t-32.6)/2.3, 3.4), [(322, 412), (318, 460), (322, 520), (344, 582)], (t-33.4)/2.1, 3.2)); f = f*F32(sm(31.6, 32.1, t)); f = white(f, sm(35.35, 35.6, t)**1.5, CW)
    if n == "hosp":
        s = scene("f3"); warm = .4; bl = blinks(t, (40.6, 43.3, 45.9), .24); sob = .7*np.sin(t*15)*max(0, .2+w(102, 1.1)); gp = np.exp(-((t-42.3)/.35)**2); bp = max(np.exp(-((t-x-.05)/.1)**2) for x in BEEP)
        def post(im, t):
            im = tear(im, [(224, 372), (221, 390), (219, 408), (224, 430)], (t-41.)/1.9, 2.2); im = tear(im, [(296, 376), (294, 395), (287, 418)], (t-44.)/1.8, 2.1); return glow(glow(im, 344, 602, 34, (110, 255, 150), .06+.42*bp), 300, 320, 240, (255, 248, 226), .10+.03*np.sin(t*1.3))
        cam = ease([(39.6, (262, 430, 420, 0)), (41.6, (268, 415, 390, 0)), (43.3, (330, 470, 540, 0)), (44.5, (372, 560, 680, 0)), (45.4, (450, 640, 520, .4)), (46.8, (505, 665, 400, .6))], t)
        f = s.frame(t, cam, [(.7*w(42, .6)+sob*.4, 1.6*br(2.4, 1)+sob-3*gp-1.*mia), (.2*w(43, .4), 2.4*br(4.2)), (2.2*np.sin(t*1.1)+1.2*w(44, .5), 0)], [bl, bl], mouth=min(1.35, .45+.8*mia+.25*gp), shake=.4, post=post); f = motes(f, t, 26, (255, 240, 200), .5, 25); f = white(f, 1-sm(39.6, 40.2, t), CW)
    if n in ("boy", "boy2"):
        s = scene("f4"); warm = .1; bl = blinks(t, (52.9, 54.2, 57.9, 59.3), .22); hl = sm(54.9, 56., t) if n == "boy" else 1-.25*sm(58, 59, t); sp = np.exp(-((t-51.9)/.3)**2)+.8*np.exp(-((t-54.75)/.3)**2)+.8*np.exp(-((t-57.6)/.3)**2); wv = 5*np.sin((t-54.5)*7)*np.exp(-abs(t-55.1)*1.6)
        cam = ease([(51.2, (232, 500, 250, -1)), (52.4, (240, 505, 270, 0)), (53.9, (330, 580, 470, 0)), (56., (350, 610, 520, 0))], t) if n == "boy" else ease([(57.2, (352, 620, 560, 0)), (60, (356, 650, 690, 0))], t)
        def post(im, t):
            im = glow(im, 222, 465, 26, (255, 250, 230), .85*sp); im = glow(im, 535, 432, 150, (255, 190, 90), .16+.03*w(33, 2.4)); return glow(im, 200, 900, 330, (255, 232, 180), .30*hl)
        f = s.frame(t, cam, [(.5*w(61, .6), 1.*br(2.8)), (wv+.6*w(62), 1.5*br(2.8)+.5*wv), (2.5*np.sin(t*1.6), 0), (3*np.sin(t*1.3), 1.5*np.sin(t*1.9))], [bl, bl], mouth=min(1.7, .5+1.3*bata), shake=.5, post=post, gain=1+.10*hl)
        if n == "boy": f = f*F32(sm(51.2, 51.5, t))
        f = f*F32(1-.10*sm(58., 58.4, t))
    return card(caption(Image.fromarray(grade(f, i, warm)[..., ::-1]), t), t)
BEEP = (40.1, 41.15, 42.2, 43.25, 44.3, 45.35, 46.4)
def sound():
    n = int(D*SR); T = np.arange(n)/SR; v = st.track().astype(float); e = np.sqrt(np.convolve(v**2, np.ones(4800)/4800, "same")); act = e > e.max()*.12; duck = np.convolve((e > e.max()*.08).astype(float), np.ones(9600)/9600, "same"); cur = lambda *k: np.interp(T, *zip(*k))
    def room(x, d=1.2, w=.3, seed=2):
        h = np.random.default_rng(seed).normal(0, 1, int(d*SR))*np.exp(-np.arange(int(d*SR))/SR*5/d); h /= np.sqrt((h**2).sum()); L = len(x)+len(h); return np.concatenate([x, np.zeros(len(h))])*(1-w)+np.fft.irfft(np.fft.rfft(x, L)*np.fft.rfft(h, L), L)*w
    R = rain(D+1)[:n]; r1 = R*cur((0, .12), (6.3, .15), (7.6, .3), (7.8, .9), (19.3, .9), (19.4, 1.25), (RS, 1.2), (RS+.8, .08), (RS+1.1, 0), (46.7, 0), (46.9, .9), (51.1, .9), (51.3, 1.1), (60, 1.)); r2 = R[::-1]*cur((0, 0), (RB, 0), (RB+.6, .7), (23.1, 1.1), (23.4, 0), (60, 0))*(1+.25*np.sin(6.283*.45*T))
    f0 = cur((0, 22), (6.3, 22), (7.8, 25), (9., 31), (13, 28), (16, 27), (19, 24), (46.8, 27), (51, 36), (55., 40), (56.1, 34), (56.7, 18), (60, 20)); g = cur((0, .55), (3.2, .7), (6.3, .9), (7.8, .8), (19.2, .8), (19.5, .25), (20.6, 0), (46.7, 0), (46.9, .9), (51.1, 1.2), (51.3, .15), (54., .5), (56., 1.5), (56.8, .8), (60, .6))
    ph = 6.283*np.cumsum(f0*(1+.03*slow(n, 5, .6)+.006*slow(n, 6, 9)))/SR; en = sum(np.sin(ph*k+k*k)*a for k, a in ((1, .5), (2, 1), (3, .55), (4, .7), (6, .35), (8, .25), (10, .13), (12, .1)))*(1+.22*np.sin(ph/2)); en = en/np.sqrt((en**2).mean())*.85+.4*band(n, 60, 260, 7)
    f = np.zeros(n); A = lambda x, at, q: add(f, x, at, q)
    def chime(fs, d, q=2.2): t = np.arange(int(d*SR))/SR; return room(sum(np.sin(6.283*x*t+i)*np.exp(-t*q)*np.minimum(t/.01, 1)*(t > i*.11)/(1+i*.3) for i, x in enumerate(fs)), 2.2, .55)
    def whoosh(d, seed, lo=200, hi=1500): return band(int(d*SR), lo, hi, seed)*np.sin(np.linspace(0, np.pi, int(d*SR)))**2
    def rise(d, seed): return band(int(d*SR), 250, 3200, seed)*np.linspace(0, 1, int(d*SR))**3
    pad = lambda fs, d: (lambda t: room(sum(np.sin(6.283*x*(1+.0015*np.sin(t*2+i))*t+i) for i, x in enumerate(fs))*np.sin(np.pi*t/d)**1.2, 1.5, .5))(np.arange(int(d*SR))/SR)
    r = np.random.default_rng(9); A(hit(2.2), 0., .11); A(chime((988, 1319), 1.8), .15, .007); A(whoosh(1., 21), 2.2, .012); A(pad((196, 233, 294, 392), 6.), .3, .0045)
    for x, d in ((6.48, .16), (6.8, .5)): t = np.arange(int(d*SR))/SR; A(room(sum(np.tanh(1.8*np.sin(6.283*z*t)) for z in (415, 523))*np.minimum(1, np.minimum(t, d-t)/.012), 1.5, .45), x, .045)      # horn
    A(hit(1.2), 7.8, .05); A(rustle(.5, 13), 7.9, .012); A(hit(1.8), 9.72, .05); A(whoosh(1.1, 24), 10.7, .012); A(rustle(.4, 14), 12.95, .010); A(whoosh(.9, 25), 15.2, .012); A(whoosh(1.1, 26), 16.8, .011); A(pad((220, 262, 330, 440), 7.), 12.6, .0045)
    A(hit(2.4), 19.4, .10); A(hit(1.4), RS, .06); A(rise(1.6, 30), 21.8, .020)
    A(pad((262, 330, 392, 523), 8.), 23.3, .0080); A(chime((1318, 1568, 1976, 2637), 2.4, 1.5), 23.6, .008); A(rustle(.5, 15), 24.2, .012); A(rustle(.4, 16), 27.9, .010); A(chime((1976, 2637), 2.), 29.4, .007)
    t = np.arange(int(8*SR))/SR; cr = np.sin(6.283*4300*t)*(np.sin(6.283*13*t) > .2)*(np.sin(6.283*.9*t) > -.2); A(np.convolve(cr, np.ones(60)/60, "same")*np.minimum(1, np.minimum(t, 7.2-np.minimum(t, 7.2))/.8), 23.5, .020)      # crickets
    A(rise(1.1, 31), 29.6, .030); t = np.arange(int(.4*SR))/SR; A(room(np.sin(6.283*(2150*t-700*t*t))*np.sin(np.pi*t/.4)**1.5, .8), 30.35, .010); A(hit(2.6), 30.7, .15)
    A(pad((165, 196, 247, 330), 5.), 31.7, .0058); A(pad((262, 330, 392, 523), 5.), 35.5, .0066); A(chime((988, 1319, 1568, 1976), 2.6, 1.3), 38.6, .009)
    for x in BEEP: t = np.arange(int(.11*SR))/SR; A(np.sin(6.283*988*t)*np.minimum(1, np.minimum(t, .11-t)/.008), x, .013)      # his heart still beats
    A(rustle(.7, 17), 39.75, .022); A(whoosh(.8, 27), 39.7, .012); A(pad((196, 262, 330, 392), 6.4), 40.6, .0052)
    A(hit(2.4), 46.8, .12); A(pad((147, 175, 220), 4.6), 46.9, .0060); t = np.arange(int(.5*SR))/SR; A(np.sign(np.sin(6.283*60*t))*band(len(t), 800, 5000, 77)*np.exp(-t*4), 46.95, .012)
    A(hit(1.6), 51.2, .06); A(chime((1318, 1976, 2637), 2.2), 51.8, .010); A(pad((262, 311, 392), 5.), 51.4, .0045); A(rise(1.1, 32), 55., .016)
    t = np.arange(int(.75*SR))/SR; A(room(np.sin(6.283*(1900*t-520*t*t)+1.5*np.sin(6.283*31*t))*np.sin(np.pi*t/.75)**1.2, .7, .3), 56.0, .012); A(hit(1.4), 56.15, .10); A(band(int(.9*SR), 1500, 7000, 82)*np.exp(-np.arange(int(.9*SR))/SR*5), 56.95, .014)      # brakes, then the air goes out
    A(chime((1318, 1976), 2.), 57.55, .007); A(hit(2.4), 58., .11); t = np.arange(int(1.9*SR))/SR; A(room(sum(np.sin(6.283*z*t)*a for z, a in ((110, 1), (164.8, .6), (174.6, .5), (220, .3)))*np.minimum(t/.03, 1)*np.exp(-t*1.4), 1.6, .4), 58., .018)
    t = np.arange(int(.32*SR))/SR; th = np.sin(6.283*(62*t-28*t*t))*np.exp(-t*13)*np.minimum(t/.004, 1)
    for x in (2.6, 2.85, 21.2, 21.45, 22.2, 22.45, 31.1, 31.35, 35.0, 35.25, 50.55, 50.8, 57.3, 57.55, 58.8, 59.05): A(th, x, .065)      # heartbeat
    tone = band(n, 150, 2500, 41, -.3)*.0030*cur((0, .9), (7.8, .5), (39.4, .5), (39.8, 1), (46.7, 1), (46.9, .5), (60, .7)); bed = ((r1+r2)*.0125+en*.0095*g)*(1-.35*duck)+tone; o = v+bed+f; o[-2400:] *= np.linspace(1, 0, 2400); db = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9); print("voice %.1f  bed under voice %.1f  effects under voice %.1f dB" % (db(v[act]), db(bed[act]), db(f[act]))); o.astype(F32).tofile(f"{TMP}/a.f32")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", f"{TMP}/a.f32", "-af", f"volume={os.environ.get('GAIN', '10.4')}dB,alimiter=limit=0.82:level=disabled:release=80", "-ar", "48000", "-ac", "2", f"{TMP}/a.wav"], check=True)
    print(subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{TMP}/a.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr[-420:])
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "masks": s = mk4("f1"); g = s.im*(1-s.glass*.6)+np.array([255, 0, 255])*s.glass*.6; cv2.imwrite(f"{TMP}/m_f1.jpg", cv2.resize(np.hstack([g, s.plate]).astype(np.uint8)[:1300], None, fx=.45, fy=.45))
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
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{TMP}/l", "-i", f"{TMP}/a.wav", "-c:v", "libx264", "-crf", "21", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", "60", "-movflags", "+faststart", f"{H}/../out/{sys.argv[2]}.mp4"], check=True)
