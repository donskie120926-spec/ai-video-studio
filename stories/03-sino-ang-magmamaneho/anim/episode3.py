"""Episode 3: Sino ang Magmamaneho? 60 s. python3 episode3.py [masks | still T... | part N M [blocks] | sound | join NAME]"""
import os, sys, subprocess, json
H = os.path.dirname(os.path.abspath(__file__)); TMP = os.environ.get("OUT", "/tmp/claude-0/s/336841729364/scratchpad/ep3"); os.environ["OUT"] = TMP; os.makedirs(TMP, exist_ok=True); sys.path.insert(0, f"{H}/../../02-sino-ang-nagbayad/anim")
import episode2 as e2
from episode2 import *
H = os.path.dirname(os.path.abspath(__file__)); engine.FINALS.insert(0, f"{H}/../frames/final")
CUT = dict(hook=0, jolt=3.2, towel=5.6, drive=8.9, shed=14.2, fade=16.2, plead=20.8, coin=23.6, memo=29.2, mir=31.8, turn=35.8, letgo=41.6, hosp=44.6, moto=52.3, fog=53.7, binata=55.1, end=60.); NAMES = list(CUT)
M, T_, N_, B_ = "mia_A", "tatay_A", "nanay_A", "binata_A"
VO = [(M, .1, 2.2, .35, "mia"), (N_, .02, 1.85, 6.9, "nanay"), (N_, 2., 4.0, 9.25, "nanay"), (M, 3.95, 6.75, 11.35, "mia"), (N_, 5.4, 7.05, 16.6, "nanay"), (N_, 7.2, 8.6, 18.7, "nanay"), (M, 7.88, 9.2, 25.2, "mia"), (M, 9.3, 10.9, 26.8, "mia"),
      (T_, .1, 2.08, 33.2, "tatay"), (T_, 3.55, 5.62, 36.5, "tatay"), (T_, 6.94, 8.4, 39.5, "tatay"), (N_, 9.48, 12.64, 46.6, "nanay"), (M, 12.15, 13.2, 50.7, "mia"), (B_, .2, .8, 55.45, "binata"), (B_, 3.15, 4.88, 56.35, "binata")]
st.TAKES = f"{H}/../audio/takes"; st.WT = json.load(open(f"{H}/../audio/word_timings.json")); st.VO = VO; st.CUT = dict(c4a=-1, c4b=-1)
st.GROUPS = {(M, .1): [2, 1], (N_, 2.): [2, 3], (M, 3.95): [2, 3], (N_, 5.4): [3, 1], (N_, 9.48): [1, 6], (T_, .1): [4, 1], (T_, 3.55): [2, 2]}; st.KEY = {"nagmamaneho!", "nagbayad.", "drayber.", "huwag!", "Barya", "ginastos,", "Sampung", "Bayad", "dalawa.", "motor?", "Sinong", "Mia.", "ikaw", "Nakalimutan"}
st.CAPS = st.caps()
def caption(im, t):                    # like the first episodes, but long lines shrink to stay inside the picture
    d = ImageDraw.Draw(im)
    for g, end in st.CAPS:
        if not g[0][1]-.06 <= t < end: continue
        for j, ln in enumerate([g] if len(g) < 4 else [g[:2], g[2:]] if len(g) == 4 else [g[:3], g[3:]]):
            m = lambda z: [ImageFont.truetype(FONT, int((100 if w in st.KEY else 84)*z)) for w, *_ in ln]; W = lambda fs: sum(d.textlength(w, font=f) for (w, *_), f in zip(ln, fs))+24*(len(ln)-1); fs = m(min(1, 930/W(m(1)))); x = (OW-W(fs))/2; y = 1395+112*j
            for (w, a, b), f in zip(ln, fs):
                if t >= a-.06: d.text((x, y+int(10*(1-sm(a-.06, a+.06, t)))), w, font=f, anchor="ls", fill=(255, 205, 60) if w in st.KEY or a-.06 <= t < b+.05 and len(g) > 1 else "white", stroke_width=9, stroke_fill=(12, 14, 22))
                x += d.textlength(w, font=f)+24
    return im
RS, RB = 32.4, 38.6                    # the rain stops, then runs backwards
def rt(t):
    if t < RS: return t
    if t < RS+1.1: q = t-RS; return RS+q-q*q/2.2
    p = RS+.55
    if t < RB: return p+.02*(t-RS-1.1)
    q = t-RB; return p+.02*(RB-RS-1.1)-(q*q/2 if q < .9 else .405+(q-.9)*.9)
def talk(im, x, y, hw, deg, sag, g, D, tone=1.):
    """Opens a mouth that is painted closed. (x, y) middle between the corners, sag = how far the lip line hangs below them, g = opening, D = distance to the chin."""
    if g < .25: return im
    R = max(hw*1.5, D+6)+6; x0, y0, x1, y1 = [int(v*K) for v in (x-R, y-R, x+R, y+R)]; Y, X = np.mgrid[y0:y1, x0:x1].astype(F32)/K; c, q = np.cos(np.radians(deg)), np.sin(np.radians(deg)); X -= x; Y -= y; u, v = X*c+Y*q, -X*q+Y*c
    w = .80*hw; k = np.clip(1-(u/w)**2, 0, 1); k = k**.75; ln = sag*np.clip(1-(u/hw)**2, 0, 1); wide = np.exp(-np.maximum(abs(u/hw)-.5, 0)**2*3.2); up, lo = .22*g, .78*g
    d = v-ln; a = lo*k; b = lo*np.maximum(k, wide*.8)                 # lower lip follows the lens, the chin follows the jaw
    s = np.where(d > 0, np.where(d < a, 0, d-(a+(b-a)*sm(2, D*.45, d))*(1-sm(D*.55, D*1.25, d))), np.where(d > -up*k, 0, d+up*k*(1-sm(3, 12, -d))))+ln
    sx, sy = (u*c-s*q+x)*K, (u*q+s*c+y)*K; p = cv2.remap(im, sx.astype(F32), sy.astype(F32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    e = np.minimum(d+up*k, a-d); m = np.clip(e*K*.55+.2, 0, 1)*(k > 0); h = np.clip((d+up*k)/np.maximum(g*k, .1), 0, 1)[..., None]
    col = np.array([30, 22, 52], F32)*(1-h)+np.array([50, 44, 98], F32)*h; th = (np.clip(1-abs(h-.20)/.13, 0, 1)*F32(min(1, max(0, g-2.2)/2.5))*np.clip(1-(abs(u)/(w*.72))**4, 0, 1)[..., None]); col = col*(1-th*.8)+np.array([176, 190, 206], F32)*th*.8; m = cv2.GaussianBlur(m.astype(F32), (0, 0), .7)[..., None]
    im[y0:y1, x0:x1] = p*(1-m)+col*F32(tone)*m; return im
WIN = [[(0, 250), (46, 269), (46, 500), (30, 513), (0, 524)], [(71, 278), (136, 308), (131, 478), (105, 486), (69, 500)], [(188, 306), (196, 303), (237, 303), (242, 470), (180, 470)], [(249, 285), (256, 264), (270, 259), (448, 259), (461, 267), (464, 300), (461, 481), (300, 482), (246, 480)], [(474, 303), (522, 303), (532, 314), (536, 420), (474, 420)], [(577, 302), (640, 276), (642, 500), (610, 486), (578, 430)], [(666, 264), (720, 240), (720, 526), (674, 508), (666, 494)]]
def mk3(n):
    if n == "e1": return Scene("e1", windows=WIN, occ=[[(70, 390), (330, 390), (330, 530), (70, 530)], [(396, 340), (640, 340), (640, 530), (396, 530)]], hide=[[(92, 392), (322, 392), (322, 530), (92, 530)], [(402, 344), (618, 344), (618, 530), (402, 530)]], vp=(350, 432), flow=-1, speed=.9, blobs=[(520, 640, 170, 340), (190, 640, 170, 330), (345, 730, 60, 45)],
        eyes=[(487, 490, 17, 0, 6.5, 6.5, 7, .8), (559, 490, 17, 0, 6.5, 6.5, 7, .8), (238, 529, 18, -27, 9.5, 8.5, 6, .9)], mouth=(275, 584.5, 14, -29, 3, 6, 26))
    if n == "e2": return Scene("e2", mode="still", rain=0, blobs=[(340, 640, 260, 420), (200, 330, 120, 180), (520, 480, 80, 140)])
    if n == "e3": return Scene("e3", mode="still", rain=0, blobs=[(190, 600, 160, 330), (520, 480, 190, 330), (260, 660, 140, 60)], eyes=[(262, 457.5, 14, -30, 8.5, 6, 6, .8), (406, 371, 16, 4, 7.5, 9.5, 6, .8)], mouth=(308.5, 519, 12, -39, 3, 3.2, 26))
    if n == "e4": return Scene("e4", mode="still", rain=0, blobs=[(395, 430, 175, 300), (450, 760, 120, 110), (110, 660, 60, 90)], eyes=[(330, 355, 18.5, -6, 8, 7.5, 7, .9), (409, 341, 21, -7, 7.5, 8, 7, .9)])
def scene(n):
    if n[0] != "e": return e2.scene(n)
    if n not in S:
        while len(S) > 2: S.pop(next(iter(S)))
        S[n] = mk3(n); S[n].paint = True
    return S[n]
def pale(im, a, tint=(1.10, 1.0, .90)):   # Nanay loses her colour
    if a < .01: return im
    y0, y1, x0, x1 = [int(v*K) for v in (320, 940, 330, 720)]; Y, X = np.mgrid[y0:y1:4, x0:x1:4].astype(F32)/K; m = np.exp(-(((X-515)/118)**2+((Y-470)/165)**2)**3); m = np.maximum(m, np.exp(-(((X-530)/165)**2+((Y-760)/150)**2)**3)); m = cv2.resize(m, (x1-x0, y1-y0))[..., None]
    for x, y in ((397, 795), (690, 800)): m = np.maximum(m, cv2.resize(np.exp(-(((X-x)/46)**2+((Y-y)/48)**2)**3), (x1-x0, y1-y0))[..., None])
    m = m*F32(a); p = im[y0:y1, x0:x1]; g = (p@np.array([.11, .59, .30], F32))[..., None]*np.array(tint, F32)*1.12+16; im[y0:y1, x0:x1] = p*(1-m)+g*m; return im
def white(f, a, c=(255, 255, 255)): return f if a <= 0 else f+(np.array(c, F32)-f)*F32(min(1, a))
def card(im, t):
    p = sm(58.35, 58.7, t)
    if p <= 0: return im
    o = im.copy(); d = ImageDraw.Draw(o); F = lambda n: ImageFont.truetype(FONT, n); y = int(14*(1-p)); k = dict(anchor="mm", stroke_fill=(12, 14, 22))
    d.text((OW/2, 1130+y), "ITUTULOY...", font=F(132), fill=(255, 205, 60), stroke_width=10, **k); d.text((OW/2, 1262+y), "Episode 4", font=F(62), fill="white", stroke_width=7, **k); d.text((OW/2, 1352+y), "Sino ang Kasama Ko?", font=F(74), fill="white", stroke_width=8, **k); return Image.blend(im, o, float(p))
OP = {}
def op(w, i):
    if w not in OP: OP[w] = st.openness(w)
    return OP[w][i]
D5 = [(1, 1), (0, 0), (0, 0)]
def shot(t, i):
    n = next(a for a, b in zip(NAMES, NAMES[1:]) if CUT[a] <= t < CUT[b]); u = t-CUT[n]; L = CUT[NAMES[NAMES.index(n)+1]]-CUT[n]; k = u/L; w = lambda s, f=1.: wob(t, s, f); br = lambda p, q=0: np.sin(t*2*np.pi/p+q); C = lambda a, b: ease([(0, a), (1, b)], k)
    mia, tat, nay, bin_ = (op(x, i) for x in ("mia", "tatay", "nanay", "binata")); lamp = 1+.018*w(21, 2.2)-.05*max(0, w(22, 3)-.75); warm = .45+.4*w(23, .4)
    if n == "hook":                    # nobody drives, and it is getting faster
        s = scene("d5"); a = 16*np.sin(t*2.6+.4)+2*w(71, 1.5); warm = -.05
        f = s.frame(t, ease([(0, (262, 720, 400, -1.5)), (.9, (372, 700, 640, .6)), (3.2, (366, 634, 686, -.6))], t), [(9*np.sin(t*3)+2*w(34), 0), (4*np.sin(t*2.9), 1.*w(72, 2)), (4.4*np.sin(t*2.9+.5), 1.*w(73, 2))], gain=lamp*(1+.3*np.exp(-t*6)), shake=2.2, tv=t*1.2+t*t*.22, tr=t*1.2, post=lambda im, t: steer(im, a)); f = sweep(f, t, .1, .9, a=.7); f = sweep(f, t, 2., .7, a=.8)
    if n == "jolt":
        s = scene("d3"); j = np.exp(-u*4)+.7*np.exp(-abs(t-4.6)*7); nb = blinks(t, (3.35, 5.1), .3); mb = blinks(t, (4.62,), .24); s.mouth = (409, 526, 13, 4, 6, 6, 30)
        f = s.frame(t, C((364, 600, 660, 1.6), (372, 590, 590, -1.)), [(9*np.sin(t*7)*j+1.5*w(41), 6*j+1.6*br(3)), (11*np.sin(t*7+.6)*j+1.5*w(42), 7*j+1.8*br(1.9)), (2*w(43, 1.), 2*w(44, 1.)), (5*np.sin(t*2.4)*j, 0)], [nb, mb], mouth=.5, gain=lamp*(1-.25*j), shake=2.+2.5*j, tv=t*1.5, post=lambda im, t: tear(im, [(440, 480), (441, 505), (446, 530)], (t-3.7)/1.6, 2.3)); f = sweep(f, t, 3.5, .7, a=.9); f = sweep(f, t, 4.6, .7, a=.8)
    if n == "towel":                   # the wheel grows calm, the towel glows: the jeep has chosen
        s = scene("d5"); c = 1-sm(5.8, 7.2, t); a = 14*np.sin(t*2.6+.4)*c; g = sm(6.1, 8.6, t); warm = .1+.4*g
        def post(im, t):
            im = steer(im, a); im = glow(glow(im, 188, 690, 95, (255, 240, 205), .55*g), 338, 730, 70, (255, 240, 205), .45*g); return glow(im, 240, 700, 260, (255, 214, 150), .20*g+.05*g*np.sin(t*3))
        f = s.frame(t, ease([(5.6, (366, 636, 686, 0)), (7., (366, 650, 670, 0)), (8.9, (262, 700, 410, .4))], t), [(5*np.sin(t*2.6)*(.3+.7*c), 0), (3*np.sin(t*1.9), -3*g+1.*w(72, 1)), (3.4*np.sin(t*1.9+.5), -3*g+1.*w(73, 1))], gain=lamp, shake=1.4*c+.4, tv=t*1.2-.3*g*u, post=post); f = motes(f, t, 30, (255, 236, 190), .7*float(g), 110); f = white(f, .97*sm(8.35, 8.9, t)**1.5, (214, 238, 255))
    if n in ("drive", "fade", "letgo"):
        s = scene("e1"); a, b, c = n == "drive", n == "fade", n == "letgo"; fl = 0 if a else sm(16.4, 19.6, t)*.72 if b else .72*(1-sm(42., 43.2, t)); sob = .8*np.sin(t*15)*max(0, .2+w(102, 1.1))
        nb = max(blinks(t, (10.95, 13.3, 17.05, 20.1), .36), sm(42.6, 43.2, t) if c else 0); mb = blinks(t, (9.8, 12.75, 18.2, 42.4), .26); g = 1.+7.4*nay if nay > .05 else 0; mo = min(1.05, .42+.75*mia)
        def post(im, t):
            im = talk(im, 523, 559, 26, 0, .8, g, 34); im = tear(im, [(474, 503), (471, 520), (472, 545), (482, 575)], (t-(10.2 if a else 17.6 if b else 41.9))/2.4, 2.3); im = tear(im, [(572, 500), (575, 520), (572, 548)], (t-(12.6 if a else 18.9 if b else 42.6))/2.2, 2.1); im = tear(im, [(233, 542), (233, 560), (240, 585)], (t-(11.6 if a else 17.2 if b else 41.7))/2., 2.2); im = pale(im, fl)
            return im if not c else glow(im, 360, 380, 330, (255, 250, 236), .75*sm(42.4, 44.4, t))
        cam = ease([(8.9, (520, 560, 430, 0)), (11., (512, 560, 400, 0)), (11.9, (352, 610, 640, .2)), (14.2, (330, 605, 590, -.4))], t) if a else ease([(16.2, (440, 590, 560, 0)), (18.2, (505, 565, 420, 0)), (20.8, (514, 555, 360, .3))], t) if b else C((370, 610, 690, 0), (366, 590, 640, 0))
        f = s.frame(t, cam, [(.7*w(41, .5), 1.5*br(3.4)+1.2*nay), (1.3*w(42, .7)+sob*.5+2*mia, 1.7*br(2.1, 1)+sob-1.6*mia), (1.6*w(43, 1.)+2.4*mia, 1.2*w(44, 1.))], [nb, nb, mb], mouth=mo, gain=lamp, shake=1.1 if not c else .4, tr=rt(t), tv=(t if a else t*.8) if not c else rt(t)*1.4, post=post)
        if a: f = white(f, 1-sm(8.9, 9.5, t), (214, 238, 255)); f = sweep(f, t, 12.4, 1.1, a=.5)
        if b: warm -= .7*fl
        if c: f = motes(f, t, 40, (255, 244, 215), .7, 80); f = white(f, sm(43.4, 44.5, t)**1.4)
    if n == "shed":
        s = scene("c3a"); bl = blinks(t, (15.3,), .24)
        f = s.frame(t, C((380, 560, 540, 0), (400, 560, 480, -.4)), [(3*k+.8*w(71, .6), 1.5*br(2.6)), (1.6*np.sin(t*1.8), 0), (.6*w(72, 1.4), .9*w(73, 1.2))], [bl], mouth=.45, gain=lamp, tv=.1+.6*k, post=lambda im, t: glow(im, 520, 560, 100+60*k, (255, 176, 70), .32+.38*k)); f = sweep(f, t, 14.1, .8, a=.6)
    if n == "plead":                   # the coin falls; Mia hears it
        s = scene("c4a"); z = t-20.9; bl = max(blinks(t, (21.3,), .24), .42*sm(22.2, 22.5, t)); tr = .8*np.sin(t*41)*max(0, w(91, 1.3)); q = sm(22.15, 22.6, t)
        f = s.frame(t, C((350, 630, 680, 0), (354, 622, 610, -.5)), [(1.5*w(92, .9)+tr, 2.4*br(1.8)+tr+9*q), (3.5*np.sin(t*1.7), 0), (0, 3*br(2.))], [bl, bl], mouth=.42+.1*br(1.8), gain=lamp, shake=1.2, post=lambda im, t: tear(tear(im, [(506, 412), (512, 455), (512, 520), (506, 585), (496, 618)], z/2.3, 3.4), [(322, 412), (318, 460), (322, 520), (344, 582)], (z-.9)/2.2, 3.2))
    if n == "coin":
        s = scene("e2"); g = np.exp(-((t-25.05)/.35)**2)+.9*np.exp(-((t-28.3)/.5)**2); o = sm(23.6, 24.5, t); warm = .3
        f = s.frame(t, ease([(23.6, (360, 640, 690, -2)), (25.2, (358, 690, 640, 0)), (29.2, (372, 726, 540, 1.2))], t), [(1.3*w(61, .9)+.7*np.sin(t*31)*max(0, w(62, 1.2)), 1.6*w(63, .8)+5*(1-o)), (6*(1-o)+1.2*w(64, .8), 10*(1-o)), (-5*(1-o), 1.*w(65, .8))], gain=lamp*(.75+.25*o), shake=.8,
            post=lambda im, t: glow(glow(im, 392, 690, 30, (255, 244, 214), .75*g), 350, 645, 150, (255, 220, 150), .16*g+.04)); f = sweep(f, t, 23.7, 1.1, a=.6); f = motes(f, t, 22, (190, 214, 255), .5, 60); f = white(f, sm(28.8, 29.2, t)**1.5, (190, 225, 255))
    if n == "memo":
        s = scene("d4"); warm = .5; g = sm(30.6, 31.5, t)
        f = s.frame(t, C((345, 690, 560, .4), (370, 740, 430, -.4)), [(-6*g+.8*w(51, .8), -8*g+.8*w(52, .8)), (.8*w(53, .9), 1.2*w(54, .9)+2*g), (2*np.sin(t*1.5), 0)], shake=.4, tr=t*.8, over=.10, post=lambda im, t: glow(glow(im, 370, 775, 24, (255, 248, 220), .9*np.exp(-((t-30.2)/.22)**2)), 415, 380, 210, (255, 196, 110), .10+.04*np.sin(t*2)))
        f = motes(f, t, 40, (255, 225, 160), .6, 150)*F32([.94, .98, 1.03]); f = white(f, max(1-sm(29.2, 29.7, t), sm(31.4, 31.8, t)**1.5), (190, 225, 255))
    if n == "mir":
        s = scene("c4b"); bl = blinks(t, (32.9, 35.35), .3); f = s.frame(t, C((360, 632, 670, 0), (362, 575, 490, -.4)), [((6*np.sin(t*2.4)+3*w(34))*(1-.8*sm(RS, RS+1, t)), .9*br(2.8)-1.5*tat)], [bl, bl], gain=lamp, shake=1-.8*sm(RS-.2, RS+.7, t), tr=rt(t), tv=rt(t), post=lambda im, t: tear(im, [(484, 516), (487, 545), (487, 585), (484, 604)], (t-33.9)/2.3, 3.2)); warm = .2; f = white(f, 1-sm(31.8, 32.2, t), (190, 225, 255))
    if n == "turn":
        s = scene("c5b"); bl = blinks(t, (36.1, 38.75, 41.2), .4); f = s.frame(t, C((345, 565, 620, 0), (290, 505, 440, -.4)), [(.7*w(97, .5)-.6*tat, 1.6*br(3.6)+1.4*tat), (0, 2.2*br(3.6)), (2*np.sin(t*2.1), 0)], [bl, bl], mouth=.6+1.7*tat, gain=lamp, shake=.35, tr=rt(t), tv=rt(t), post=lambda im, t: glow(tear(im, [(232, 484), (229, 510), (230, 550), (238, 585)], (t-38.4)/2.2, 2.3), 250, 460, 300, (255, 236, 200), .16*sm(38.8, 41.4, t)))
        f = motes(f, t, 26, (255, 240, 205), .6*float(sm(38.6, 40, t)), 80); f = white(f, .85*sm(41.25, 41.6, t))
    if n == "hosp":
        s = scene("e3"); warm = .45; a = t < 50.3; nl = 1-ease([(45.1, 0), (45.45, .3), (45.65, .1), (46.05, 1)], t); nl = max(nl, blinks(t, (47.9, 51.2), .26)); mb = blinks(t, (46.4, 49.3, 51.6), .26); sob = .7*np.sin(t*15)*max(0, .2+w(102, 1.1)); sh = np.exp(-max(0, t-50.5)*2.2)*(t >= 50.5)
        if a: s.mouth, mo = (308.5, 519, 12, -39, 3, 3.2, 26), .75+1.9*nay
        else: s.mouth, mo = (409, 436, 9, 2, 2.6, 2.6, 22), .8+2.*mia
        def post(im, t):
            im = tear(im, [(402, 386), (401, 402), (405, 420)], (t-45.6)/1.8, 2.2); im = tear(im, [(417, 380), (424, 405), (436, 432)], (t-48.6)/2., 2.2); im = tear(im, [(258, 466), (258, 488), (264, 515)], (t-46.4)/2.1, 2.2); return glow(im, 90, 260, 260, (255, 248, 226), .10+.03*np.sin(t*1.3))
        f = s.frame(t, ease([(44.6, (330, 560, 560, 0)), (46.6, (318, 520, 470, 0)), (50.2, (300, 530, 400, .3)), (50.8, (392, 440, 430, 0)), (52.3, (400, 430, 390, -.2))], t), [(.7*w(41, .5)+.8*nay, 1.6*br(3.4)-1.*nay), (.6*w(42, .6)+sob*.4+5*sh*0, 1.6*br(2.6, 1)+sob), (.6*w(43), .8*w(44))], [nl, mb], mouth=mo, shake=.35, post=post); f = motes(f, t, 26, (255, 240, 200), .5, 25); f = white(f, 1-sm(44.6, 45.3, t)); f = white(f, sm(52.05, 52.3, t)**1.4, (240, 232, 214))
    if n == "moto":
        s = scene("c5a"); warm = -.4; fl = .75+.25*np.sin(t*9)
        def post(im, t): im = glow(im, 254, 681, 16, (225, 235, 255), .7*fl); return glow(im, 350, 730, 110, (190, 205, 235), .12*fl)
        f = s.frame(t, C((390, 640, 640, 1.2), (392, 640, 520, -1.)), [(1.5*np.sin(t*2.2), 1.0*w(96))], shake=1.6, tr=t, post=post, gain=1.1); f = white(f, max(1-sm(52.3, 52.6, t), .8*np.exp(-((t-53.05)/.05)**2)), (240, 232, 214)); f = f*F32(1-sm(53.5, 53.7, t))
    if n == "fog":
        f = fogjeep(scene("c6x"), t, C((330, 700, 620, 0), (290, 715, 430, .3)), 53.9, 1.); warm = -.1; f = f*F32(sm(53.7, 53.85, t))
    if n == "binata":
        s = scene("e4"); bl = blinks(t, (56.12, 58.2, 59.6), .28); g = 1.2+7.6*bin_ if bin_ > .05 else 0; warm = .1
        f = s.frame(t, ease([(55.1, (372, 640, 600, 0)), (57.8, (374, 560, 470, 0)), (58.5, (374, 620, 640, 0)), (60, (374, 616, 620, .2))], t), [(.8*w(97, .5)+1.*bin_, 1.6*br(3.4)+.8*bin_), (.5*w(98), 1.3*br(3.4, .5)), (.4*w(99), .4*w(100))], [bl, bl], gain=lamp, shake=.5, post=lambda im, t: glow(talk(im, 381, 419, 31, -10.6, 2.2, g, 46), 238, 210, 190, (255, 206, 130), .07+.02*np.sin(t*2)))
        x = np.arange(OW)/OW; hz = np.interp(np.arange(OH)/OH, [0, .3, .62, 1], [.20, .02, .04, .26])[:, None]*(1+.5*np.sin(6.283*(x*1.1-t*.09))+.3*np.sin(6.283*(x*2.3+t*.06)+1))[None]*(1+1.5*(1-sm(55.1, 56, t))); f = f+(np.array([205, 190, 176], F32)-f)*hz[..., None].astype(F32); f = f*F32(1-.12*sm(58.3, 58.7, t))
    return card(caption(Image.fromarray(grade(f, i, warm)[..., ::-1]), t), t)
def sound():
    n = int(D*SR); T = np.arange(n)/SR; v = st.track().astype(float); e = np.sqrt(np.convolve(v**2, np.ones(4800)/4800, "same")); act = e > e.max()*.12; duck = np.convolve((e > e.max()*.08).astype(float), np.ones(9600)/9600, "same"); cur = lambda *k: np.interp(T, *zip(*k))
    def room(x, d=1.2, w=.3, seed=2):
        h = np.random.default_rng(seed).normal(0, 1, int(d*SR))*np.exp(-np.arange(int(d*SR))/SR*5/d); h /= np.sqrt((h**2).sum()); L = len(x)+len(h); return np.concatenate([x, np.zeros(len(h))])*(1-w)+np.fft.irfft(np.fft.rfft(x, L)*np.fft.rfft(h, L), L)*w
    R = rain(D+1)[:n]; r1 = R*cur((0, 1.1), (5.6, 1), (8.5, .6), (23.5, .85), (23.7, .6), (28.9, .6), (29.2, .2), (31.7, .2), (31.9, .8), (RS, .8), (RS+.8, .06), (RS+1.1, 0), (52.3, 0), (52.4, 1.2), (53.5, 1.1), (53.7, .1), (60, .08)); r2 = R[::-1]*cur((0, 0), (RB, 0), (RB+.8, .6), (42.5, 1.), (44.4, .1), (44.8, 0), (60, 0))*(1+.25*np.sin(6.283*.45*T))
    f0 = cur((0, 34), (3.2, 50), (5.6, 46), (7.2, 27), (9, 28), (14.2, 31), (16.2, 27), (21, 24), (31.8, 22), (RS+1, 17), (53.6, 20), (60, 24)); g = cur((0, 1.3), (3.2, 1.9), (5.6, 1.6), (7.2, .7), (14.2, .8), (16.2, .65), (23.6, .5), (29.2, .1), (31.8, .45), (RS+.8, .08), (41, .12), (44.4, 0), (53.7, 0), (54, .5), (55.1, .75), (60, .8))
    ph = 6.283*np.cumsum(f0*(1+.03*slow(n, 5, .6)+.006*slow(n, 6, 9)))/SR; en = sum(np.sin(ph*k+k*k)*a for k, a in ((1, .5), (2, 1), (3, .55), (4, .7), (6, .35), (8, .25), (10, .13), (12, .1)))*(1+.22*np.sin(ph/2)); en = en/np.sqrt((en**2).mean())*.85+.4*band(n, 60, 260, 7)
    f = np.zeros(n); A = lambda x, at, q: add(f, x, at, q)
    def chime(fs, d, q=2.2): t = np.arange(int(d*SR))/SR; return room(sum(np.sin(6.283*x*t+i)*np.exp(-t*q)*np.minimum(t/.01, 1)*(t > i*.11)/(1+i*.3) for i, x in enumerate(fs)), 2.2, .55)
    def whoosh(d, seed, lo=200, hi=1500): return band(int(d*SR), lo, hi, seed)*np.sin(np.linspace(0, np.pi, int(d*SR)))**2
    def rise(d, seed): return band(int(d*SR), 250, 3200, seed)*np.linspace(0, 1, int(d*SR))**3
    pad = lambda fs, d: (lambda t: room(sum(np.sin(6.283*x*(1+.0015*np.sin(t*2+i))*t+i) for i, x in enumerate(fs))*np.sin(np.pi*t/d)**1.2, 1.5, .5))(np.arange(int(d*SR))/SR)
    r = np.random.default_rng(9); A(hit(2.2), 0., .10)
    for x in np.arange(.2, 7., .55): t = np.arange(int(.2*SR))/SR; A(np.sin(6.283*(330+60*np.sin(t*18))*t)*np.sin(np.pi*t/.2)**2, x+r.uniform(-.06, .06), .008)      # the wheel creaks
    A(whoosh(.9, 21), .1, .016); A(whoosh(.8, 24), 2., .018); A(hit(1.6), 3.2, .10); A(hit(1.4), 4.55, .085); A(rustle(.5, 13), 3.4, .014); A(whoosh(.7, 25), 3.5, .018)
    for x in (3.9, 4.2): t = np.arange(int(.35*SR))/SR; A(room(np.sin(6.283*(2350*t-900*t*t))*np.sin(np.pi*t/.35)**1.5, .6), x, .006)      # tyres on the wet road
    A(pad((220, 277, 330, 440), 3.6), 5.9, .0060); A(chime((988, 1319, 1976), 2.4, 1.6), 7.0, .007); A(rise(.9, 26), 8., .012); A(hit(1.8), 8.9, .06); A(rustle(.5, 14), 9.0, .012); A(whoosh(1.1, 27), 12.4, .012)
    A(chime((659, 988), 2.4), 14.3, .009); A(whoosh(.9, 28), 14.1, .013); A(pad((165, 196, 247), 5.), 16.2, .0052)
    for x, q in ((21.95, .030), (22.32, .020), (22.55, .013), (22.7, .008)): A(coin(int(x*10) % 7), x, q)      # the coin falls and bounces
    A(rustle(.4, 15), 23.5, .012); A(chime((1318, 1976, 2637), 2), 25.0, .009); A(rise(.8, 29), 28.4, .014); A(hit(1.6), 29.2, .045); A(coin(2), 30.15, .016); A(pad((262, 330, 392, 523), 3.4), 29.1, .0066); A(chime((1318, 1976, 2637), 2), 30.2, .007)
    A(hit(2.4), 31.8, .085); A(pad((220, 262, 330, 440), 9.5), 33., .0050); A(pad((262, 330, 392, 523), 6.), 39., .0070); A(chime((988, 1319, 1568, 1976, 2637), 2.8, 1.3), 41.7, .010); A(rise(1.6, 30), 42.9, .018)
    for x in (45.0, 46.05, 47.1, 48.15, 49.2, 50.25, 51.3): t = np.arange(int(.11*SR))/SR; A(np.sin(6.283*988*t)*np.minimum(1, np.minimum(t, .11-t)/.008), x, .009)      # monitor
    for x in (45.4, 45.62, 46.35, 50.45, 51.9): t = np.arange(int(.13*SR))/SR; z = r.uniform(2900, 4100); A(room(np.sin(6.283*(z*t+r.uniform(-2200, 2600)*t*t))*np.sin(np.pi*t/.13)**2, .5, .4), x, .010)      # birds
    A(rise(.5, 31), 51.8, .020); A(hit(2.4), 52.3, .12); A(hit(1.4), 53.05, .08)
    for x, d in ((53.88, .16), (54.18, .5)): t = np.arange(int(d*SR))/SR; A(room(sum(np.tanh(1.8*np.sin(6.283*z*t)) for z in (415, 523))*np.minimum(1, np.minimum(t, d-t)/.012), 1.5, .45), x, .050)      # horn
    A(pad((196, 233, 294, 392), 5.4), 54.9, .0055); A(hit(2.4), 58.35, .10); t = np.arange(int(1.6*SR))/SR; A(room(sum(np.sin(6.283*z*t)*a for z, a in ((110, 1), (164.8, .6), (174.6, .5), (220, .3)))*np.minimum(t/.03, 1)*np.exp(-t*1.4), 1.6, .4), 58.35, .018)
    t = np.arange(int(.32*SR))/SR; th = np.sin(6.283*(62*t-28*t*t))*np.exp(-t*13)*np.minimum(t/.004, 1)
    for x in (2.55, 2.8, 4.9, 5.15, 15., 15.25, 20.9, 21.15, 58.9, 59.15): A(th, x, .065)      # heartbeat
    tone = band(n, 150, 2500, 41, -.3)*.0030*cur((0, .6), (44.4, .6), (45, 1), (52.2, 1), (52.4, .6), (60, .8)); bed = ((r1+r2)*.0125+en*.0095*g)*(1-.35*duck)+tone; o = v+bed+f; o[-2400:] *= np.linspace(1, 0, 2400); db = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9); print("voice %.1f  bed under voice %.1f  effects under voice %.1f dB" % (db(v[act]), db(bed[act]), db(f[act]))); o.astype(F32).tofile(f"{TMP}/a.f32")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", f"{TMP}/a.f32", "-af", f"volume={os.environ.get('GAIN', '10.4')}dB,alimiter=limit=0.82:level=disabled:release=80", "-ar", "48000", "-ac", "2", f"{TMP}/a.wav"], check=True)
    print(subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{TMP}/a.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr[-420:])
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "masks": s = mk3("e1"); g = s.im*(1-s.glass*.6)+np.array([255, 0, 255])*s.glass*.6; cv2.imwrite(f"{TMP}/m_e1.jpg", cv2.resize(np.hstack([g, s.plate]).astype(np.uint8)[:1300], None, fx=.45, fy=.45))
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
