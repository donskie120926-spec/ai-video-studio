"""c1b as the inside of a real jeep: the wall with the round window behind Mia, the bus seat with the steel tube and the old woman on it are taken out;
the back stays open to the rain, with the long side bench of c2b, and the front bench gets a padded top in place of the steel bar.
Run once after finish_frames.py / karatula.py:  python3 real_jeep.py IN.png C2B.png OUT.png"""
import sys, cv2, numpy as np
K = 1536/720; F = np.float32; im = cv2.imread(sys.argv[1]); H, W = im.shape[:2]; o = im.astype(F); src = o.copy(); u = lambda v: int(round(v*K)); Y, X = np.mgrid[0:H, 0:W].astype(F)/K
def poly(q, b=.8): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.round(np.array(q)*K*8).astype(np.int32)], 255, cv2.LINE_AA, 3); return cv2.GaussianBlur(m.astype(F)/255, (0, 0), b)[..., None]
def line(img, q, col, w):
    c = np.array(q, float)
    for _ in range(5): d = np.vstack([c[:1], np.stack([c[:-1]*.75+c[1:]*.25, c[:-1]*.25+c[1:]*.75], 1).reshape(-1, 2), c[-1:]]); c = d
    z = np.linspace(0, len(c)-1, 120); c = np.stack([np.interp(z, np.arange(len(c)), c[:, k]) for k in (0, 1)], 1); m = np.zeros((H*2, u(300)*2), np.uint8)
    for i in range(119): cv2.line(m, tuple(np.round(c[i]*K*2).astype(int).tolist()), tuple(np.round(c[i+1]*K*2).astype(int).tolist()), 255, max(1, int(round(w*K*2*(.45+.55*np.sin(np.pi*min(1, (i+8)/119)))))), cv2.LINE_AA)
    a = cv2.resize(m, (u(300), H), interpolation=cv2.INTER_AREA).astype(F)[..., None]/255; img[:, :u(300)] = img[:, :u(300)]*(1-a)+np.array(col, F)*a
def grow(img, g):                       # the known part of a picture, spread over the rest
    c = (W//8, H//8); a = cv2.resize(img*g[..., None], c, interpolation=cv2.INTER_AREA); b = cv2.resize(g, c, interpolation=cv2.INTER_AREA); num, den = 0, 0
    for r in (1, 2, 5, 12, 28, 70): w = 10.**-(3*np.log2(r)); num = num+cv2.GaussianBlur(a.astype(np.float64), (0, 0), r)*w; den = den+cv2.GaussianBlur(b.astype(np.float64), (0, 0), r)*w
    return cv2.resize((num/np.maximum(den, 1e-30)[..., None]).astype(F), (W, H), interpolation=cv2.INTER_CUBIC)
HAIR = [(250, 319), (246, 321), (238, 319.5), (226, 319), (212, 321), (200, 326), (188, 334), (178, 344), (170, 354), (162, 368), (157, 380), (153, 392), (150.4, 405), (149, 420), (149, 435), (150, 446), (146.4, 458), (143, 470), (141, 480), (140.3, 490), (142, 499)]
COAT = [(133.3, 512), (133.6, 519), (136.2, 524.5), (127, 537), (122, 548), (119, 560), (118.6, 577), (112.6, 586.5), (109, 594), (109.4, 604), (110.4, 612.5)]
# the night outside: grown in from the two windows
g = ((poly([(0, 302), (82, 302), (104, 318), (113, 330), (113, 455), (0, 455)], .5)+poly([(284, 300), (390, 262), (390, 400), (350, 400), (322, 352), (284, 322)], .5))[..., 0] > .98).astype(F); med = cv2.medianBlur(im, 31).astype(F); night = grow(med, g); r = np.random.default_rng(3); n = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(F), (0, 0), 1.1)*2+cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(F), (0, 0), 24)*90; night += n[..., None]
# the beam over the opening goes on to the right post
bx = lambda x: 8+np.abs(((x-8) % 156)-78)*-1+78; beam = cv2.remap(src, (bx(X)*K).astype(F), (Y*K).astype(F), cv2.INTER_LINEAR); hb = np.clip((298.2-Y)*K/2+.5, 0, 1)[..., None]
kp = poly([(-20, 290), (70, 290), (88, 318), (98, 340), (98, 440), (-20, 440)], 12); new = (night*(1-kp)+src*kp)*(1-hb)+beam*hb
# the long side bench, from the other picture of the same jeep, in this light
c2 = cv2.imread(sys.argv[2]).astype(F); s, ox, oy = .62, -8., 500.; M = lambda q: [(x*s+ox, (y-505)*s+oy) for x, y in q]
b = cv2.remap(cv2.GaussianBlur(c2, (0, 0), .9), ((X-ox)/s*K).astype(F), (((Y-oy)/s+505)*K).astype(F), cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); l = b.max(2, keepdims=True); b = b*np.minimum(1, (70+.35*l)/np.maximum(l, 1))*np.array([.92, .80, .78], F)
mb = poly(M([(-20, 524), (12, 521), (68, 504), (96, 500.5), (196, 499.5), (208, 501), (209, 730), (-20, 730)])); new = new*(1-mb)+b*mb
low = poly([(118, 499), (160, 499), (160, 640), (118, 640)])*(1-mb); new = new*(1-low)+(night*.72)*low
m = poly([(0, 299), (84, 297), (92, 290), (92, 262), (116, 239.5), (140, 240.5), (170, 245), (205, 252), (225, 261), (238, 274), (246, 290), (249.5, 312), (250, 319)]+HAIR[1:]+COAT+[(80, 613.5), (55, 615), (40, 616.6), (20, 624), (0, 636)])
keep = poly([(0, 299), (117, 299), (117, 459), (0, 459)], 3)*0; o = o*(1-m)+np.clip(new, 0, 255)*m
# her loose hairs and the edge of the jacket, drawn again over the new view
for q, w in (([(180, 340), (170, 348), (162, 358), (156, 369), (152.5, 381)], .8), ([(151, 396), (145.6, 411), (142, 427), (141.4, 441), (145, 455)], .9), ([(183, 337), (190, 329), (200, 323.4), (213, 320.5)], .8), ([(212, 321), (221, 316), (231, 314.6), (240, 317.6), (246, 321.5)], .9)): line(o, q, (38, 58, 92), w)
line(o, [(150, 492), (142, 499.3)]+COAT[:3], (22, 44, 78), 1.5); line(o, COAT[2:], (20, 46, 84), 1.6)
# the plastic of the side window is let down (anim/plastic.py draws it): the roll and its straps go, the view goes on up to the rail
q = poly([(274, 272), (284, 262), (300, 255), (340, 237), (393, 208), (393, 250), (345, 275), (312, 291), (283, 299), (276, 299)]); q2 = poly([(421, 196), (470, 168), (540, 137), (600, 109), (636, 96), (680, 98), (720, 104), (720, 166), (690, 166), (655, 169), (630, 170), (575, 194), (553, 195), (500, 219), (460, 230), (421, 244)])
k = ((poly([(284, 304), (345, 281), (393, 256), (393, 300), (284, 340)], .5)+poly([(421, 252), (500, 226), (560, 202), (640, 176), (720, 173), (720, 200), (560, 290), (421, 320)], .5))[..., 0] > .98).astype(F); q = np.maximum(q, q2); o = o*(1-q)+(grow(med, k)*.96+n[..., None]*.5)*q
# the padded red top of the front bench
L = (o*np.array([.114, .587, .299], F)).sum(2, keepdims=True); red = np.array([.27, .24, .62], F)*(L*.80+10)
p = np.maximum(poly([(0, 637), (20, 625), (40, 617.6), (55, 616), (80, 614.5), (110, 613), (107, 626), (104, 642), (60, 645), (0, 656)]), poly([(200, 608.5), (316, 606), (314, 622), (312, 630), (200, 633)])); red = cv2.GaussianBlur(red, (0, 0), 1.2)*.6+red*.4
o = o*(1-p)+red*p; cv2.imwrite(sys.argv[3], np.clip(o, 0, 255).astype(np.uint8))
