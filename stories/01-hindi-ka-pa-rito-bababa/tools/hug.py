"""Nanay and Mia on the long bench (d3): the acting was made on the first picture, where they stood larger. N and M bring its coordinates (and the size of every movement) to where Nanay and Mia sit now."""
import cv2, numpy as np
from acting import Part
from sideface import Side
class Map:
    def __init__(s, m): s.m = np.array(m); s.k = float(np.sqrt(np.linalg.det(s.m[:, :2])))
    def p(s, q): return tuple(float(v) for v in s.m[:, :2]@np.array(q, float)+s.m[:, 2])
    def l(s, qs): return [s.p(q) for q in qs]
    def eye(s, e): x, y, hw, deg, *r = e; return (*s.p((x, y)), hw*s.k, deg, *[v*s.k for v in r])
    def lid(s, i, cover, up, shut, th, out=1): return (i, s.l(cover), s.l(up), s.l(shut), th*s.k, out)
    def part(s, im, area, sure, pivot, ramps, face=None, brows=(), hold=(), stray=(), who=None, **k):
        k_ = s.k; f = Part(im, s.l(area), [s.l(q) for q in sure], s.p(pivot), [(s.p(a), s.p(b)) for a, b in ramps], face and (*s.p(face[:2]), face[2]*k_, face[3]*k_), [(*s.p(b[:2]), b[2]*k_, b[3]*k_, b[4]) for b in brows], hold=[s.l(q) for q in hold], stray=[s.l(q) for q in stray], **k)
        if who is not None:                    # the soft rim of the hair goes with the head
            top = (f.Y < who).astype(np.float32)[..., None]; w = cv2.GaussianBlur(cv2.dilate(f.big, np.ones((19, 19), np.uint8)), (0, 0), 2)
            f.big = np.maximum(f.big, w[..., None]*top); h, l = f.know.shape; f.know = np.minimum(f.know, 1-(cv2.resize(cv2.dilate(f.big, np.ones((9, 9), np.uint8))*top[..., 0], (l, h), interpolation=cv2.INTER_AREA) > .05).astype(np.float32))
        return small(f, k_)
    def side(s, edge, front, chin, shut=2.2, most=4.6, gain=.24, dark=(52, 20, 22), tongue=(120, 56, 54), soft=46, left=False, back=0):
        y = np.mean([q[1] for q in edge]); return Side(s.l(edge), s.p((front, y))[0], s.p((front, chin))[1], shut*s.k, most*s.k, gain*s.k, dark, tongue, soft*s.k, left, back)
class small:                                  # the same acting on a smaller figure: shifts shrink with it, turns do not
    def __init__(s, f, k): s.f, s.k = f, k
    def __getattr__(s, n): return getattr(s.f, n)
    def __call__(s, im, now, late=None): q = lambda d: None if d is None else {a: v*(1 if a == "rot" else s.k) for a, v in d.items()}; return s.f(im, q(now), q(late))
N = Map([[.68534, -.02386, 112.223], [.02578, .72886, 130.947]])
M = Map([[.65206, .00181, 101.997], [.00046, .67517, 152.707]])
