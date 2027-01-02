"""The empty jeep seen from the front (rear_e1, rear_f1, rear_g1) is what shows behind the heads in e1, f1 and g1 when they move: no smears, no loose hairs left standing."""
import os, cv2, numpy as np
F = np.float32; P = {}; D = os.path.dirname(os.path.abspath(__file__))
CLOTH = dict(f1=1092, g1=1232)                                                      # the middle of Elias' collar: its dark inside is cloth, not hair
def clean(s, p):
    if s.name not in P: P[s.name] = cv2.imread(f"{D}/../../03-sino-ang-magmamaneho/frames/rear_{s.name}.png").astype(F)
    y = 1176; pl = P[s.name]
    x0, y0, x1, y1 = p.b; im, pl, g = s.im[y0:y1, x0:x1], pl[y0:y1, x0:x1], s.glass[y0:y1, x0:x1].reshape(y1-y0, x1-x0); dist = lambda m: cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 5)
    d0 = cv2.GaussianBlur(np.abs(im-pl).max(2), (0, 0), 1); rim = cv2.erode((p.a > .3).astype(np.uint8), np.ones((49, 49))) == 0; jeep = ((d0 < 10) & rim).astype(np.uint8)      # bits of the jeep caught at the edge of the cut-out stay with the jeep
    n, l, st, _ = cv2.connectedComponentsWithStats(jeep); out = np.unique(l[(p.a < .1) & (jeep > 0)]); jeep = np.isin(l, out[out > 0]).astype(np.uint8); jeep = 1-cv2.GaussianBlur(jeep.astype(F), (0, 0), .8); p.a = p.a*(jeep if p.a.ndim == 2 else jeep[..., None])
    part = p.a > .3; who = cv2.GaussianBlur(np.abs(im-pl).max(2), (0, 0), 1) > 9; yy, xx = np.mgrid[y0:y1, x0:x1]; seat = yy > y; who = cv2.morphologyEx(who.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3))) > 0; dark = cv2.GaussianBlur(im.max(2), (0, 0), 1) < 105
    near = dist(part); hair = who & ~part & dark & (near < 30); cloth = (yy > 1092) & (abs(xx-CLOTH.get(s.name, -999)) < 150) & ~part; hair &= ~cloth; other = who & ~part & ~hair & (near > 2); other = cv2.morphologyEx(other.astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7))) > 0; other |= cloth; back = ~who & ~part & ~cloth
    al = (dist(back) < dist(other)).astype(F)*(1-np.clip(g*1.5, 0, 1))*np.clip((y+70-yy)/8, 0, 1); al = cv2.GaussianBlur(al, (0, 0), 1.5); loose = cv2.dilate((hair & ~other).astype(np.uint8), np.ones((9, 9))).astype(F)*al
    p.big = np.maximum(p.big, np.clip(cv2.GaussianBlur(loose, (0, 0), 1.4)*1.2, 0, 1)[..., None]); k = np.zeros(pl.shape[:2], F) if p.bk is None else p.bk[1][..., 0]; al = al[..., None]
    old = 0 if p.bk is None else p.bk[0]; p.bk = [pl*al+old*(1-al), al+k[..., None]*(1-al)]
    h, w = pl.shape[:2]; real = (cv2.GaussianBlur(np.abs(im-pl).max(2), (0, 0), 1) < 9)*(g < .02)*(p.big[..., 0] < .02); p.ref = im.copy(); p.kn = cv2.resize(real.astype(F), (w//4, h//4), interpolation=cv2.INTER_AREA); p.kn[p.kn < .98] = 0    # where the light of the moment is read from
