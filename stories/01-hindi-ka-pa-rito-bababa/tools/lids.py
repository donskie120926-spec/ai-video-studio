"""Blinks for painted eyes: the upper lash line itself travels down, clean skin follows it, nothing of the open eye is left behind."""
import cv2, numpy as np
F32 = np.float32; K = 1536/720
class Lid:
    def __init__(s, scene, cover, up, shut, th, out=1):          # cover = polygon over eye and lashes; up, shut = lash line open and closed (x, y); th = its thickness; out = side of the outer corner
        s.th = th; s.out = out; m0, m1 = np.min(cover, 0)-14, np.max(cover, 0)+14; s.b = x0, y0, x1, y1 = [max(0, int(v*K)) for v in (*m0, *m1)]; im = scene.im; p = im[y0:y1, x0:x1].copy(); n = np.zeros(p.shape[:2], np.uint8); cv2.fillPoly(n, [np.round(np.array(cover)*K-[x0, y0]).astype(np.int32)], 255); s.m = cv2.GaussianBlur(n.astype(F32)/255, (0, 0), 1.3)
        k = 2; q = cv2.resize(cv2.medianBlur(p.astype(np.uint8), 5), None, fx=1/k, fy=1/k, interpolation=cv2.INTER_AREA).astype(F32); hs = cv2.dilate((cv2.resize(n, (q.shape[1], q.shape[0]), interpolation=cv2.INTER_NEAREST) > 0).astype(np.uint8), np.ones((3, 3))) > 0; lm = q.sum(2); ref = np.percentile(lm[~hs], 60); hs |= cv2.dilate(((lm < .72*ref) | (lm > 1.35*ref)).astype(np.uint8), np.ones((3, 3))) > 0
        f = q.copy(); f[hs] = np.median(q[~hs], 0)
        for _ in range(3000): f[hs] = (cv2.blur(f, (3, 3))*9-f)[hs]/8
        f = cv2.resize(f, (p.shape[1], p.shape[0]), interpolation=cv2.INTER_CUBIC); r = cv2.GaussianBlur(np.random.default_rng(5).normal(0, 1, p.shape[:2]).astype(F32), (0, 0), 1.1); s.skin = f+(r/r.std()*1.3)[..., None]
        s.Y, s.X = np.mgrid[y0:y1, x0:x1].astype(F32)/K; fit = lambda c: np.poly1d(np.polyfit(*np.array(c, float).T, 3 if len(c) > 4 else 2)); s.x0, s.x1 = max(up[0][0], shut[0][0]), min(up[-1][0], shut[-1][0]); cx = np.clip(s.X, s.x0, s.x1); s.u, s.d = fit(up)(cx).astype(F32), fit(shut)(cx).astype(F32); s.t = (s.X-s.x0)/(s.x1-s.x0); s.ink = np.minimum(np.median(q[~hs], 0)*.16, 40)
    def __call__(s, im, b):
        if b < .03: return im
        x0, y0, x1, y1 = s.b; e = s.u+(s.d-s.u)*F32(min(1, b*1.02)); mix = F32(min(1, b*6)); above = np.clip((e-s.Y)*K*1.2+.5, 0, 1); full = F32(np.clip((b-.88)/.1, 0, 1)); a = (s.m*np.maximum(above, full)*mix)[..., None]; near = np.exp(-np.maximum(e-s.Y, 0)/(s.th*2.6))*(.10*b); o = im[y0:y1, x0:x1]; o = o*(1-a)+s.skin*(1-near)[..., None]*a
        t = np.clip(s.t, 0, 1); q = t if s.out > 0 else 1-t; w = s.th*(.34+.66*np.sin(np.pi*np.clip(q*.86+.10, 0, 1))**.7)*(.8+.35*q); body = np.clip((w-abs(s.Y-e))*K*.9+.5, 0, 1)*np.clip((.5-abs(s.t-.5))*(s.x1-s.x0)*K*.7+.6, 0, 1)
        la = np.zeros_like(body)                                     # three small lashes at the outer corner
        for g, L in ((.99, 3.4), (.90, 3.0), (.80, 2.5)) if s.out else ():
            gx = s.x0+(s.x1-s.x0)*(g if s.out > 0 else 1-g); j = min(e.shape[1]-1, max(0, int(gx*K)-x0)); gy = float(e[0, j]); dx, dy = s.out*.72, .55*b-.45*(1-b); n = np.hypot(dx, dy); dx, dy = dx/n, dy/n; u = (s.X-gx)*dx+(s.Y-gy)*dy; v = (s.X-gx)*dy-(s.Y-gy)*dx-.06*u*u*s.out*0; L = L*s.th*.9; la = np.maximum(la, np.clip((s.th*.46*np.clip(1-u/L, 0, 1)-abs(v))*K*.9+.5, 0, 1)*(u > -.5)*(u < L))
        k = (np.maximum(body, la)*mix*.96)[..., None]; im[y0:y1, x0:x1] = o*(1-k)+s.ink*k; return im
