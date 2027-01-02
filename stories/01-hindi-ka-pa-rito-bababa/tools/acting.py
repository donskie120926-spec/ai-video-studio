"""Acting for painted characters. A head (or an arm, or a helmet with the hands on it) is cut out and turns as one solid body around its joint;
the background behind it stays still. Irises look around inside the painted eye. Movements are springs: eyes lead, the head follows, then it settles."""
import cv2, numpy as np
F32 = np.float32; K = 1536/720; sm = lambda a, b, q: (lambda r: r*r*(3-2*r))(np.clip((q-a)/(b-a), 0, 1))
class Part:
    def __init__(s, im, area, sure, pivot, ramps, face=None, brows=(), front=(), hold=(), stray=(), flat=1., skip=(), back=()):
        """area = polygon around everything that moves; sure = polygons certainly part of it; pivot = joint; ramps = [((x, y), (x, y))]: moves fully at the first point, not at all at the second;
        face = (x, y, rx, ry) for turning the features; brows = [(x, y, rx, ry)]; front = polygons that stay in front; hold = polygons certainly not part of it; stray = polygons where loose hairs outside the cut-out are taken off;
        flat < 1 = what is behind runs sideways (a rail, a bench); skip = polygons whose colours must not be used behind it;
        back = [(polygon, (x, y) where its colour is, (x, y) where the colour of its outline is or None)]: things that go on behind the cut-out"""
        H, W = im.shape[:2]; lo, hi = np.min(area, 0)-34, np.max(area, 0)+34; s.fl = flat; s.b = x0, y0, x1, y1 = [int(v) for v in (max(0, lo[0]*K), max(0, lo[1]*K), min(W, hi[0]*K), min(H, hi[1]*K))]
        p = np.clip(im[y0:y1, x0:x1], 0, 255).astype(np.uint8); h, w = p.shape[:2]; hs = cv2.resize(p, (w//2, h//2), interpolation=cv2.INTER_AREA); fill = lambda m, q, v: cv2.fillPoly(m, [np.round((np.array(q)*K-[x0, y0])/2).astype(np.int32)], v)
        g = np.full(hs.shape[:2], cv2.GC_BGD, np.uint8); fill(g, area, cv2.GC_PR_FGD)
        for q in sure: fill(g, q, cv2.GC_FGD)
        for q in list(front)+list(hold): fill(g, q, cv2.GC_BGD)
        cv2.setRNGSeed(1); cv2.grabCut(hs, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK); m = ((g == 1) | (g == 3)).astype(np.uint8); n, lab, stt, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1+np.argmax(stt[1:, 4])).astype(np.uint8)
        n, lab, stt, _ = cv2.connectedComponentsWithStats(1-m)
        for j in range(1, n):
            if stt[j, 4] < 260: m[lab == j] = 1
        m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))); fr = np.zeros_like(m)
        for q in front: fill(fr, q, 1)
        up = lambda a: cv2.resize(a.astype(F32), (w, h), interpolation=cv2.INTER_CUBIC); s.fr = np.clip((cv2.GaussianBlur(up(fr), (0, 0), 1.2)-.3)/.4, 0, 1)[..., None]
        m = np.maximum(m, fr*cv2.dilate(m, np.ones((9, 9)))) if len(front) else m; s.a = np.clip((cv2.GaussianBlur(up(m), (0, 0), 1.5)-.4)/.4, 0, 1); st = np.zeros_like(m); hd = np.zeros_like(m)
        for q in stray: fill(st, q, 1)
        for q in hold: fill(hd, q, 1)
        gy = hs.max(2); st = st*cv2.dilate((cv2.morphologyEx(gy, cv2.MORPH_CLOSE, np.ones((13, 13))).astype(int)-gy > 7).astype(np.uint8), np.ones((5, 5))); bg = np.maximum(cv2.dilate(m, np.ones((3, 3))), st)*(1-hd); s.big = np.clip(cv2.GaussianBlur(up(bg), (0, 0), 1.4)*1.15, 0, 1)[..., None]
        Y, X = np.mgrid[y0:y1, x0:x1].astype(F32)/K; s.X, s.Y = X, Y; s.pv = pivot; wt = np.ones_like(X)
        for (ax, ay), (bx, by) in ramps: d = np.array([bx-ax, by-ay], float); L = (d**2).sum(); wt = wt*(1-sm(0, 1, ((X-ax)*d[0]+(Y-ay)*d[1])/L))
        s.w = wt.astype(F32); s.mix = np.clip(s.w/.06, 0, 1)[..., None]; s.face, s.br = face, brows; s.k = 4; s.know = cv2.resize((cv2.dilate(np.maximum(m, st), np.ones((5, 5))) == 0).astype(F32), (w//4, h//4), interpolation=cv2.INTER_AREA); s.know[s.know < .98] = 0
        for q in skip: cv2.fillPoly(s.know, [np.round((np.array(q)*K-[x0, y0])/4).astype(np.int32)], 0)
        s.bk = [np.zeros((h, w, 3), F32), np.zeros((h, w, 1), F32)]
        for q, c, e in back:
            c, e = [None if z is None else np.median(im[int(z[1]*K)-2:int(z[1]*K)+3, int(z[0]*K)-2:int(z[0]*K)+3].reshape(-1, 3), 0).astype(F32) for z in (c, e)]; v = np.round((np.array(q)*K-[x0, y0])*8).astype(np.int32)
            for col, line in ((c, 0), (e, 1)):
                if col is None: continue
                t = np.zeros((h, w), np.uint8); cv2.polylines(t, [v], True, 255, 4, cv2.LINE_AA, 3) if line else cv2.fillPoly(t, [v], 255, cv2.LINE_AA, 3); t = cv2.GaussianBlur(t.astype(F32)/255, (0, 0), .9)[..., None]; s.bk = [s.bk[0]*(1-t)+col*t, s.bk[1]*(1-t)+t]
        s.bk = s.bk if len(back) else None
    def behind(s, p, know=None):                          # what is behind the edge of the cut-out, from this very frame
        know = s.know if know is None else know; h, w = p.shape[:2]; f = cv2.resize(p, (w//4, h//4), interpolation=cv2.INTER_AREA); num, den = 0, 0
        for r in (2, 5, 12, 40): q = 10.**-(3*np.log2(r)); num = num+cv2.GaussianBlur(f*know[..., None], (0, 0), r, sigmaY=r*s.fl)*q; den = den+cv2.GaussianBlur(know, (0, 0), r, sigmaY=r*s.fl)*q
        return cv2.resize((num/np.maximum(den, 1e-20)[..., None]).astype(F32), (w, h), interpolation=cv2.INTER_CUBIC)
    def __call__(s, im, now, late=None):       # now = dict(rot, x, y, yaw, nod, brow, frown); late = the same a moment ago, for hair and cloth near the joint
        g = lambda d, k: float(d.get(k, 0)); late = late or now
        if max(abs(g(now, k)) for k in ("rot", "x", "y", "yaw", "nod", "brow", "frown")) < .02: return im
        # turning the features may only slide them a little, or the face looks like it is under a magnifying glass; the rest of the turn moves the whole head
        def soft(d):
            d = dict(d)
            if s.face:
                for a, b, r in (("yaw", "x", s.face[2]), ("nod", "y", s.face[3]*.7)): v = g(d, a); m = .04*r; u = m*np.tanh(v/m); d[a] = u; d[b] = g(d, b)+.55*(v-u)
            return d
        now, late = soft(now), soft(late)
        x0, y0, x1, y1 = s.b; p = im[y0:y1, x0:x1]; W = s.w; q = lambda k: g(now, k)*W+g(late, k)*(1-W); a = np.radians(q("rot")); c, n = np.cos(a), np.sin(a); dx, dy = s.X-s.pv[0]-q("x"), s.Y-s.pv[1]-q("y")
        qx = s.X+W*(dx*c+dy*n+s.pv[0]-s.X); qy = s.Y+W*(-dx*n+dy*c+s.pv[1]-s.Y); ux, uy = qx, qy
        if s.face: fx, fy, rx, ry = s.face; d = np.clip(1-((qx-fx)/rx)**2-((qy-fy)/ry)**2, 0, 1); d = d*d; ux = ux-g(now, "yaw")*d; uy = uy-g(now, "nod")*d
        for j, (bx, by, rx, ry, side) in enumerate(s.br):                     # side: +1 when the inner end is to the right
            u, v = (qx-bx)/rx, (qy-by)/ry; e = np.exp(-(u*u+v*v)**1.5); m = .16*ry; uy = uy+e*m*np.tanh((g(now, "brow")*(.45+.55*np.tanh(u*side*1.6))-g(now, "frown"))/m)
        A = lambda v, o: ((v)*K-o-.0).astype(F32); C = cv2.remap(p, A(ux, x0), A(uy, y0), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); al = cv2.remap(s.a, A(qx, x0), A(qy, y0), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[..., None]
        u = s.behind(p); u = u if s.bk is None else u*(1-s.bk[1])+s.bk[0]+(s.bk[1]*s.behind(p-s.ref, s.kn) if hasattr(s, 'ref') else 0); o = p*(1-s.big)+u*s.big; o = o*(1-al)+C*al; o = p*(1-s.mix)+o*s.mix; im[y0:y1, x0:x1] = o*(1-s.fr)+p*s.fr; return im
class Gaze:
    def __init__(s, im, opening, iris):       # opening = the eye between the lash lines; iris = (x, y, rx, ry)
        lo, hi = np.min(opening, 0)-6, np.max(opening, 0)+6; s.b = x0, y0, x1, y1 = [int(v*K) for v in (*lo, *hi)]; p = im[y0:y1, x0:x1].astype(F32); Y, X = np.mgrid[y0:y1, x0:x1].astype(F32)/K; m = np.zeros(X.shape, np.uint8); cv2.fillPoly(m, [np.round((np.array(opening)*K-[x0, y0])*8).astype(np.int32)], 255, cv2.LINE_AA, 3); s.o = cv2.GaussianBlur(m.astype(F32)/255, (0, 0), .8)[..., None]
        x, y, rx, ry = iris; s.i = iris; s.X, s.Y = X, Y; e = ((X-x)/(rx+1.4))**2+((Y-y)/(ry+1.4))**2; know = ((m > 250) & (e > 1) & (p.min(2) > 60)).astype(F32); num, den = 0, 0
        for r in (1.5, 4, 10, 25): q = 10.**-(3*np.log2(r)); num = num+cv2.GaussianBlur(p*know[..., None], (0, 0), r)*q; den = den+cv2.GaussianBlur(know, (0, 0), r)*q
        s.white = np.where(know[..., None] > 0, p, num/np.maximum(den, 1e-20)[..., None]).astype(F32); s.p = p; top = np.where(m > 200, Y, 1e9).min(0); s.top = np.where(top > 1e8, y, top).astype(F32)
    def __call__(s, im, gx, gy):
        if abs(gx)+abs(gy) < .05: return im
        x0, y0, x1, y1 = s.b; x, y, rx, ry = s.i; X, Y = s.X-gx, s.Y-gy; t = np.interp(X, s.X[0], s.top)+1.1; C = cv2.remap(s.p, (X*K-x0).astype(F32), (np.maximum(Y, t)*K-y0).astype(F32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        r = np.sqrt(((X-x)/rx)**2+((Y-y)/ry)**2); a = np.clip((1.04-r)*rx*K*.7+.5, 0, 1)[..., None]; e = s.white*(1-a)+C*a; im[y0:y1, x0:x1] = im[y0:y1, x0:x1]*(1-s.o)+e*s.o; return im
SPEED = dict(gx=5.5, gy=5.5, brow=2.6, frown=2.8)            # cycles per second; everything else 1.5
def play(keys, t0, t1, fps=30, sub=8):
    """keys = [(time, dict(...))]: where the character wants to be from that moment; a value not named stays as it was. The first key is where the shot begins. 'v' = speed factor."""
    n = int(round((t1-t0)*fps))+1; names = sorted({k for _, d in keys for k in d if k != "v"}); st = {k: [float(keys[0][1].get(k, 0)), 0.] for k in names}; goal = {k: st[k][0] for k in names}; sp = 1.; out = []; j = 1; dt = 1/fps/sub
    for i in range(n):
        out.append({k: st[k][0] for k in names})
        for q in range(sub):
            t = t0+(i+q/sub)/fps
            while j < len(keys) and keys[j][0] <= t: sp = keys[j][1].get("v", 1.); goal.update({k: v for k, v in keys[j][1].items() if k != "v"}); j += 1
            for k in names: w = 6.283*(SPEED.get(k) or 1.5*sp); z = .78; a = w*w*(goal[k]-st[k][0])-2*z*w*st[k][1]; st[k][1] += a*dt; st[k][0] += st[k][1]*dt
    return lambda t: out[int(np.clip(round((t-t0)*fps), 0, n-1))]
