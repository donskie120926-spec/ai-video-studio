"""Takes the rolled-up plastic and its straps out of the pictures, so the plastic can be drawn hanging down: python3 unroll.py IN.png OUT.png (the name of OUT is the scene).
The view is carried up from just below the roll and the dark line of the frame is drawn again."""
import sys, os, cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from curtains import ROLLS
K = 1536/720; F = np.float32; o = cv2.imread(sys.argv[1]).astype(F); H, W = o.shape[:2]; n = os.path.basename(sys.argv[2])[:-4]; r = np.random.default_rng(3)
def smooth(p, k=2):
    p = np.array(p, float)
    for _ in range(k): p = np.concatenate([p[:1], np.stack([p[:-1]*.8+p[1:]*.2, p[:-1]*.2+p[1:]*.8], 1).reshape(-1, 2), p[-1:]])
    return p
def mask(pts, width=0, soft=.8):
    m = np.zeros((H, W), np.uint8); q = [np.round(np.array(pts)*K*16).astype(np.int32)]
    cv2.polylines(m, q, False, 255, width, cv2.LINE_AA, 4) if width else cv2.fillPoly(m, q, 255, cv2.LINE_AA, 4)
    return cv2.GaussianBlur(m.astype(F)/255, (0, 0), soft)[..., None]
med = cv2.GaussianBlur(cv2.medianBlur(o.astype(np.uint8), 21), (0, 0), 4).astype(F); Y, X = np.mgrid[0:H, 0:W].astype(F)
for q in ROLLS[n]:
    s = q.get('soft', .8); low = np.array(q['low'], float)*K; lo = np.interp(X[0], *low.T).astype(F)[None]+9*K
    my = lo+np.clip(lo-Y, 0, None)*.45; f = cv2.remap(med, X, np.clip(my, 0, H-1), cv2.INTER_LINEAR)
    if 'src' in q: a, b, c, d = [int(v*K) for v in q['src']]; f[:] = np.median(o[b:d, a:c].reshape(-1, 3), 0)
    f = cv2.GaussianBlur(f, (0, 0), 5); f = f*(1-.10*np.clip((lo-Y)/(70*K), 0, 1))[..., None]+cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(F), (0, 0), 1.)[..., None]*3
    m = mask(smooth(q['p'], 1), 0, s); o = o*(1-m)+f*m; l = mask(smooth(q['line']), 5 if s < 2 else 6, s)*(.92 if s < 2 else .8); o = o*(1-l)+np.array([44, 38, 36], F)*l
cv2.imwrite(sys.argv[2], np.clip(o, 0, 255).astype(np.uint8))
