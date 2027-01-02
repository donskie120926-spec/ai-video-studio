"""The whole 60 s film. python3 story.py [masks NAME... | still T... | part N of M | sound | join]"""
import sys, subprocess, json
import clip1
from clip1 import FONT
from engine import *
from PIL import ImageDraw, ImageFont
D = 60.; N = int(D*FPS); TMP = os.environ.get("OUT", "/tmp/claude-0/s/336841729364/scratchpad/film"); os.makedirs(TMP, exist_ok=True)
CUT = dict(b2=7.3, c2a=12., c2b=15.5, c3a=19., mir=23.1, c3b=24.3, c4a=28.2, c4b=33.9, c4c=37.4, c5a=41., c5b=44.6, c6a=49.4, c6b=54., coin=56.6, c6x=57.8, end=60.)
NAMES = list(CUT)
VO = [("tl_1_mia_bayad_po_A", 0, 1.35, .43, "mia"), ("tl_1_mia_bayad_po_A", 2.2, 5.48, 2.4, "mia"), ("2a_tatay_itago_mo_A", 0, 1.56, 10.15, "tatay"), ("2b_lola_bayad_A", 0, 2.76, 12.3, "lola"),
      ("tl_3a_mia_teka_A", 0, 3.23, 19.7, "mia"), ("tl_3b_mia_tay_para_A", 0, 2.27, 24.6, "mia"), ("tl_4a_mia_iniwan_A", .9, 5.95, 28.6, "mia"), ("4b_tatay_ulan_A", 0, 1.64, 35.2, "tatay"),
      ("tl_5a_mia_teka_ako_A", 0, 2.27, 41.9, "mia"), ("5b_tatay_hindi_ka_pa_A", 0, 3.23, 45.7, "tatay"), ("6_tatay_walang_bayad_A", 1.0, 3.97, 50.0, "tatay")]
TAKES = f"{HERE}/../audio/takes"
WT = json.load(open(f"{HERE}/../audio/word_timings.json"))
GROUPS = {("tl_1_mia_bayad_po_A", 0): [2], ("tl_1_mia_bayad_po_A", 2.2): [1, 5], "2b_lola_bayad_A": [1, 3], "tl_3a_mia_teka_A": [4, 2], "tl_3b_mia_tay_para_A": [2, 2], "tl_4a_mia_iniwan_A": [5, 2, 5], "tl_5a_mia_teka_ako_A": [1, 2], "5b_tatay_hindi_ka_pa_A": [5, 1], "6_tatay_walang_bayad_A": [2, 3]}
KEY = {"patay.", "Itago", "bababa...", "anak.", "Para", "Para!", "para!", "kami,", "pababain?", "ulan.", "ako", "bayad...", "na!"}
def caps():
    out = []
    for f, s, e, at, w in VO:
        ws = [(x.replace("PABABAIN", "pababain").replace("PARA", "Para"), max(at, a-s+at), b-s+at) for x, a, b in WT[f] if a >= s-.01 and a < e]; i = 0
        for n in GROUPS.get((f, s)) or GROUPS.get(f) or [len(ws)]: out.append(ws[i:i+n]); i += n
    return [(g, min(g[-1][2]+.35, out[k+1][0][1]-.07 if k+1 < len(out) else 99)) for k, g in enumerate(out)]
CAPS = caps()
def caption(im, t):
    for g, end in CAPS:
        if not g[0][1]-.06 <= t < end: continue
        lines = [g] if len(g) < 4 else [g[:2], g[2:]] if len(g) == 4 or g[0][0] == "Sampung" else [g[:3], g[3:]]; y = 1345 if CUT["c4a"] < t < CUT["c4b"] else 1395; d = ImageDraw.Draw(im)
        for ln in lines:
            fs = [ImageFont.truetype(FONT, 100 if w in KEY else 84) for w, *_ in ln]; ws = [d.textlength(w, font=f) for (w, *_), f in zip(ln, fs)]; x = (OW-sum(ws)-24*(len(ln)-1))/2
            for (w, a, b), f, wd in zip(ln, fs, ws):
                if t >= a-.06: d.text((x, y+int(10*(1-sm(a-.06, a+.06, t)))), w, font=f, anchor="ls", fill=(255, 205, 60) if w in KEY or a-.06 <= t < b+.05 and len(g) > 1 else "white", stroke_width=9, stroke_fill=(12, 14, 22))
                x += wd+24
            y += 112
    return im
def track(who=None):
    o = np.zeros(int(D*48000), F32)
    for f, s, e, at, w in VO:
        if who and w != who: continue
        a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{TAKES}/{f}.mp3", "-f", "f32le", "-ac", "1", "-ar", "48000", "-"], capture_output=True, check=True).stdout, F32)
        c = a[int(s*48000):int(e*48000)].copy(); n = 960; c[:n] *= np.linspace(0, 1, n); c[-n:] *= np.linspace(1, 0, n); r = abs(c) > abs(c).max()*.08; c *= .11/np.sqrt((c[r]**2).mean()); i = int(at*48000); o[i:i+len(c)] += c
    return o
def openness(who):
    v = track(who); h = 48000//FPS; r = np.array([np.sqrt((v[max(0, i*h-400):i*h+h+400]**2).mean()) for i in range(N)])/.135
    return np.clip(np.convolve(np.pad(r, 1, "edge"), [.2, .6, .2], "valid"), 0, 1.15)**.8

def mk(n):
    if n == "A": return clip1.A()
    if n == "B":
        s = clip1.B(); s.mouth2 = (664, 498.5, 31, 6, 1.2, 1.4, 34); return s
    if n == "c2a": return Scene("c2a", windows=[[(150, 440), (138, 260), (142, 232), (160, 217), (548, 217), (566, 235), (560, 380), (548, 537), (178, 540), (158, 520)], [(607, 250), (720, 222), (720, 725), (600, 592)]],
        solid=[[(198, 190), (508, 190), (508, 243), (198, 243)], [(215, 545), (222, 527), (300, 508), (420, 508), (480, 530), (480, 545)], [(612, 318), (662, 318), (662, 402), (612, 402)]],
        occ=[[(425, 400), (560, 400), (560, 545), (425, 545)], [(560, 560), (620, 560), (720, 700), (720, 740), (560, 700)], [(335, 240), (396, 240), (396, 328), (335, 328)], [(600, 240), (640, 240), (640, 600), (600, 600)]],
        hide=[[(420, 400), (570, 400), (570, 545), (420, 545)]], vp=(360, 385), speed=.75, blobs=[(530, 580, 85, 130), (520, 720, 130, 120), (385, 690, 60, 50), (368, 280, 30, 45), (100, 620, 150, 260)])
    if n == "c2b":
        s = Scene("c2b", mode="still", rain=0, blobs=[(600, 800, 120, 190), (345, 560, 70, 190)], vp=(345, 500)); sh = (s.H, s.W)
        m = poly(sh, [(288, 720), (282, 480), (298, 400), (330, 378), (372, 384), (384, 430), (398, 500), (404, 590), (388, 720)], 14)[..., None]
        a = s.im.copy(); L, R = a[:, int(276*K):int(284*K)].mean(1), a[:, int(408*K):int(416*K)].mean(1); x = np.clip((np.arange(s.W)/K-284)/(408-284), 0, 1)[None, :, None]; f = L[:, None]*(1-x)+R[:, None]*x
        f = cv2.GaussianBlur(f.astype(F32), (0, 0), 6); s.gone = f; s.lola = m; r = np.random.default_rng(4).normal(0, 1, (s.H//16, s.W//16)).astype(F32)
        nz = cv2.resize(cv2.GaussianBlur(r, (0, 0), 1.6), (s.W, s.H), interpolation=cv2.INTER_CUBIC); s.nz = (nz/nz.std()*.13+np.linspace(1.35, -.35, s.H)[:, None]*0+np.clip((720-np.arange(s.H)/K)/340, 0, 1)[:, None])[..., None].astype(F32); return s
    if n == "c3a":
        s = Scene("c3a", mode="pan", windows=[[(250, 172), (290, 170), (400, 118), (500, 68), (620, 22), (690, 0), (720, 0), (720, 952), (560, 905), (395, 852), (330, 830), (288, 795), (276, 600), (264, 400)]],
        occ=[[(240, 330), (285, 330), (285, 740), (240, 740)], [(270, 786), (398, 800), (398, 872), (270, 872)]], vp=(500, 560), blobs=[(130, 620, 170, 420), (240, 560, 50, 90), (330, 830, 90, 70)],
        eyes=[(204, 501, 21, -17, 15, 16, 9, .9)], mouth=(251, 604, 13, -12, 1.6, 3.2, 40)); s.path = [(0, (62, 0, .97)), (1, (-26, 0, 1.05))]; return s
    if n == "c3b": return Scene("c3b", windows=[[(0, 283), (92, 326), (98, 522), (0, 556)], [(110, 335), (168, 352), (174, 492), (112, 512)], [(178, 395), (186, 366), (205, 358), (496, 356), (518, 375), (528, 480), (520, 495), (180, 495)], [(262, 490), (300, 490), (300, 612), (262, 612)], [(546, 352), (632, 325), (638, 532), (552, 492)], [(656, 318), (720, 285), (720, 588), (660, 545)]],
        solid=[[(248, 330), (264, 330), (264, 600), (248, 600)], [(446, 330), (458, 330), (458, 440), (446, 440)], [(0, 540), (100, 505), (100, 530), (0, 575)]],
        occ=[[(0, 280), (720, 280), (720, 640), (0, 640)]], hide=[[(195, 330), (450, 330), (450, 620), (195, 620)]], vp=(350, 440), flow=-1, speed=1.5, blue=17, blobs=[(312, 480, 75, 110), (222, 380, 34, 60), (505, 560, 110, 150), (510, 760, 230, 150)],
        eyes=[(486.5, 520.5, 15.5, 2, 5.5, 5.5, 5, .7), (533.5, 520.5, 15.5, -2, 5.5, 5.5, 5, .7)], mouth=(298.5, 467, 11.5, -8, 5, 6, 14))
    if n == "c4a": return Scene("c4a", windows=[[(124, 428), (136, 406), (240, 404), (246, 610), (239, 682), (141, 683), (136, 592), (122, 566)], [(84, 440), (98, 428), (110, 430), (107, 561), (75, 562), (78, 470)], [(0, 376), (48, 402), (44, 506), (0, 491)], [(0, 509), (40, 521), (34, 560), (0, 576)]], occ=[[(75, 395), (260, 395), (260, 700), (75, 700)]],
        vp=(165, 545), flow=-1, speed=1.1, blobs=[(420, 420, 250, 330), (230, 600, 45, 130), (470, 1000, 300, 300)], eyes=[(318, 385, 35, 9, 25, 25, 12, 1.2), (489, 384, 45, -4, 24, 25, 12, 1.2)], mouth=(404, 546, 50, 3, 19, 19, 84))
    if n == "c4b": return Scene("c4b", windows=[[(0, 418), (30, 418), (28, 560), (48, 602), (110, 624), (300, 637), (500, 636), (640, 632), (680, 604), (698, 560), (698, 418), (720, 418), (720, 1275), (0, 1275)]], occ=[[(238, 625), (462, 625), (462, 1005), (238, 1005)]], hide=[[(225, 600), (475, 600), (475, 1015), (225, 1015)]],
        vp=(330, 990), speed=.7, blobs=[(360, 830, 130, 190)], eyes=[(291, 503, 38, -2, 10.5, 13, 14, 1), (450, 502, 42, 4, 11, 13, 14, 1)])
    if n == "c4c": return Scene("c4c", mode="crawl", windows=[[(230, 145), (300, 108), (400, 58), (500, 5), (520, 0), (720, 0), (720, 950), (560, 905), (440, 870), (425, 790), (420, 720), (300, 790), (262, 790), (240, 400)]], occ=[[(225, 270), (392, 270), (392, 800), (225, 800)], [(280, 715), (440, 715), (440, 890), (280, 890)]],
        blobs=[(160, 560, 230, 330), (370, 830, 110, 130)], eyes=[(252, 538, 40, -14, 31, 32, 14, 1.4)], mouth=(318, 691, 21, -14, 3, 6, 60))
    if n == "c5a": return Scene("c5a", mode="still", windows=[[(0, 0), (720, 0), (720, 1275), (0, 1275)]], blobs=[(445, 785, 130, 60)], vp=(330, 600))
    if n == "c5b": return Scene("c5b", windows=[[(23, 300), (28, 276), (45, 252), (80, 233), (160, 228), (720, 232), (720, 612), (610, 613), (440, 611), (385, 628), (345, 630), (330, 590), (200, 562), (118, 566), (104, 580), (80, 586), (47, 598), (40, 560), (32, 440)]], solid=[[(440, 215), (446, 200), (690, 200), (700, 215), (697, 300), (680, 314), (460, 308), (442, 295)]],
        occ=[[(100, 295), (385, 295), (385, 625), (100, 625)], [(505, 308), (612, 308), (612, 486), (505, 486)]], hide=[[(495, 300), (625, 300), (625, 495), (495, 495)]], vp=(520, 475), speed=.6, blobs=[(240, 480, 130, 180), (210, 740, 230, 150), (560, 400, 45, 75)],
        eyes=[(244, 470, 23, 1, 10, 10, 8, .8), (322.5, 472.5, 18, 5, 9, 9, 7, .8)], mouth=(274, 564.5, 33, 3, 3.6, 4.2, 48))
    if n == "c6a": return Scene("c6a", mode="still", rain=0, blobs=[(190, 330, 150, 200), (610, 430, 150, 200), (365, 680, 110, 130)], eyes=[(247, 336, 14, 12, 4, 6, 7, .7), (530, 432, 21, 4, 13, 13, 8, .9)], mouth=(224, 409, 21, 20, 3.5, 6, 38))
    if n == "c6b": return Scene("c6b", mode="still", rain=0, blobs=[(140, 520, 170, 240), (510, 580, 120, 130), (320, 1000, 330, 200), (330, 900, 110, 50)], eyes=[(446, 580, 16, 5, 10, 10, 7, .8), (513, 582, 18, 3, 10, 10, 7, .8), (169, 447, 17, 4, 4, 6, 8, .8), (231, 438, 15, -4, 4, 6, 8, .8)], signs=[([(150, 1000), (440, 1000), (440, 1034), (150, 1034)], dict(ink=(128, 134, 132)))])
    if n == "c6x":
        s = Scene("c6x", mode="still", rain=0, vp=(360, 600)); sh = (s.H, s.W); s.jeep = poly(sh, [(70, 860), (70, 740), (140, 670), (200, 660), (215, 600), (300, 590), (420, 595), (640, 615), (660, 790), (600, 850), (300, 880)], 44)[..., None]
        g = cv2.resize(s.im, (90, 160), interpolation=cv2.INTER_AREA); f = cv2.resize(cv2.GaussianBlur(g, (0, 0), 7), (s.W, s.H), interpolation=cv2.INTER_CUBIC); s.fog = f*.3+np.array([226, 206, 186], F32)*.7; return s
S = {}
def scene(n):
    if n not in S:
        while len(S) > 2: S.pop(next(iter(S)))
        S[n] = mk(n); S[n].paint = n in ("c3a", "c4a", "c4b", "c4c", "c5b", "c6a")
    return S[n]
def glow(im, x, y, r, c, a):       # soft light added around a point (scene units)
    if a <= .003: return im
    h, w = im.shape[:2]; X = cv2.resize(np.exp(-((np.arange(0, w, 8)/K-x)/r)**2)[None], (w, 1)); Y = cv2.resize(np.exp(-((np.arange(0, h, 8)/K-y)/r)**2)[:, None], (1, h)); im += (Y*X)[..., None].astype(F32)*np.array(c[::-1], F32)*F32(a); return im
def tear(im, pts, p, r=2.6, a=1.):  # a drop sliding along pts
    if not 0 < p < 1: return im
    i = p*(len(pts)-1); k = min(int(i), len(pts)-2); q = i-k; x = pts[k][0]*(1-q)+pts[k+1][0]*q; y = pts[k][1]*(1-q)+pts[k+1][1]*q; X, Y, R = int(x*K), int(y*K), int(r*K*4)
    if Y-R*3 < 0 or Y+R > im.shape[0]: return im
    m = np.zeros((R*4, R*2), np.uint8); cv2.ellipse(m, (R, R*3), (int(r*K*.8), int(r*K*1.25)), 0, 0, 360, 255, -1, cv2.LINE_AA); cv2.line(m, (R, R*3), (R, R), 90, max(1, int(r*K*.5)), cv2.LINE_AA)
    m = cv2.GaussianBlur(m, (0, 0), 1).astype(F32)[..., None]/255*a*min(1, p*8, (1-p)*8); sl = np.s_[Y-R*3:Y+R, X-R:X+R]; im[sl] = im[sl]*(1-.18*m)+m*np.array([95, 85, 78], F32); cv2.circle(im, (X-int(r*K*.25), Y-int(r*K*.35)), max(1, int(r*K*.22)), (250, 246, 240), -1, cv2.LINE_AA); return im
def motes(f, t, n, c, a, up=60, seed=6):
    L = np.zeros((OH//2, OW//2), np.uint8); r = np.random.default_rng(seed).uniform(0, 1, (n, 5))
    for x, y, z, q, w in r: cv2.circle(L, (int(((x+.03*np.sin(t*(.5+q)+w*6)) % 1)*OW/2*8), int(((y-up*t*(.4+z)/OH) % 1)*OH/2*8)), int((1+2.2*z)*8), int(255*(.25+.75*q)*(.5+.5*np.sin(t*(1+w*2)+q*6))), -1, cv2.LINE_AA, 3)
    return f+cv2.resize(cv2.GaussianBlur(L, (0, 0), 1.6), (OW, OH)).astype(F32)[..., None]*np.array(c[::-1], F32)/255*F32(a)
def sweep(f, t, at, d, c=(255, 180, 90), a=.5):  # a light passing outside, left to right
    p = (t-at)/d
    if not 0 < p < 1: return f
    x = np.exp(-((np.arange(OW)/OW-(1.5-2*p))/.32)**2)*np.sin(np.pi*p); return f*(1+x[None, :, None].astype(F32)*np.array(c[::-1], F32)/255*F32(a))
RT = [(0, 0), (35.9, 35.9), (36.7, 36.25), (37.2, 36.2), (38.2, 35.3)]
def rt(t):                         # rain time: runs, stops, then runs backwards
    if t < 35.9: return t
    if t < 37.0: q = t-35.9; return 35.9+q-q*q/2.2
    q = t-37.0; return 36.45-(q*q/2 if q < .9 else .405+(q-.9)*.9)
OP = {}
def shot(t, i):
    if t < CUT["b2"]: return clip1.shot(t, i, OPN("mia")[i])
    n = next(a for a, b in zip(NAMES, NAMES[1:]) if CUT[a] <= t < CUT[b]); u = t-CUT[n]; L = CUT[NAMES[NAMES.index(n)+1]]-CUT[n]; k = u/L; w = lambda s, f=1.: wob(t, s, f); br = lambda p, q=0: np.sin(t*2*np.pi/p+q)
    mia, tat, lola = (OPN(x)[i] for x in ("mia", "tatay", "lola")); lamp = 1+.018*w(21, 2.2)-.05*max(0, w(22, 3)-.75); warm = .5+.5*w(23, .4); C = lambda a, b, e=1.: ease([(0, a), (1/e, b)], k)
    if n == "b2":
        s = scene("B"); s.mouth = s.mouth2; bl = blinks(t, (9.9,), .22); td = max(blinks(t, (8.95, 11.2), .55), .55*(1-sm(8.2, 8.7, t)))
        cam = ease([(7.4, (258, 775, 455, 0)), (9.3, (492, 470, 425, .5)), (12.2, (497, 452, 385, .5))], t)
        f = s.frame(t, cam, [(1.2*w(41, .6)-1.5, 1.5*br(3.4)-3), (2.2*np.sin(t*1.9), 0), (2.2*np.sin(t*1.7+1), 0), (.7*w(44, 2), 1.2*w(45, 1.5)+4*sm(7.55, 7.8, t)*(1-sm(7.95, 8.3, t))), (.5*w(46, .5), 2.1*br(3.9, 1)+1.2*tat)], [bl, bl, td, td], mouth=1+3.4*tat, gain=lamp)
    if n == "c2a":
        s = scene("c2a"); nod = lola; give = np.sin(np.pi*sm(12.4, 13.5, t))
        f = s.frame(t, C((404, 455, 500, 0), (412, 462, 448, -.4)), [(.6*w(51, .6)-1.2*nod, 1.2*br(3.3)+1.6*nod), (0, 1.3*br(3.3)), (-2.5*give+.6*w(52, 1.5), 1.5*give), (4*np.sin(t*2.6)+2*w(34), 0), (0, 1.6*br(3.8))], gain=lamp, shake=1-.6*sm(14.9, 15.5, t), tv=t if t < 14.6 else 14.6+(t-14.6)*(1-.45*(t-14.6)),
            post=lambda im, t: glow(glow(im, 368, 692, 34, (255, 200, 110), .55+.25*np.sin(t*5)), 385, 690, 110, (255, 170, 80), .13+.05*np.sin(t*5)))
        f *= 1+.5*sm(15.1, 15.5, t)
    if n == "c2b":
        s = scene("c2b"); p = sm(16.5, 18.5, t); bob = abs(np.sin(u*3.4))
        def post(im, t):
            a = np.clip((s.nz-(-.25+1.75*p))/-.22, 0, 1)*s.lola; im = im*(1-a)+s.gone*a
            return glow(im, 345, 500, 260, (255, 246, 226), .015+.42*sm(16.5, 18.5, t)*(1-.35*sm(18.5, 19, t))+.015*np.sin(t*3))
        f = s.frame(t, C((360, 630, 690, 0), (366, 600, 622, .3)), [(14*sm(17.4, 17.9, t)+w(61, .7), 1.6*br(2.6)+4*sm(17.4, 17.7, t)), (1.2*np.sin(u*3.4), 1.5*bob-3*k)], post=post, shake=.35, gain=1.); warm = .2
        f = motes(f, t, 46, (255, 240, 205), .75*sm(16.4, 17.2, t), 170)
    if n == "c3a":
        s = scene("c3a"); bl = blinks(t, (19.55, 21.4), .24); g = .5+.5*np.sin(t*2.1)
        f = s.frame(t, C((366, 600, 670, 0), (344, 585, 560, -.5)), [(2.5*k*2+.8*w(71, .6), 1.5*br(3.1)+.8*mia), (1.6*np.sin(t*1.8), 0), (.6*w(72, 1.4), .9*w(73, 1.2))], [bl], mouth=.5+2.3*mia, gain=lamp, tv=k,
            post=lambda im, t: glow(glow(im, 520, 560, 95, (255, 176, 70), .26+.08*g), 300, 560, 190, (255, 160, 70), .10+.12*k))
    if n == "mir":
        s = scene("A"); wide = sm(23.35, 23.6, t); sh = 1+1.4*sm(23.7, 24.1, t)
        f = s.frame(t, C((566, 366, 292, 0), (560, 352, 256, .3)), [(0, 1.5*br(3)), (7*np.sin(t*3.4), 0), (0, 0)], [-.35*wide]*2 if False else [blinks(t, (23.25,), .2)]*2, gain=lamp, shake=sh, tv=t+1.5*sm(23.6, 24.3, t)); f = sweep(f, t, 23.05, 1.1, a=.75)
    if n == "c3b":
        s = scene("c3b"); hits = [24.72, 25.22, 26.02, 26.5]; h = max([np.exp(-max(t-a, 0)*13)*(t >= a) for a in hits]+[0]); up = max([sm(a-.16, a-.03, t)*(t < a) for a in hits]+[0]); td = blinks(t, (25.6, 27.3), .3)
        f = s.frame(t, C((360, 640, 690, 0), (388, 632, 600, .4)), [(1.5*w(81, 1.6)+2*mia, 1.6*w(82, 1.7)+3*h-1.5*mia), (.5*w(83, 2), 9*up*0-9*h+6*up), (.7*w(84, .8), 1.6*br(2.4)), (1.4*w(85, 1.8), 1.0*w(86, 1.6))], [td, td], mouth=.25+1.05*mia, gain=lamp, shake=1.9, tv=t*1.05); f = sweep(sweep(f, t, 24.2, .9, a=.95), t, 27.2, .7, (190, 205, 255), .25)
    if n == "c4a":
        s = scene("c4a"); bl = blinks(t, (28.5, 31.6, 33.5), .26); tr = .8*np.sin(t*41)*max(0, w(91, 1.3))
        def post(im, t):
            im = tear(im, [(506, 412), (512, 455), (512, 520), (506, 585), (496, 618)], (t-29.6)/2.6, 3.4); return tear(im, [(322, 412), (318, 460), (322, 520), (344, 582)], (t-31.7)/2.4, 3.2)
        f = s.frame(t, C((360, 636, 700, 0), (362, 620, 652, -.5)), [(1.3*w(92, .9)+tr, 2.2*br(2.3)-2*mia+tr), (3.5*np.sin(t*1.7), 0), (0, 3*br(2.3))], [bl, bl], mouth=.10+1.0*mia, gain=lamp, post=post)
    if n == "c4b":
        s = scene("c4b"); bl = blinks(t, (34.5, 36.0), .42); tv = t if t < 35.9 else rt(t)*1.
        f = s.frame(t, C((360, 636, 690, 0), (362, 622, 606, .2)), [(9*np.sin(t*2.2)+3*w(34), 0)], [bl, bl], gain=lamp, shake=1-.75*sm(35.8, 36.8, t), tr=rt(t), tv=tv, post=lambda im, t: tear(im, [(484, 516), (487, 545), (487, 585), (484, 604)], (t-34.3)/2.4, 3.2))
    if n == "c4c":
        s = scene("c4c"); bl = blinks(t, (38.6, 40.3), .26)
        f = s.frame(t, C((366, 610, 670, 0), (372, 590, 590, .3)), [(1.0*w(93, .6)+3*k, 1.8*br(3)), (1.0*w(94, 1.2)+3*np.sin(np.pi*sm(37.8, 39, t)), .9*w(95, 1.3))], [bl, bl*.8], mouth=.55, gain=lamp, shake=.3, tr=rt(t))
    if n == "c5a":
        s = scene("c5a"); an = -t*2.6; cx, cy = 181*K, 704*K
        def post(im, t):
            R = 44*K; y, x = np.mgrid[int(cy-R):int(cy+R), int(cx-R):int(cx+R)].astype(F32); a, b, tl = 33*K, 29*K, .35; c, q = np.cos(tl), np.sin(tl); dx, dy = x-cx, y-cy; U = (dx*c+dy*q)/a; V = (-dx*q+dy*c)/b; r = np.hypot(U, V); ca, sa = np.cos(an), np.sin(an); U2, V2 = U*ca-V*sa, U*sa+V*ca
            m = np.clip((.92-r)/.08, 0, 1)[..., None]; sx = cx+U2*a*c-V2*b*q; sy = cy+U2*a*q+V2*b*c; sl = np.s_[int(cy-R):int(cy+R), int(cx-R):int(cx+R)]; im[sl] = im[sl]*(1-m)+cv2.remap(s.im, sx.astype(F32), sy.astype(F32), cv2.INTER_LINEAR)*m
            fl = .75+.25*np.sin(t*9)-.5*(np.sin(t*2.3+1) > .93); im = glow(im, 254, 681, 16, (225, 235, 255), .7*fl); return glow(im, 350, 730, 110, (190, 205, 235), .10*fl)
        f = s.frame(t, ease([(0, (362, 560, 680, 0)), (.6, (382, 632, 606, 0)), (1, (384, 640, 592, .5))], k), [(1.5*np.sin(t*2.2), 1.0*w(96))], shake=.5, tr=rt(t), post=post, gain=1.08); warm = -.4
    if n == "c5b":
        s = scene("c5b"); bl = blinks(t, (45.1, 47.6, 49.0), .34)
        f = s.frame(t, C((345, 560, 610, 0), (300, 512, 512, -.4)), [(.7*w(97, .5)-.6*tat, 1.6*br(3.6)+1.4*tat), (0, 2.2*br(3.6)), (6*np.sin(t*2.1)+2*w(34), 0)], [bl, bl], mouth=.75+1.5*tat, gain=lamp, shake=.5, tr=rt(t), tv=rt(t)*1., post=lambda im, t: tear(im, [(232, 484), (229, 510), (230, 550), (238, 585)], (t-46.6)/2.8, 2.3))
    if n == "c6a":
        s = scene("c6a"); td = blinks(t, (51.0, 53.2), .4); mb = blinks(t, (50.2, 52.6), .26); warm = .35
        def post(im, t):
            im = tear(im, [(238, 350), (232, 372), (228, 395)], (t-51.4)/1.6, 2.0); im = tear(im, [(541, 448), (540, 480), (534, 520)], (t-50.4)/2.2, 2.2); return glow(im, 380, 330, 250, (255, 247, 232), .06+.06*k+.02*np.sin(t*2))
        f = s.frame(t, C((364, 620, 690, 0), (358, 590, 610, .3)), [(.8*w(98, .5)+1.2*tat, 1.8*br(3.5)+1.2*tat), (.7*w(99, .6), 1.6*br(3)), (.6*w(100, 1.2), 1.1*w(101, 1.1)-2*np.sin(np.pi*sm(49.9, 50.9, t)))], [td, mb], mouth=.7+1.0*tat, shake=.25, post=post); f = motes(f, t, 34, (255, 244, 215), .6, 60)
        f = f+(255-f)*F32(sm(53.45, 53.95, t)**1.4)
    if n in ("c6b", "coin"):
        s = scene("c6b"); e = 1-ease([(54.7, 0), (55.0, .35), (55.15, .1), (55.55, 1)], t); e = max(e, blinks(t, (56.0,), .22)); sob = .9*np.sin(t*15)*max(0, .3+w(102, 1.1)); warm = .55; op_ = sm(56.7, 57.1, t)
        def post(im, t):
            im = tear(im, [(146, 456), (142, 475), (146, 500), (160, 520)], (t-54.8)/1.7, 2.3); im = glow(im, 610, 170, 230, (255, 236, 180), .10+.03*np.sin(t*1.7)); q = np.exp(-((t-57.15)/.16)**2)+.7*np.exp(-((t-56.2)/.12)**2); return glow(im, 303, 890, 15, (255, 250, 235), .9*q)
        cam = C((362, 610, 690, 0), (380, 600, 610, .2)) if n == "c6b" else C((312, 905, 372, 0), (310, 903, 318, -.3))
        f = s.frame(t, cam, [(.4*w(103), 1.3*br(2.2)+sob), (0, .8*br(3.4)), (0, 1.6*br(3.4)), (.5*w(104, 1.1), .8*w(105, 1.1))], [e, e, .25+.5*blinks(t, (55.3,), .4), .25+.5*blinks(t, (55.3,), .4)], shake=.25, post=post); f = motes(f, t, 26, (255, 240, 200), .5, 25); f = f+(255-f)*F32(1-sm(54., 54.7, t))
    if n == "c6x":
        s = scene("c6x"); g = sm(58.7, 59.8, t)*.72; warm = -.1
        def post(im, t):
            hon = np.exp(-((t-58.25)/.12)**2)+np.exp(-((t-58.6)/.16)**2)
            for x, y in ((133, 739), (185, 739)): im = glow(im, x, y, 26, (255, 236, 180), .5+.6*hon); im = glow(im, x-20, y+20, 90, (255, 220, 160), .13+.22*hon)
            a = s.jeep*F32(g); return im*(1-a)+s.fog*a
        f = s.frame(t, C((364, 640, 690, 0), (364, 650, 622, 0)), shake=.2, post=post); x = np.arange(OW)/OW; hz = np.interp(np.arange(OH)/OH, [.3, .5, .66, .8], [0, .22, .24, 0])[:, None]*(1+.5*np.sin(6.283*(x*1.1-t*.09))+.3*np.sin(6.283*(x*2.3+t*.06)+1))[None]; f = f+(np.array([205, 190, 176], F32)-f)*(hz*(.55+1.9*g))[..., None].astype(F32); f = f*F32(1-sm(59.7, 60, t))
    return caption(Image.fromarray(grade(f, i, warm)[..., ::-1]), t)
def OPN(w):
    if w not in OP: OP[w] = openness(w)
    return OP[w]
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "masks":
        for n in sys.argv[2:]: s = mk(n); g = s.im*(1-s.glass)+np.array([255, 0, 255])*s.glass; cv2.imwrite(f"{TMP}/m_{n}.jpg", cv2.resize(np.hstack([g, np.broadcast_to(s.plate, s.im.shape)]).astype(np.uint8), None, fx=.26, fy=.26))
    if c == "still":
        for t in map(float, sys.argv[2:]): shot(t, int(round(t*FPS))).save(f"{TMP}/s{t:05.2f}.jpg", quality=92)
    if c == "part":                 # frames are split into blocks so every worker gets a fair share
        n, m = int(sys.argv[2]), int(sys.argv[3]); B = 60
        for b in ([int(x) for x in sys.argv[4].split(",")][n::m] if len(sys.argv) > 4 else range(n, N//B, m)):
            out = f"{TMP}/p{b:03d}.mp4"; p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-threads", "1", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
            for i in range(b*B, (b+1)*B): p.stdin.write(np.asarray(shot(i/FPS, i)).tobytes())
            p.stdin.close(); assert p.wait() == 0
    if c == "sound":
        from sfx import *
        n = int(D*SR); T = np.arange(n)/SR; v = track().astype(float); e = np.sqrt(np.convolve(v**2, np.ones(4800)/4800, "same")); act = e > e.max()*.12
        cur = lambda *k: np.interp(T, *zip(*k)); duck = np.convolve((e > e.max()*.08).astype(float), np.ones(9600)/9600, "same")
        def room(x, d=1.2, w=.3, seed=2):
            h = np.random.default_rng(seed).normal(0, 1, int(d*SR))*np.exp(-np.arange(int(d*SR))/SR*5/d); h /= np.sqrt((h**2).sum()); L = len(x)+len(h); return np.concatenate([x, np.zeros(len(h))])*(1-w)+np.fft.irfft(np.fft.rfft(x, L)*np.fft.rfft(h, L), L)*w
        R = rain(D+1)[:n]; back = R[::-1]; r1 = R*cur((0, 1), (5.75, 1), (6, .5), (7.2, 1), (15.5, .8), (19, 1), (35.7, 1), (36.5, .1), (36.9, 0), (60, 0)); r2 = back*cur((0, 0), (36.9, 0), (37.8, .75), (41, .75), (41.05, 1.35), (44.6, 1.35), (44.65, .6), (48.9, .6), (49.8, 0), (60, 0))*(1+.25*np.sin(6.283*.45*T))
        f0 = cur((0, 33), (14.6, 33), (15.5, 19), (18.8, 19), (19.2, 30), (23.5, 32), (24.6, 52), (27.8, 50), (28.6, 36), (35.8, 34), (36.9, 22), (45, 24), (49.6, 17), (57.6, 20), (60, 27)); g = cur((0, 1), (5.75, 1), (6, .4), (7.2, 1), (14.8, 1), (15.6, .45), (19, .55), (20, .8), (23.5, .9), (24.6, 1.9), (27.8, 1.8), (28.8, .75), (35.8, .7), (36.7, .15), (45, .4), (49.6, .15), (50, 0), (57.7, 0), (58, .55), (59.7, 0), (60, 0))
        ph = 6.283*np.cumsum(f0*(1+.03*slow(n, 5, .6)+.006*slow(n, 6, 9)))/SR; en = sum(np.sin(ph*k+k*k)*a for k, a in ((1, .5), (2, 1), (3, .55), (4, .7), (6, .35), (8, .25), (10, .13), (12, .1)))*(1+.22*np.sin(ph/2)); en = en/np.sqrt((en**2).mean())*.85+.4*band(n, 60, 260, 7)
        f = np.zeros(n); A = lambda x, at, g: add(f, x, at, g)
        A(rustle(.55), .02, .014); A(coin(2), 1.12, .008); A(rustle(.4, 11), 2.42, .010); A(hit(), 5.93, .11); A(coin(3, .3, .82), 7.72, .020); A(rustle(.5, 13), 7.6, .014)
        def chime(fs, d, q=2.2): t = np.arange(int(d*SR))/SR; return room(sum(np.sin(6.283*x*t+i)*np.exp(-t*q)*np.minimum(t/.01, 1)*(t > i*.11)/(1+i*.3) for i, x in enumerate(fs)), 2.2, .55)
        A(coin(5), 13.35, .018); A(chime((1318, 1976, 2637), 2), 13.4, .010)
        t = np.arange(int(.8*SR))/SR; A(room((np.sin(6.283*(2350*t-260*t*t))+.6*np.sin(6.283*(3120*t-330*t*t)))*np.sin(np.pi*np.minimum(t/.8, 1))**1.5*(1+.4*slow(len(t), 9, 40)), .6), 14.75, .009)       # brakes
        A(hit(1.2), 15.45, .045); A(chime((988, 1319, 1568, 1976, 2637), 3.4, 1.3), 16.5, .014); w = band(int(2.6*SR), 300, 2600, 12); A(w*np.sin(np.linspace(0, np.pi, len(w)))**2, 16.3, .011); A(rustle(.4, 15), 17.45, .010)
        for k, x in enumerate((24.72, 25.22, 26.02, 26.5)):         # fist on the tin roof
            t = np.arange(int(.45*SR))/SR; A(room(sum(np.sin(6.283*z*t+k)*a*np.exp(-t*q) for z, a, q in ((96, 1, 15), (171, .7, 18), (263, .5, 22), (412, .3, 30)))+band(len(t), 200, 2500, 30+k)*np.exp(-t*60)*.6, .5, .25), x, .055)
        A(band(int(1.1*SR), 200, 1500, 21)*np.sin(np.linspace(0, np.pi, int(1.1*SR)))**2, 23.2, .016); A(hit(2.4), 36.6, .10); w = band(int(1.3*SR), 250, 3200, 22)*np.linspace(0, 1, int(1.3*SR))**3; A(w, 35.6+1.3, .012); A(hit(2.6), 41.0, .085)
        for k in range(9): t = np.arange(int(.09*SR))/SR; A(np.sin(6.283*(1650+90*(k % 2))*t)*np.sin(np.pi*t/.09)**2, 41.25+k*.36, .0045*(1-k/12))      # wheel still turning
        pad = lambda fs, d: (lambda t: room(sum(np.sin(6.283*x*(1+.0015*np.sin(t*2+i))*t+i) for i, x in enumerate(fs))*np.sin(np.pi*t/d)**1.2, 1.5, .5))(np.arange(int(d*SR))/SR)
        A(pad((262, 330, 392, 523), 5.6), 49.2, .0062); w = band(int(.9*SR), 400, 4200, 23)*np.linspace(0, 1, int(.9*SR))**2.5; A(w, 53.1, .020)
        for x in (54.5, 55.4, 56.3, 57.2): t = np.arange(int(.11*SR))/SR; A(np.sin(6.283*988*t)*np.minimum(1, np.minimum(t, .11-t)/.008), x, .013)      # monitor
        r = np.random.default_rng(31)
        for x in (54.9, 55.12, 55.9, 56.6, 56.8, 57.5): t = np.arange(int(.13*SR))/SR; z = r.uniform(2900, 4100); A(room(np.sin(6.283*(z*t+r.uniform(-2200, 2600)*t*t))*np.sin(np.pi*t/.13)**2, .5, .4), x, .013)   # birds
        A(coin(2), 57.1, .022); A(chime((1568, 2349, 3136), 2.2), 57.15, .016)
        for x, d in ((58.18, .16), (58.46, .42)): t = np.arange(int(d*SR))/SR; A(room(sum(np.tanh(1.8*np.sin(6.283*z*t)) for z in (415, 523))*np.minimum(1, np.minimum(t, d-t)/.012), 1.4, .45), x, .050)              # jeepney horn
        tone = band(n, 150, 2500, 41, -.3)*.0045*cur((0, 0), (53.8, 0), (54.6, 1), (59.4, 1), (60, 0)); bed = ((r1+r2)*.0125+en*.0095*g)*(1-.3*duck)+tone
        o = v+bed+f; db = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9); print("voice %.1f  bed under voice %.1f dB" % (db(v[act]), db(bed[act]))); o.astype(F32).tofile(f"{TMP}/a.f32")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", f"{TMP}/a.f32", "-af", "volume=11.0dB,alimiter=limit=0.82:level=disabled:release=80", "-ar", "48000", "-ac", "2", f"{TMP}/a.wav"], check=True)
        print(subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{TMP}/a.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr[-420:])
    if c == "join":
        ps = sorted(x for x in os.listdir(TMP) if x.startswith("p") and x.endswith(".mp4")); assert len(ps) == N//60, len(ps); open(f"{TMP}/l", "w").write("".join(f"file '{TMP}/{p}'\n" for p in ps)); os.makedirs(f"{HERE}/../out", exist_ok=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{TMP}/l", "-i", f"{TMP}/a.wav", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-t", str(D), "-movflags", "+faststart", f"{HERE}/../out/{sys.argv[2]}.mp4"], check=True)
