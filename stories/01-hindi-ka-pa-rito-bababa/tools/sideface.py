"""A mouth seen from the side: the lower lip and the jaw go down as one piece, the inside of the mouth is painted in the gap, the upper lip and teeth stay."""
import cv2, numpy as np
F32 = np.float32; K = 1536/720; S = lambda a, b, q: (lambda r: r*r*(3-2*r))(np.clip((q-a)/(b-a), 0, 1))
class Side:
    def __init__(s, edge, front, chin, shut=2.2, most=4.6, gain=.24, dark=(52, 20, 22), tongue=(120, 56, 54), soft=46, left=False, back=0):   # edge = top of the lower lip from the corner to the front (left = faces left); front = x where the lips end; chin = its y; shut = how far the lower lip goes up to close
        s.left, s.so, s.bk = left, soft, back          # back = how soon the background in front of the lips stops moving (0 = not at all)
        if left: edge = [(720-x, y) for x, y in edge]; front = 720-front
        s.e, s.fx, s.ch, s.sh, s.mo, s.ga = np.array(edge, F32), front, chin, shut, most, gain; s.d, s.t = np.array(dark[::-1], F32), np.array(tongue[::-1], F32)
    def __call__(s, im, p):
        full = im
        if s.left: im = im[:, ::-1]
        g = min(s.mo, -s.sh+s.ga*float(p[0]))
        if abs(g) < .05: return full
        c = s.e[0, 0]; x0, x1, y0, y1 = [int(v*K) for v in (c-4, s.fx+26, s.e[:, 1].min()-10, s.ch+s.so+6)]; Y, X = np.mgrid[y0:y1, x0:x1].astype(F32); Y /= K; X /= K; ed = np.interp(X, s.e[:, 0], s.e[:, 1]).astype(F32); tp = np.clip((X-c)/(s.fx-c), 0, 1)**.75
        if s.bk: tp = tp*(1-S(s.fx+4, s.fx+4+s.bk, X))
        G = g*tp; src = im[y0:y1, x0:x1].copy(); fade = 1-S(s.ch-4, s.ch+s.so, Y); sh = G*fade; low = Y > ed+G; my = np.where(low, Y-sh, Y); mx = X.copy(); gap = (~low) & (Y > ed)
        mx = np.where(gap & (X > s.fx), X+7*np.clip((s.fx+3.2-X)/3.2, 0, 1), mx); o = cv2.remap(src, (mx*K-x0).astype(F32), (my*K-y0).astype(F32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        if g > 0:
            A = lambda d: np.clip(d*K+.5, 0, 1); q = np.clip((Y-ed)/np.maximum(G, .1), 0, 1); fr = s.fx-1.1*np.sin(np.pi*q)*min(1, g/3); a = A(Y-ed)*A(ed+G-Y)*A(fr-X); t = S(.42, .62, q)*np.clip((s.fx-5-X)/3, 0, 1)*min(1, g/3); col = s.d*(1-t[..., None])+s.t*t[..., None]; a = a[..., None].astype(F32); o = o*(1-a)+col.astype(F32)*a
        im[y0:y1, x0:x1] = o; return full
def hug(): import hug as h; return h
NANAY_D3 = lambda: hug().N.side([(275, 519.6), (281, 522.2), (288, 524.6), (295, 526.4), (300, 526.8), (303.5, 525.4), (306, 524.5)], 304.5, 572)                  # the two of them on the bench
MIA_D3 = lambda: hug().M.side([(426.5, 531.5), (418, 529.8), (410, 529.2), (405, 529.2), (402, 529.6), (399, 530)], 402.5, 545, 3.6, 2.6, .22, (58, 24, 26), soft=15, left=True)
ELIAS_F2 = lambda: Side([(172, 487), (178, 494.5), (185, 500), (191, 503.2), (194, 502.6), (197, 500.5)], 196.5, 530, 2.6, 5., .24, (52, 24, 24), soft=34, back=10)          # the memory with the helmet
