"""Episode 2, Mia outside the jeep: she is cut out in layers, so she moves as a solid body and the jeep behind her never bends."""
import numpy as np, cv2
F32 = np.float32; K = 1536/720; MOUTH = [(244, 756), (258, 750), (270, 746.5), (271.5, 756), (271, 772), (273, 780), (262, 784), (245, 786), (241.5, 778)]
sm = lambda a, b, x: (lambda q: q*q*(3-2*q))(np.clip((x-a)/(b-a), 0, 1))
def fill(shape, pts, v=1, m=None): m = np.zeros(shape, np.uint8) if m is None else m; cv2.fillPoly(m, [np.round(np.array(pts)*K/2).astype(np.int32)], v); return m
class Run:
    HAND = (440, 480)
    def __init__(s, im):
        s.src = im.astype(F32); H, W = im.shape[:2]; h = cv2.resize(im.astype(np.uint8), (W//2, H//2), interpolation=cv2.INTER_AREA); sh = h.shape[:2]; g = np.full(sh, cv2.GC_BGD, np.uint8)
        fill(sh, [(0, 690), (30, 620), (110, 580), (175, 578), (235, 600), (262, 660), (285, 720), (284, 822), (290, 790), (298, 740), (325, 660), (385, 605), (408, 560), (405, 470), (450, 440), (510, 445), (478, 500), (472, 580), (462, 620), (466, 730), (420, 870), (330, 965), (260, 1010), (250, 1100), (235, 1275), (0, 1275)], cv2.GC_PR_FGD, g)
        for q in ([(30, 700), (100, 610), (180, 610), (225, 650), (225, 820), (190, 850), (40, 850)], [(0, 900), (150, 880), (290, 850), (345, 790), (375, 650), (440, 640), (440, 740), (400, 860), (250, 980), (170, 1200), (0, 1275)], [(418, 485), (455, 460), (455, 540), (425, 600), (412, 600)], [(230, 700), (262, 716), (266, 800), (230, 810)], [(110, 1232), (198, 1234), (190, 1275), (90, 1275)], [(292, 828), (308, 806), (326, 790), (340, 800), (320, 860)]): fill(sh, q, cv2.GC_FGD, g)
        cv2.grabCut(h, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK); m = ((g == 1) | (g == 3)).astype(np.uint8); n, lab, stt, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1+np.argmax(stt[1:, 4])).astype(np.uint8); n, lab, stt, _ = cv2.connectedComponentsWithStats(1-m)
        for j in range(1, n):
            if stt[j, 4] < 150: m[lab == j] = 1
        m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))          # keeps the ink line around her
        a = cv2.GaussianBlur(cv2.resize(m.astype(F32), (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 1.6); s.a = np.clip((a-.42)/.4, 0, 1)
        # the jeep behind her: grown inward from the edge of the cut-out
        q = 4; big = cv2.dilate((a > .04).astype(np.uint8), np.ones((9, 9))); f = cv2.resize(s.src, (W//q, H//q), interpolation=cv2.INTER_AREA); b = cv2.resize(big, (W//q, H//q), interpolation=cv2.INTER_NEAREST); b = cv2.dilate(b, np.ones((3, 3))); f = cv2.inpaint(np.clip(f, 0, 255).astype(np.uint8), b, 6, cv2.INPAINT_TELEA).astype(F32); f = cv2.resize(cv2.GaussianBlur(f, (0, 0), .8), (W, H), interpolation=cv2.INTER_CUBIC)
        w = cv2.GaussianBlur(big.astype(F32), (0, 0), 1.5)[..., None]; s.bg = s.src*(1-w)+f*w
        hsv = cv2.cvtColor(im.astype(np.uint8), cv2.COLOR_BGR2HSV); y = ((hsv[..., 0] > 14) & (hsv[..., 0] < 32) & (hsv[..., 1] > 110)).astype(np.uint8); s.body = y       # for looking only
        x0, y0, x1, y1 = s.box = [int(v*K) for v in (150, 700, 330, 862)]; Y, X = np.mgrid[y0:y1, x0:x1].astype(F32)/K; m2 = np.zeros(Y.shape, np.uint8); cv2.fillPoly(m2, [np.round((np.array(MOUTH)*K-[x0, y0])).astype(np.int32)], 255, cv2.LINE_AA); p = s.src[y0:y1, x0:x1]
        t = cv2.GaussianBlur(m2.astype(F32)/255, (0, 0), 1.2)*np.clip((p.min(2)-80)/30, 0, 1)*np.clip((p.min(2)/(p.max(2)+1)-.6)/.12, 0, 1); s.teeth = cv2.GaussianBlur(cv2.dilate(t, np.ones((5, 5))), (0, 0), .8)[..., None]; s.X, s.Y = X, Y
        # the sleeve in front of the chin keeps still
        sl = np.zeros(Y.shape, np.uint8); cv2.fillPoly(sl, [np.round((np.array([(150, 900), (205, 868), (230, 856), (240, 840), (266, 822.5), (282, 807), (288, 690), (330, 690), (330, 900)])*K-[x0, y0])).astype(np.int32)], 255); s.sleeve = cv2.GaussianBlur(sl.astype(F32)/255, (0, 0), 1.5)
    def __call__(s, o, ang, dy):          # o = how open the mouth is (0..1), ang = lean in degrees around the hand on the bar
        x0, y0, x1, y1 = s.box; im = s.src.copy(); al = s.a.copy(); p = im[y0:y1, x0:x1]; T = s.teeth*F32(1-sm(.4, .75, o)); p = p*(1-T)+np.array([34, 28, 66], F32)*T; A = al[y0:y1, x0:x1].copy()
        x, y, deg, h = 258, 767, -12, 14.5; c, q = np.cos(np.radians(deg)), np.sin(np.radians(deg)); dx, dyy = s.X-x, s.Y-y; u = dx*c+dyy*q; v = -dx*q+dyy*c; w = sm(-62, -14, u); k = 1-(1-min(o, 1.))*w; cut = 2*h*(1-k); vn = -h+2*h*k
        v2 = np.where(v <= -h, v, np.where(v <= vn, -h+(v+h)/np.maximum(k, .05), v+cut*(1-sm(46, 86, v)))); mx = ((u*c-v2*q+x)*K-x0).astype(F32); my = ((u*q+v2*c+y)*K-y0).astype(F32)
        still = s.sleeve[..., None]; wp = cv2.remap(p, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); wa = cv2.remap(A*(1-s.sleeve), mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        im[y0:y1, x0:x1] = wp*(1-still)+p*still; al[y0:y1, x0:x1] = np.clip(wa*(1-s.sleeve)+A*s.sleeve, 0, 1)
        M = cv2.getRotationMatrix2D((s.HAND[0]*K, s.HAND[1]*K), ang, 1.); M[1, 2] += dy*K; W, H = al.shape[1], al.shape[0]; pm = cv2.warpAffine(im*al[..., None], M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); a = cv2.warpAffine(al, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[..., None]; return s.bg*(1-a)+pm
if __name__ == "__main__":
    import os; H = os.path.dirname(os.path.abspath(__file__)); r = Run(cv2.imread(f"{H}/../frames/final/d2.png")); o = [r.bg, r.src*r.a[..., None]+np.array([255, 0, 255])*(1-r.a[..., None]), r(.3, .9, 0), r(.85, -.9, 0)]; S = "/tmp/claude-0/s/336841729364/scratchpad/ep2/"
    cv2.imwrite(S+"rl.png", np.hstack([cv2.resize(np.clip(x, 0, 255).astype(np.uint8), (500, 885), interpolation=cv2.INTER_AREA) for x in o])); cv2.imwrite(S+"rf.png", np.hstack([np.clip(x, 0, 255).astype(np.uint8)[1360:1900, 180:780] for x in (r(.3, 0, 0), r(.55, 0, 0), r(.85, 0, 0))]))
