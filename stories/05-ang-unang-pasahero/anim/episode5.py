"""Episode 5: Ang Unang Pasahero, the end of season 1. 60 s. python3 episode5.py [still T... | part N M [blocks] | sound | join NAME]"""
import os, sys, subprocess, json
H = os.path.dirname(os.path.abspath(__file__)); TMP = os.environ.get("OUT", "/tmp/claude-0/s/336841729364/scratchpad/ep5"); os.environ["OUT"] = TMP; os.makedirs(TMP, exist_ok=True); sys.path.insert(0, f"{H}/../../04-sino-ang-kasama-ko/anim")
import episode4 as e4
from episode4 import *
H = os.path.dirname(os.path.abspath(__file__)); engine.FINALS.insert(0, f"{H}/../frames/final")
CUT = dict(hook=0, shout=.7, step=2.2, board=3.4, ask=5.2, bata=7.6, ghost=10.7, memo=13.2, sob=19.8, know=22.9, pair=26.6, coin=29.2, plead=31.6, give=35.2, merge=38.8, dawn=41.6, hosp=47.6, leave=55.1, last=57.2, end=60.); NAMES = list(CUT)
M, E_, B_, T_ = "mia_A", "elias_A", "bata_B", "tatay_A"
VO = [(E_, .4, 1.76, .78, "elias"), (M, .06, 1.78, 5.5, "mia"), (B_, .05, 2.5, 8.0, "bata"), (B_, 3.84, 5.6, 15.9, "bata"), (M, 2.0, 7.55, 20.4, "mia"), ("mia_C", .08, 1.42, 28.95, "mia"), ("mia_C", 1.7, 3.05, 30.4, "mia"), (E_, 3.05, 6.12, 32.0, "elias"), (M, 8.7, 11.78, 35.5, "mia"), ("tatay_C", .15, 1.95, 41.3, "tatay"), ("tatay_C", 2.15, 3.1, 43.1, "tatay"), (T_, .9, 3.04, 44.25, "tatay"), (E_, 7.6, 9.36, 49.7, "elias"), (M, 12.1, 15.12, 51.8, "mia")]
st.TAKES = f"{H}/../audio/takes"; st.WT = json.load(open(f"{H}/../audio/word_timings.json")); st.VO = VO
st.GROUPS = {(M, .06): [2, 2], (B_, .05): [3, 3], (B_, 3.84): [3, 2], (M, 2.0): [1, 4], (E_, 3.05): [2, 5], (M, 8.7): [3, 4], (T_, .9): [3, 2], (M, 12.1): [3, 2]}
st.KEY = {"Huwag", "sasakay!", "hinihintay", "Mia", "Sabay", "mag-isa,", "Elias...", "batang", "huwag.", "tatay", "ginastos.", "'yo", "bababa,", "anak.", "helmet", "Dalawa", "Barya", "Tatay.", "Elias.", "Umuwi"}; st.CAPS = st.caps()
RS = 38.2                              # the rain stops when the fare is given
def rt(t): q = min(max(t-RS, 0), 1.1); return min(t, RS)+q-q*q/2.2
FULLW = [(0, 0), (720, 0), (720, 1275), (0, 1275)]
def mk5(n):
    if n == "g1": return Scene("g1", windows=[[(0, 205), (50, 235), (54, 500), (0, 520)], [(76, 262), (140, 295), (140, 480), (76, 480)], [(192, 285), (238, 275), (258, 480), (196, 485)], [(256, 275), (264, 264), (452, 262), (464, 275), (464, 484), (256, 486)], [(480, 285), (528, 290), (538, 320), (538, 480), (480, 480)], [(580, 270), (640, 245), (640, 480), (585, 450)], [(664, 235), (720, 205), (720, 525), (664, 495)]],
        occ=[[(40, 385), (330, 385), (330, 540), (40, 540)], [(470, 320), (690, 320), (690, 540), (470, 540)]], hide=[[(50, 388), (250, 388), (250, 530), (50, 530)], [(484, 330), (672, 330), (672, 530), (484, 530)]], vp=(362, 418), flow=-1, speed=.8, blobs=[(570, 630, 150, 340), (140, 660, 120, 330), (310, 680, 65, 190)],
        eyes=[(150, 531, 15.5, -6, 8.5, 8, 6, .8), (206.5, 526, 9.5, -14, 8.5, 8.5, 5, .7), (316.5, 625, 11.5, 4, 11, 10, 5, .7), (271.5, 616, 7.5, 0, 10, 10, 4, .6), (547, 471, 16, 0, 5.5, 5.5, 6, .8), (612.5, 470, 15.5, -2, 5.5, 5.5, 6, .8)], mouth=(178.5, 577.5, 12, -14, 3.6, 4.2, 24))
    if n == "g2": return Scene("g2", mode="still", windows=[FULLW], solid=[[(104, 100), (640, 30), (648, 940), (104, 960)]], rain=.7, blobs=[(312, 640, 62, 150), (440, 650, 62, 150), (90, 330, 60, 60), (660, 420, 80, 120)], eyes=[(309, 597, 8.5, -4, 8.5, 8, 4, .6), (345.5, 592.5, 5.2, 0, 8, 8, 4, .6), (392.5, 607.5, 4.6, 0, 7.5, 6.5, 4, .5), (420.5, 606, 8.2, 10, 7.5, 7.5, 4, .6)], mouth=(330.5, 620.5, 11.5, -4, .6, 9, 20))
    if n == "g3": return Scene("g3", mode="still", rain=0, blobs=[(250, 460, 130, 190), (190, 720, 210, 150), (565, 390, 50, 80)], eyes=[(239, 464.5, 22, 9, 8, 8, 7, .8), (314.5, 470, 15, 14, 7, 7, 6, .8)])
    if n == "g4": return Scene("g4", mode="still", rain=0, blobs=[(190, 640, 110, 280), (540, 740, 120, 220), (110, 330, 90, 300)], eyes=[(182, 613.5, 18, -8, 12, 13, 6, .9), (245, 613, 11.5, -4, 11, 12.5, 6, .8), (486, 673, 7.5, -10, 8, 9, 5, .7), (536, 671.5, 16.5, 8, 8, 6.5, 6, .8)], mouth=(211.5, 667, 22, -2, 1, 17.5, 40))
def scene(n):
    if n[0] != "g": return e4.scene(n)
    if n not in S:
        while len(S) > 2: S.pop(next(iter(S)))
        S[n] = mk5(n); S[n].paint = True
    return S[n]
MASK = {}
def soft(k, pts, b):
    if k not in MASK: MASK[k] = poly((2720, 1536), pts, b)[..., None]
    return MASK[k]
HEAD = (321, 611, 70, 76)
ELI = [(478, 440), (488, 380), (530, 335), (610, 333), (660, 370), (668, 440), (640, 520), (690, 535), (720, 580), (720, 925), (400, 925), (365, 800), (385, 640), (420, 590), (470, 530), (505, 520)]
BOY = [(275, 690), (340, 690), (366, 706), (372, 760), (376, 840), (385, 870), (380, 918), (228, 918), (226, 860), (222, 820), (236, 780), (256, 706)]
def alarm(im, a):                      # Elias opens his eyes wide and lifts his brows
    if a < .01: return im
    x0, y0, x1, y1 = [int(v*K) for v in (440, 405, 592, 505)]; Y, X = np.mgrid[y0:y1, x0:x1].astype(F32)/K; m = 0
    for x, y in ((482.5, 466), (548.5, 464.5)): m = m+(Y-y)*.34*np.exp(-((X-x)/21)**4-((Y-y)/10.5)**2)
    b = 5.5*np.exp(-((Y-444)/11)**2)*np.exp(-((X-515)/62)**6); sy = Y-F32(a)*m+F32(a)*b; im[y0:y1, x0:x1] = cv2.remap(im, X*F32(K), (sy*K).astype(F32), cv2.INTER_CUBIC); return im
def ghost(im, a):                      # Elias loses his colour and lets the light through
    if a < .01: return im
    m = soft("eli", ELI, 9)*F32(a); g = im@np.array([.11, .59, .30], F32); g = g[..., None]*np.array([1.16, 1.0, .86], F32)*.88+np.array([62, 48, 36], F32); return im*(1-m)+g*m
def boylight(im, a, c=(200, 232, 255)):   # his face stays readable while he turns into light
    if a < .01: return im
    if "b" not in MASK:
        Y, X = np.mgrid[0:2720:4, 0:1536:4].astype(F32)/K; h = np.clip((1.02-np.sqrt(((X-HEAD[0])/HEAD[2])**2+((Y-HEAD[1])/HEAD[3])**2))*9, 0, 1); m = np.maximum(cv2.resize(h, (1536, 2720)), poly((2720, 1536), BOY, 5)); MASK["b"] = cv2.GaussianBlur(m, (0, 0), 3)[..., None]; q = cv2.resize(m, (384, 680), interpolation=cv2.INTER_AREA); MASK["bh"] = cv2.resize(cv2.GaussianBlur(q, (0, 0), 16), (1536, 2720))[..., None]
    a = F32(min(1, a)); l = (im@np.array([.11, .59, .30], F32))[..., None]/255; m = MASK["b"]*a; o = im*(1-m)+(np.array(c, F32)*(.56+.5*l))*m; return o+(255-o)*MASK["bh"]*np.array(c, F32)/255*(.55*a*a)
def ramp(f):
    l = np.clip(f@np.array([.11, .59, .30], F32), 0, 255).astype(np.uint8); x = np.arange(256); R = [(0, 34, 26, 30), (50, 78, 62, 74), (100, 132, 128, 168), (150, 164, 188, 236), (205, 190, 222, 250), (255, 222, 240, 253)]
    return np.stack([np.interp(x, [q[0] for q in R], [q[c] for q in R]) for c in (1, 2, 3)], 1).astype(F32)[l]
def morn(f, a=1., gam=1., mix=.5):                     # night blue becomes early sun
    h = np.clip(f*1.12+16, 0, 255)/255; h = 255*h**F32(gam); h = ramp(h)*F32(mix)+h*np.array([.74, 1.0, 1.2], F32)*F32(1-mix); y = np.clip(1-np.arange(OH)/OH/.42, 0, 1)[:, None, None].astype(F32); h = h*(1-.35*y)+np.array([214, 196, 168], F32)*.35*y; return f*(1-F32(a))+h*F32(a)
def stream(f, t, a, b, p0, p1, n=70):  # sparks flying from the boy into Elias, in screen pixels
    L = np.zeros((OH//2, OW//2), np.uint8); r = np.random.default_rng(12).uniform(0, 1, (n, 4))
    for x, y, z, w in r:
        p = (t-a-x*(b-a)*.6)/((b-a)*.4)
        if 0 < p < 1: q = p*p*(3-2*p); cx = p0[0]+(p1[0]-p0[0])*q+(y-.5)*190*(1-q*.4); cy = p0[1]+(p1[1]-p0[1])*q+(z-.5)*420*(1-q*.4)-150*np.sin(np.pi*p)*w; cv2.circle(L, (int(cx/2*8), int(cy/2*8)), int((1.6+2.6*w)*8), int(255*np.sin(np.pi*p)), -1, cv2.LINE_AA, 3)
    return f+(cv2.resize(cv2.GaussianBlur(L, (0, 0), 1.5), (OW, OH)).astype(F32)+cv2.resize(cv2.GaussianBlur(L, (0, 0), 9), (OW, OH)).astype(F32)*2)[..., None]*np.array([190, 230, 255], F32)/255
def leftcoin(im, x, y, r, g):          # an old peso on the bench, and its glint
    n = int(r*K*8); c = (n, n); m = np.zeros((2*n, 2*n), np.uint8); a, b = int(r*K*4), int(r*K*4*.42); o = np.zeros((2*n, 2*n, 3), F32); cv2.ellipse(m, (n, n+int(r*K*.7)), (a, b), 0, 0, 360, 255, -1, cv2.LINE_AA); o[:] = (62, 74, 84); m2 = np.zeros_like(m); cv2.ellipse(m2, c, (a, b), 0, 0, 360, 255, -1, cv2.LINE_AA); m = cv2.max(m, m2); w = (m2/255.)[..., None]; X = np.linspace(-1, 1, 2*n)[None, :, None]; o = o*(1-w)+w*(np.array([176, 192, 200])+50*np.cos(X*5+1)); m3 = np.zeros_like(m); cv2.ellipse(m3, c, (int(a*.8), int(b*.8)), 0, 0, 360, 255, max(1, n//40), cv2.LINE_AA); o = o*(1-.45*m3[..., None]/255)
    z = int(r*K*2); m, o = cv2.resize(m, (z, z), interpolation=cv2.INTER_AREA)[..., None]/F32(255), cv2.resize(o.astype(F32), (z, z), interpolation=cv2.INTER_AREA); X0_, Y0_ = int(x*K)-z//2, int(y*K)-z//2; sl = np.s_[Y0_:Y0_+z, X0_:X0_+z]; im[sl] = im[sl]*(1-m)+o*m
    R = int(46*K); Y, X = np.mgrid[-R:R, -R:R].astype(F32)/K; q = g*(np.exp(-abs(X)/7-abs(Y)/.55)+np.exp(-abs(Y)/7-abs(X)/.55)+.55*np.exp(-(X*X+Y*Y)/90)); q *= 1-sm(30, 45, np.hypot(X, Y)); cx, cy = int((x-1.5)*K), int((y-1)*K); im[cy-R:cy+R, cx-R:cx+R] += q[..., None].astype(F32)*np.array([215, 240, 255], F32); return im
def card(im, t):
    p = sm(58.2, 58.7, t)
    if p <= 0: return im
    o = im.copy(); d = ImageDraw.Draw(o); F = lambda n: ImageFont.truetype(FONT, n); y = int(14*(1-p)); k = dict(anchor="mm", stroke_fill=(12, 14, 22))
    d.text((OW/2, 1410+y), "WAKAS", font=F(170), fill=(255, 205, 60), stroke_width=11, **k); d.text((OW/2, 1540+y), "ng Season 1", font=F(74), fill="white", stroke_width=8, **k); d.text((OW/2, 1636+y), "Hindi Ka Pa Rito Bababa", font=F(60), fill="white", stroke_width=7, **k); return Image.blend(im, o, float(p))
OP = {}
def op(w, i):
    if w not in OP: OP[w] = st.openness(w)
    return OP[w][i]
CW = (226, 240, 255)
def shot(t, i):
    n = next(a for a, b in zip(NAMES, NAMES[1:]) if CUT[a] <= t < CUT[b]); u = t-CUT[n]; L = CUT[NAMES[NAMES.index(n)+1]]-CUT[n]; k = u/L; w = lambda s, f=1.: wob(t, s, f); br = lambda p, q=0: np.sin(t*2*np.pi/p+q); C = lambda a, b: ease([(0, a), (1, b)], k)
    mia, eli, bata, tat = (op(x, i) for x in ("mia", "elias", "bata", "tatay")); lamp = 1+.018*w(21, 2.2)-.05*max(0, w(22, 3)-.75); warm = .45+.4*w(23, .4)
    if n in ("hook", "step"):
        s = scene("f4"); warm = .1; a = n == "hook"; hl = .5 if a else .45+.7*sm(2.5, 3.4, t); bl = blinks(t, (2.7,), .22); sp = np.exp(-((t-.3)/.3)**2)
        post = lambda im, t: glow(glow(glow(im, 222, 465, 26, (255, 250, 230), .9*sp), 535, 432, 150, (255, 190, 90), .10), 180, 800, 330, (255, 232, 190), .30*hl)
        f = s.frame(t, C((345, 540, 430, -1), (345, 560, 470, 0)) if a else C((352, 600, 520, 0), (345, 570, 440, .6)), [(.5*w(61, .6)+(6*k if not a else 0), 1.*br(2.8)), (2*w(62), 1.5*br(2.8)), (2.5*np.sin(t*1.6), 0), (3*np.sin(t*1.3), 1.5*np.sin(t*1.9))], [bl, bl], mouth=.6, shake=.8, post=post, gain=1+.12*hl)
        if not a: f = white(f, sm(2.8, 3.4, t)**1.4, CW)
    if n == "shout":
        s = scene("f1"); g = 1.2+14.5*eli if eli > .05 else 0; j = np.exp(-u*4); warm = -.1
        f = s.frame(t, C((480, 570, 480, 1.), (470, 545, 440, -.4)), [(.6*w(41, .5)-3*j, 1.5*br(3.4)-2.2*eli+7*j), (.8*w(42, .7)-4*j, 1.6*br(2.4, 1)+9*j)], [0, 0, 0, 0], mouth=.5, gain=lamp*(1+.2*j), shake=2+3*j, tv=70+.3*(1-np.exp(-u*3)), post=lambda im, t: alarm(talk(im, 519, 528.6, 24, -1, -1., g, 34), 1.)); f = sweep(f, t, .75, .9, c=(255, 214, 140), a=.8)
    if n in ("board", "ask", "bata", "ghost", "sob", "pair", "plead", "give", "merge"):
        s = scene("g1"); g = 1.+7.6*eli if eli > .05 else 0; pul = .5+.5*np.sin((t-26.6)*2*np.pi/1.3-1.57); gh = dict(board=.12*k, ask=.16, bata=.2, ghost=.25+.5*sm(11.1, 12.6, t), sob=.5, pair=.45+.3*pul, plead=.62, give=.62, merge=.62*(1-sm(39.7, 40.9, t)))[n]
        bg = dict(pair=.10+.28*pul, plead=.1, give=.1+.25*sm(37.5, 38.8, t), merge=.35+.65*sm(38.8, 40.2, t)).get(n, 0)
        eb = blinks(t, (4.4, 11.0, 12.7, 27.4, 31.95, 34.2, 39.3), .3); mb = max(blinks(t, (4.9, 7.1, 9.9, 20.3, 21.9, 28.1, 36.9, 38.6), .26), .35*sm(20.4, 20.8, t)*(n == "sob")); bb = blinks(t, (6.4, 9.15, 10.4, 27.9, 36.2, 38.0), .22); sob = .8*np.sin(t*15)*max(0, .2+w(102, 1.1))*(n in ("sob", "give")); talkb = n == "bata"
        if n == "merge": eb = max(eb, sm(39.6, 40.0, t)*(1-sm(40.7, 41.1, t)))
        s.mouth = (281.5, 657.5, 12, 11, 2.2, 3.6, 28) if talkb else (178.5, 577.5, 12, -14, 3.6, 4.2, 24)
        cam = dict(board=((362, 650, 700, 0), (362, 640, 650, 0)), ask=((248, 610, 490, 0), (244, 590, 440, 0)), bata=((345, 640, 500, 0), (344, 632, 450, -.3)), ghost=((462, 590, 510, 0), (478, 560, 470, .3)), sob=((250, 600, 480, 0), (236, 580, 455, -.3)), pair=((440, 620, 560, 0), (444, 612, 530, 0)), plead=((474, 580, 490, 0), (486, 545, 450, 0)), give=((246, 620, 490, 0), (258, 625, 510, .2)), merge=((400, 640, 640, 0), (430, 620, 560, 0)))[n]
        def post(im, t):
            im = talk(im, 581, 533, 20.5, -1, -.6, g, 31)
            if n == "sob": im = tear(tear(im, [(146, 541), (143, 556), (145, 574), (152, 590)], (t-20.6)/1.7, 2.2), [(206, 537), (208, 552), (204, 568)], (t-21.5)/1.5, 2.)
            if n == "give": im = tear(im, [(146, 541), (143, 556), (145, 574), (152, 590)], (t-36.3)/1.9, 2.2); im = glow(im, 296, 752, 60, (255, 240, 200), .5*sm(36.8, 38.6, t))
            if n == "plead": im = tear(im, [(541, 478), (539, 500), (541, 522)], (t-33.6)/1.7, 2.)
            im = boylight(ghost(im, gh), bg)
            if n in ("pair", "merge"): im = glow(glow(im, 310, 700, 150, (255, 232, 190), .3*bg), 575, 620, 170, (255, 232, 190), (.22*pul if n == "pair" else .7*np.exp(-((t-40.5)/.45)**2)))
            if n == "board": im = glow(im, 296, 752, 20, (255, 250, 230), .8*np.exp(-((t-4.3)/.3)**2))
            return im
        jo = np.exp(-u*3)*(n == "board"); f = s.frame(t, C(*cam), [(.7*w(41, .5)+.8*eli, 1.5*br(3.4)+1.1*eli), (.8*w(42, .7)+sob*.5, 1.6*br(2.4, 1)+sob-1.*mia), (.6*w(43, .8)-.6*bata, 1.2*br(2.2, 2)-1.3*bata+7*jo)], [mb, mb, bb, bb, eb, eb], mouth=(.45+1.2*bata if talkb else .38+.85*mia), gain=lamp*(1-.12*max(0, np.sin(t*37))*(n == "ghost" and 11.2 < t < 12.)), shake=.8, tr=rt(t), tv=60., post=post)
        if n == "board": f = white(f, 1-sm(3.4, 3.95, t), CW)
        if n in ("ghost", "plead"): warm -= .5
        if n == "ghost": f = motes(f, t, 26, (190, 220, 255), .6*float(sm(11.2, 12.4, t)), 70); f = white(f, sm(12.75, 13.2, t)**1.6, (196, 232, 255))
        if n == "pair": f = motes(f, t, 26, (255, 236, 190), .45, 50)
        if n == "merge": f = stream(f, t, 39.4, 41.2, (330, 1120), (760, 960)); f = motes(f, t, 34, (255, 240, 205), .6*float(sm(39, 40, t)), 80); f = white(f, sm(40.8, 41.6, t)**1.4, CW)
    if n == "memo":
        s = scene("g2"); warm = .45; bl = blinks(t, (14.4, 17.95), .24); bl2 = blinks(t, (15.3, 18.75), .3); nod = 3.4*np.sin((t-18.15)*7.5)*np.exp(-max(0, t-18.15)*2.2)*(t > 18.15)
        cam = ease([(13.2, (358, 625, 690, 0)), (15.2, (350, 580, 610, 0)), (17., (344, 490, 500, 0)), (19.8, (350, 480, 480, .2))], t)
        f = s.frame(t, cam, [(.5*w(51, .5)+.5*bata, 1.*br(3.)-.8*bata), (.5*w(52, .5), 1.*br(3., .5)+nod), (3*np.sin(t*1.3), 0), (2.5*np.sin(t*1.1), 1.2*np.sin(t*1.7))], [bl, bl, bl2, bl2], mouth=min(1.12, .42+.62*bata) if bata > .04 else .5, shake=.35, tr=t*.8, post=lambda im, t: glow(im, 100, 330, 260, (255, 214, 130), .14+.03*np.sin(t*1.7))); f = motes(f, t, 40, (255, 222, 150), .55, 30); f = white(f, max(1-sm(13.2, 13.9, t), sm(19.3, 19.8, t)**1.6), (196, 232, 255))
    if n == "know":
        s = scene("c4a"); bl = max(blinks(t, (24.7,), .3), .35*sm(24.5, 24.9, t)*(1-sm(25.9, 26.3, t))); tr = .8*np.sin(t*41)*max(0, w(91, 1.3))
        f = s.frame(t, C((350, 640, 690, 0), (318, 610, 610, -.3)), [(1.2*w(92, .9)+tr, 2.2*br(1.9)-2.*mia+tr), (.5*np.sin(t*1.7), 0), (0, 3*br(2.))], [bl, bl], mouth=.30+.62*mia, gain=lamp, shake=.6, tr=rt(t), tv=60., post=lambda im, t: tear(tear(im, [(506, 412), (512, 455), (512, 520), (506, 585), (496, 618)], (t-23.4)/2.3, 3.4), [(322, 412), (318, 460), (322, 520), (344, 582)], (t-24.5)/2., 3.2))
    if n == "coin" and t >= FLASH:     # little Mia gives her fare, her father closes his hand on it
        s = scene("d4"); warm = .5; g = sm(30.5, 31.3, t)
        f = s.frame(t, ease([(FLASH, (350, 690, 540, .3)), (31.6, (368, 735, 440, -.3))], t), [(-6*g+.6*w(51, .8), -8*g+.6*w(52, .8)), (.6*w(53, .9), 1.*w(54, .9)+2*g), (2*np.sin(t*1.5), 0)], shake=.4, tr=t*.8, over=.10, post=lambda im, t: glow(glow(im, 370, 775, 24, (255, 248, 220), .9*np.exp(-((t-30.75)/.2)**2)), 415, 380, 210, (255, 196, 110), .10+.04*np.sin(t*2)))
        f = motes(f, t, 40, (255, 225, 160), .6, 150)*F32([.94, .98, 1.03]); f = white(f, max(1-sm(FLASH, FLASH+.3, t), sm(31.4, 31.6, t)**1.5), CW)
    if n == "coin" and t < FLASH:
        s = scene("e2"); g = np.exp(-((t-30.2)/.4)**2); o = sm(29.2, 30., t); warm = .3
        f = s.frame(t, ease([(29.2, (360, 650, 690, -2)), (30.6, (362, 700, 610, 0)), (31.6, (366, 712, 585, .4))], t), [(1.2*w(61, .9), 1.4*w(63, .8)+6*(1-o)), (6*(1-o)+1.2*w(64, .8), 10*(1-o)), (-5*(1-o), 1.*w(65, .8))], gain=lamp*(.75+.25*o), shake=.7, post=lambda im, t: glow(glow(im, 392, 690, 30, (255, 244, 214), .75*g), 350, 645, 160, (255, 220, 150), .2*g+.05)); f = motes(f, t, 22, (255, 230, 180), .5, 60); f = white(f, sm(FLASH-.16, FLASH, t)**1.5, CW)
    if n == "dawn":
        s = scene("g3"); warm = .35; bl = blinks(t, (43.0, 46.75), .3); g = 1.+6.6*tat if tat > .05 else 0
        cam = ease([(41.6, (430, 500, 560, 0)), (42.9, (384, 545, 600, 0)), (47.6, (394, 530, 570, 0))], t)
        def post(im, t): im = talk(im, 270, 551, 34, 5, 4., g, 42); im = tear(im, [(222, 474), (218, 498), (219, 526), (224, 556)], (t-45.2)/2.2, 2.4); return glow(im, 510, 455, 100, (255, 226, 160), .06+.03*np.sin(t*1.4))
        f = s.frame(t, cam, [(1.*w(41, .4), 1.6*br(3.8)+.9*tat), (.3*w(42, .4), 2.*br(3.8)), (3.2*np.sin(t*1.25), 0)], [bl, bl], shake=.35, post=post); f = motes(f, t, 40, (255, 232, 176), .6, 22); f = white(f, max(1-sm(41.6, 42.4, t), sm(46.8, 47.6, t)**1.4), CW)
    if n == "hosp":
        s = scene("g4"); warm = .3; o = sm(48.35, 48.95, t); eb = max(1-o, blinks(t, (49.35, 51.6, 53.9), .26)); mb = blinks(t, (48.75, 51.3, 54.3), .24); g = np.clip(.42+.75*mia, 0, 1.1); lau = (1.5*np.sin(t*19)*np.exp(-((t-52.4)/.5)**2)); e0 = (499.5, 726.5, 19, -2, 1.6, 4.4, 34)
        def post(im, t):
            if eli > .05: im = talk(im, 499.5, 727, 19, -2, .6, 1+5.4*eli, 32)
            im = tear(im, [(169, 628), (166, 645), (164, 668), (170, 692)], (t-50.9)/2., 2.3); im = tear(im, [(252, 628), (253, 646), (248, 672)], (t-52.9)/1.8, 2.2); return glow(im, 60, 300, 330, (255, 236, 186), .15+.03*np.sin(t*1.1))
        cam = ease([(47.6, (486, 640, 456, 0)), (49., (488, 640, 450, 0)), (51.4, (484, 650, 460, 0)), (52.2, (310, 600, 620, 0)), (55.1, (360, 620, 690, 0))], t)
        f = s.frame(t, cam, [(.6*w(42, .6)+lau*.4, 1.5*br(2.4, 1)+lau-1.*mia), (.3*w(43, .4), 1.8*br(3.6)+.7*eli), (2.*np.sin(t*.9), 0)], [mb, mb, eb, eb], mouth=float(g), shake=.35, post=post); f = motes(f, t, 28, (255, 240, 200), .5, 18); f = white(f, max(1-sm(47.6, 48.3, t), .9*sm(54.7, 55.1, t)**1.5), CW)
    if n == "leave":                   # the jeep goes home into the morning
        s = scene("c6x"); warm = .1; p = sm(56.0, 57.1, t); hon = np.exp(-((t-55.5)/.12)**2)+np.exp(-((t-55.85)/.2)**2)
        def post(im, t):
            im = im*(1-s.jeep*F32(p))+s.fog*1.05*s.jeep*F32(p)
            for x, y in ((133, 739), (185, 739)): im = glow(im, x, y, 26, (255, 236, 180), (.4+.5*hon)*(1-p))
            return glow(im, 330, 400, 200, (255, 222, 160), .10)
        f = morn(s.frame(t, C((362, 640, 640, 0), (350, 640, 700, 0)), shake=.3, post=post)); f = motes(f, t, 30, (255, 236, 186), .5, 26); f = white(f, .9*(1-sm(55.1, 55.6, t)), CW)
    if n == "last":
        s = scene("c3a"); s.rain = 0; s.sheets = []; clean(s); warm = .1; g = .25+1.0*np.exp(-((t-58.05)/.22)**2)+.8*np.exp(-((t-59.35)/.25)**2)
        f = s.frame(t, C((545, 536, 330, 0), (532, 548, 290, 0)), shake=.25, tv=.5, tr=57., mouth=1., post=lambda im, t: leftcoin(im, COIN[0], COIN[1], COIN[2], g)); f = morn(f, .94, .72, .55); f = motes(f, t, 26, (255, 236, 186), .5, 22); f = f*F32(sm(57.2, 57.55, t))*F32(1-.12*sm(58.2, 58.6, t))
    return card(caption(Image.fromarray(grade(f, i, warm)[..., ::-1]), t), t)
def clean(s):                         # the painted rain is wiped from the last picture
    if getattr(s, "cl", 0): return
    m = poly((s.H, s.W), [(388, 440), (480, 400), (640, 395), (672, 450), (650, 690), (400, 690)], 6)[..., None]
    for a in ("im", "plate"): v = getattr(s, a); b = cv2.medianBlur(np.clip(v, 0, 255).astype(np.uint8), 21).astype(F32); setattr(s, a, v*m+b*(1-m))
    s.cl = 1
FLASH = 30.25
COIN = (505, 601, 7.5)
def sound():
    n = int(D*SR); T = np.arange(n)/SR; v = st.track().astype(float); e = np.sqrt(np.convolve(v**2, np.ones(4800)/4800, "same")); act = e > e.max()*.12; duck = np.convolve((e > e.max()*.08).astype(float), np.ones(9600)/9600, "same"); cur = lambda *k: np.interp(T, *zip(*k))
    def room(x, d=1.2, w=.3, seed=2):
        h = np.random.default_rng(seed).normal(0, 1, int(d*SR))*np.exp(-np.arange(int(d*SR))/SR*5/d); h /= np.sqrt((h**2).sum()); L = len(x)+len(h); return np.concatenate([x, np.zeros(len(h))])*(1-w)+np.fft.irfft(np.fft.rfft(x, L)*np.fft.rfft(h, L), L)*w
    R = rain(D+1)[:n]; r1 = R*cur((0, 1.1), (.65, 1.1), (.75, .9), (2.15, .9), (2.25, 1.1), (3.3, 1.1), (3.5, .9), (12.9, .9), (13.3, .45), (19.6, .45), (19.9, .9), (RS, .9), (RS+.8, .06), (RS+1.1, 0), (60, 0))
    f0 = cur((0, 24), (3.4, 22), (5, 27), (12, 26), (30, 24), (38, 22), (41, 20), (47, 20), (55.1, 24), (55.9, 34), (57.2, 42), (60, 42)); g = cur((0, 1.), (3, .8), (12.9, .8), (13.3, 0), (19.6, 0), (19.9, .7), (38, .55), (40.8, .1), (41.6, .28), (47, .28), (47.6, 0), (55.1, .5), (55.8, .9), (57.1, .15), (57.8, 0), (60, 0))
    ph = 6.283*np.cumsum(f0*(1+.03*slow(n, 5, .6)+.006*slow(n, 6, 9)))/SR; en = sum(np.sin(ph*k+k*k)*a for k, a in ((1, .5), (2, 1), (3, .55), (4, .7), (6, .35), (8, .25), (10, .13), (12, .1)))*(1+.22*np.sin(ph/2)); en = en/np.sqrt((en**2).mean())*.85+.4*band(n, 60, 260, 7)
    f = np.zeros(n); A = lambda x, at, q: add(f, x, at, q)
    def chime(fs, d, q=2.2): t = np.arange(int(d*SR))/SR; return room(sum(np.sin(6.283*x*t+i)*np.exp(-t*q)*np.minimum(t/.01, 1)*(t > i*.11)/(1+i*.3) for i, x in enumerate(fs)), 2.2, .55)
    def whoosh(d, seed, lo=200, hi=1500): return band(int(d*SR), lo, hi, seed)*np.sin(np.linspace(0, np.pi, int(d*SR)))**2
    def rise(d, seed): return band(int(d*SR), 250, 3200, seed)*np.linspace(0, 1, int(d*SR))**3
    pad = lambda fs, d: (lambda t: room(sum(np.sin(6.283*x*(1+.0015*np.sin(t*2+i))*t+i) for i, x in enumerate(fs))*np.sin(np.pi*t/d)**1.2, 1.5, .5))(np.arange(int(d*SR))/SR)
    A(hit(2.2), 0., .11); A(chime((1318, 1976, 2637), 2.), .1, .012); A(hit(1.6), .7, .10); A(rise(1.1, 32), 2.25, .022)
    t = np.arange(int(.5*SR))/SR; A(room(np.sin(6.283*(1900*t-520*t*t)+1.5*np.sin(6.283*31*t))*np.sin(np.pi*t/.5)**1.2, .7, .3), .05, .011)      # brakes
    A(rustle(.5, 13), 3.55, .016); A(chime((1318, 1976), 2.), 4.25, .007); A(pad((196, 233, 294, 392), 9.), 3.6, .0045); A(whoosh(1., 24), 10.75, .012); t = np.arange(int(.8*SR))/SR; A(np.sign(np.sin(6.283*60*t))*band(len(t), 800, 5000, 77)*np.exp(-t*4), 11.2, .010); A(pad((147, 175, 220), 3.6), 10.6, .0055); A(rise(1., 30), 12.2, .018)
    A(pad((262, 330, 392, 523), 8.), 13., .0080); A(chime((1318, 1568, 1976, 2637), 2.4, 1.5), 13.4, .008); A(chime((1568, 1976), 2.), 18.2, .006)
    r = np.random.default_rng(3)
    for x in np.sort(r.uniform(13.6, 19.2, 9)): t = np.arange(int(.16*SR))/SR; z = r.uniform(3000, 4200); A(np.sin(6.283*(z*t+900*np.sin(30*t)*t))*np.sin(np.pi*t/.16)**2, x, .0035)      # birds
    A(hit(1.8), 19.8, .06); A(rustle(.4, 14), 19.95, .010); A(pad((220, 262, 330), 7.4), 19.9, .0050); A(hit(2.2), 24.4, .06); A(pad((165, 196, 247, 330), 5.), 24.4, .0055)
    for x in (26.75, 28.05): A(chime((988, 1319), 1.6), x, .006)
    A(rustle(.4, 16), 29.2, .012); A(chime((988, 1319, 1976), 2.6, 1.6), 29.95, .011); A(pad((196, 262, 330), 6.4), 29.2, .0050); A(whoosh(.7, 25), 29.95, .010); A(pad((262, 330, 392, 494), 6.), 35.2, .0060); A(coin(), 38.45, .030) if callable(coin) else None
    A(hit(2.), 38.8, .07); A(rise(2.2, 31), 39.2, .030); A(chime((1318, 1568, 1976, 2349, 2637), 2.8, 1.2), 40.4, .012); A(pad((262, 330, 392, 523, 659), 8.4), 40.6, .0085)
    for x in np.sort(r.uniform(42.2, 59., 26)): t = np.arange(int(.16*SR))/SR; z = r.uniform(3000, 4200); A(np.sin(6.283*(z*t+900*np.sin(30*t)*t))*np.sin(np.pi*t/.16)**2, x, .0032)
    A(chime((784, 988, 1319), 2.6, 1.4), 43.2, .006); A(pad((196, 294, 392, 494), 8.4), 47.2, .0065)
    for x in (47.95, 49.0, 50.05, 51.1): t = np.arange(int(.11*SR))/SR; A(np.sin(6.283*988*t)*np.minimum(1, np.minimum(t, .11-t)/.008), x, .010)
    A(rustle(.6, 17), 48.4, .016)
    for x, d in ((55.42, .16), (55.72, .5)): t = np.arange(int(d*SR))/SR; A(room(sum(np.tanh(1.8*np.sin(6.283*z*t)) for z in (415, 523))*np.minimum(1, np.minimum(t, d-t)/.012), 1.5, .5), x, .038)      # goodbye horn
    A(whoosh(1.4, 27), 56., .014); A(pad((262, 330, 392, 523), 5.4), 55., .0070); A(chime((1976, 2637, 3136), 2.6, 1.2), 57.95, .012); A(chime((2637, 3136), 2., 1.6), 59.2, .006); A(hit(2.4), 58.2, .07)
    t = np.arange(int(.32*SR))/SR; th = np.sin(6.283*(62*t-28*t*t))*np.exp(-t*13)*np.minimum(t/.004, 1)
    for x in (2.3, 2.55, 11.5, 11.75, 12.4, 12.65, 26.9, 27.15, 28.2, 28.45, 33.9, 34.15, 40.4, 40.65): A(th, x, .065)      # heartbeat
    tone = band(n, 150, 2500, 41, -.3)*.0030*cur((0, .7), (13, .7), (13.4, 1), (19.6, 1), (19.9, .5), (41, .5), (42, .9), (60, .9)); bed = (r1*.0125+en*.0095*g)*(1-.35*duck)+tone; o = v+bed+f; o[-7200:] *= np.linspace(1, 0, 7200); db = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9); print("voice %.1f  bed under voice %.1f  effects under voice %.1f dB" % (db(v[act]), db(bed[act]), db(f[act]))); o.astype(F32).tofile(f"{TMP}/a.f32")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", f"{TMP}/a.f32", "-af", f"volume={os.environ.get('GAIN', '10.4')}dB,alimiter=limit=0.82:level=disabled:release=80", "-ar", "48000", "-ac", "2", f"{TMP}/a.wav"], check=True)
    print(subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{TMP}/a.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr[-420:])
if __name__ == "__main__":
    c = sys.argv[1]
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
