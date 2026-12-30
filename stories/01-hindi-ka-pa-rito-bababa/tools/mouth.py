"""Real mouth shapes for painted faces: the painted mouth is taken off, a new one is drawn in every frame, the jaw follows.
Shapes come from the letters of each Tagalog word (its timing is known) and are scaled by how loud the voice is."""
import cv2, numpy as np
F32 = np.float32; K = 1536/720
OPEN = .66                 # how far mouths open while speaking (1 was too big for the user)
#        open  width round teeth press
V = dict(rest=(0, .93, 0, 0, 0), M=(0, .92, 0, 0, 1), A=(48, .98, .12, 1, 0), E=(26, 1.03, 0, 1, 0), I=(15, 1.08, 0, 1, 0), O=(34, .70, .9, .35, 0), U=(17, .56, 1, .1, 0), C=(9, .98, 0, 1, 0), S=(6, 1.04, 0, 1, 0), L=(14, .97, 0, .8, 0))
L2V = dict(a="A", e="E", i="I", o="O", u="U", m="M", b="M", p="M", w="U", y="I", s="S", l="L", n="C", d="C", t="C", r="C", k="C", g="C", G="C", h="C")
def track(words, loud, n, fps=30, lead=.035):   # words = [(text, start, end)] in film time -> n x 5 smooth values
    f = 4; T = np.arange(n*f)/(fps*f); P = np.zeros((n*f, 5)); P[:] = V["rest"]; shut = np.zeros(n*f)
    for w, a, b in words:
        q = [c for c in ("nang" if w.lower().strip(".,?!") == "ng" else w.lower()).replace("mga", "manga").replace("ng", "G") if c in L2V or c == "G"]; b = max(b, a+.075*sum(c in "aeiou" for c in q)); wt = np.array([1. if c in "aeiou" else .42 for c in q]); last = max(i for i, c in enumerate(q) if c in "aeiou"); wt[last] *= 1.5; e = a+(b-a)*np.concatenate([[0], np.cumsum(wt)/wt.sum()])
        for c, x, y in zip(q, e, e[1:]):
            P[(T >= x-lead) & (T < y-lead)] = V[L2V[c]]
            if c in "mbp": shut = np.maximum(shut, np.exp(-(np.maximum(abs(T-(x+y)/2+lead)-.018, 0)/.024)**2))
    g = np.exp(-(np.arange(-14, 15)/(f*fps*.024))**2/2); g /= g.sum(); P = np.stack([np.convolve(np.pad(P[:, i], 14, "edge"), g, "valid") for i in range(5)], 1)
    l = np.interp(T, np.arange(n)/fps, loud); P[:, 0] *= OPEN*np.clip(.50+.68*l, .50, 1.12)*(1-shut); P[:, 4] = np.maximum(P[:, 4]*.6, shut); return P[::f]
class Mouth:
    def __init__(s, scene, x, y, wl, wr, tilt, erase, jaw, open0, cols, size=1., ut=1., lt=1., share=.26, amp=1., te=1., sad=0.):
        """x, y = middle of the lip seam (under the nose); wl, wr = half widths; erase = polygon; jaw = (x, chin y, half width); open0 = opening in the painting;
        cols = colours or points to take them from; ut, lt = lip thickness; share = part of the opening that goes up; amp = how wide this person speaks; te = how much of the teeth is seen; sad = corners pulled down"""
        pick = lambda v: tuple(np.median(scene.im[int(v[1]*K)-3:int(v[1]*K)+4, int(v[0]*K)-3:int(v[0]*K)+4].reshape(-1, 3), 0)[::-1]) if len(v) == 2 else v
        s.s = scene; s.x, s.y, s.wl, s.wr, s.jaw, s.open0, s.c, s.z = x, y, wl, wr, jaw, open0, {k: np.array(pick(v)[::-1], F32) for k, v in cols.items()}, size; s.ut, s.lt, s.share, s.amp, s.te, s.sad = ut, lt, share, amp, te, sad; s.t = np.tan(np.radians(tilt)); im = scene.im
        m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.round(np.array(erase)*K).astype(np.int32)], 255); x0, y0 = [int(v*K)-90 for v in np.min(erase, 0)]; x1, y1 = [int(v*K)+90 for v in np.max(erase, 0)]; sl = np.s_[y0:y1, x0:x1]; p = im[sl].copy(); h = m[sl] > 0
        # skin under the old mouth: solves for the smoothest surface that meets the skin around it
        k = 4; q = cv2.resize(cv2.medianBlur(p.astype(np.uint8), 9), None, fx=1/k, fy=1/k, interpolation=cv2.INTER_AREA).astype(F32); hs = cv2.resize(h.astype(np.uint8), (q.shape[1], q.shape[0]), interpolation=cv2.INTER_NEAREST) > 0; hs = cv2.dilate(hs.astype(np.uint8), np.ones((3, 3))) > 0; lm = q.sum(2); hs |= cv2.dilate((lm < .62*np.median(lm[hs == 0])).astype(np.uint8), np.ones((3, 3))) > 0; f = q.copy(); f[hs] = np.median(q[~hs & (cv2.dilate(hs.astype(np.uint8), np.ones((5, 5))) > 0)], 0)
        for _ in range(4000): f[hs] = (cv2.blur(f, (3, 3))*9-f)[hs]/8
        f = cv2.resize(f, (p.shape[1], p.shape[0]), interpolation=cv2.INTER_CUBIC); r = cv2.GaussianBlur(np.random.default_rng(2).normal(0, 1, p.shape[:2]).astype(F32), (0, 0), 1.1); f += (r/r.std()*1.3)[..., None]
        a = cv2.GaussianBlur(h.astype(F32), (0, 0), 3)[..., None]; scene.im[sl] = p*(1-a)+f*a
        if scene.mode == "still": scene.plate = scene.im
    def __call__(s, im, p):
        o, w, rd, te, pr = p; o = o*s.amp; te = te*s.te; z = s.z; jx, jy, jw = s.jaw; dj = float(np.clip((o*z-s.open0)*.42, -9*z, 9*z))
        # the jaw: skin between lip and chin slides, the neck behind it gives way
        x0, x1, y0, y1 = [int(v*K) for v in (jx-jw*1.25, jx+jw*1.25, s.y-4, jy+58*z)]; x1, y1 = min(x1, im.shape[1]), min(y1, im.shape[0]); Y, X = np.mgrid[y0:y1, x0:x1].astype(F32); vx, vy = X/K, Y/K; S = lambda a, b, q: (lambda r: r*r*(3-2*r))(np.clip((q-a)/(b-a), 0, 1))
        k = S(s.y, s.y+44*z, vy)*(1-S(jy+10*z, jy+56*z, vy))*(1-S(.35, 1.2, abs(vx-jx)/jw)); im[y0:y1, x0:x1] = cv2.remap(im, X, Y-(k*dj*K).astype(F32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        # the mouth, at twice the size
        R = 74*z; x0, y0 = int((s.x+(s.wr-s.wl)/2-R)*K), int((s.y-46*z)*K); n, nh = int(2*R*K), int(112*z*K); n = min(n, im.shape[1]-x0); Y, X = np.mgrid[0:nh*2, 0:n*2].astype(F32); X = (X+.5)/2/K+x0/K-s.x; Y = (Y+.5)/2/K+y0/K-s.y-X*s.t
        u = np.where(X < 0, X/(s.wl*w), X/(s.wr*w)); au = np.abs(u); c = np.clip(1-u*u, 0, 1); A = lambda d: np.clip(d*K*2*.8+.5, 0, 1)
        op = np.clip(o/12, 0, 1); seam = z*((3.4-1.4*op+s.sad)*au**2.2+1.3*np.exp(-(u/.28)**2)*(1-op)); e = .62-.16*rd; up = seam-z*s.share*o*c**e; dn = seam+z*(1-s.share)*o*c**(e*.95)
        co = np.clip(1-(au/1.05)**2, 0, 1); hu = z*s.ut*(10.5-2.2*pr+1.5*rd)*co**.72*(1-.17*np.exp(-(u/.17)**2)); hl = z*s.lt*(15.5-3.5*pr+1.*rd-.07*o)*co**.62; body = A((1.05-au)*s.wl*z)
        T, B = up-hu, dn+hl; res = cv2.resize(im[y0:y0+nh, x0:x0+n], (n*2, nh*2), interpolation=cv2.INTER_LINEAR); C = s.c
        def put(col, a): nonlocal res; a = a[..., None].astype(F32); res = res*(1-a)+col*a
        g = lambda a, r: cv2.GaussianBlur(a.astype(F32), (0, 0), r)
        put(C["shade"], g(A(Y-B+1)*A(B+z*7.5*co**.4-Y)*np.clip((.62-abs(u-.08))*3, 0, 1), 6*z)*.75)                         # shadow under the lower lip
        ln = np.exp(-((Y-B-1.6*z)/(1.*z))**2)*np.clip((.36-abs(u-.10))*7, 0, 1); put(C["line"], ln*.62)
        put(C["up"]*(1-.10*np.clip((Y-T)/np.maximum(hu, 1), 0, 1))[..., None], g(A(Y-T)*A(up+1-Y)*body, 1.6))
        q = np.clip((Y-dn)/np.maximum(hl, 1), 0, 1); put(C["low"]*(.93+.13*np.sin(np.pi*q))[..., None], g(A(Y-dn+1)*A(B-Y)*body, 1.8))
        for hx, hw, am in ((-.30, .13, .55), (.12, .16, .24)): put(np.array([205, 205, 232], F32), g(np.exp(-((u-hx)/hw)**2*2.5-((q-.40)/.10)**2)*(q > 0)*(q < 1), 1)*am)
        ins = A(Y-up)*A(dn-Y)*A((1-au)*s.wl*z)*np.clip(o/2.5, 0, 1); H = np.maximum(dn-up, .01)
        put(C["dark"], ins); tg = np.sqrt(np.clip(1-((u-.05)/.74)**2, 0, 1)); tt = dn-H*(.46-.16*rd)*tg; put(C["tongue"]*(1.12-.35*np.clip((Y-tt)/np.maximum(dn-tt, 1), 0, 1))[..., None], g(A(Y-tt)*(tg > .02), 1.5)*ins*np.clip((o-9)/8, 0, 1))
        th = np.minimum(z*8.2, H*(.52 if o > 0 else 0))*te*np.clip(1.06-au**3, 0, 1); put(C["teeth"]*(1-.22*np.clip((Y-up)/np.maximum(th, 1), 0, 1)*0-.30*au**2)[..., None], A(up+th-Y)*ins*np.clip((.93-au)*12, 0, 1)*np.clip((o-3)/4, 0, 1)*(th > .4))
        put(C["dark"]*.75, np.exp(-((Y-up)/(2.2*z))**2)*ins*.55)                                                              # the lip's shadow on the teeth
        W = z*(.55+.85*c**.5); st = np.maximum(A(W*1.05-abs(Y-up)), A(W*(.55+.5*(1-op))-abs(Y-dn)))*A((1.03-au)*s.wl*z); put(C["line"], g(st, .9)*.95)
        a = im[y0:y0+nh, x0:x0+n]; a[:] = cv2.resize(res.astype(F32), (n, nh), interpolation=cv2.INTER_AREA); return im
