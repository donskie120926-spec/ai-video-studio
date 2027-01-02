"""The empty jeep seen from the front (rear_plate.png) is what shows behind the heads in e1, f1 and g1 when they move: no smears, no loose hairs left standing."""
import os, cv2, numpy as np
F = np.float32; P = []; D = os.path.dirname(os.path.abspath(__file__))
RAIL = dict(e1=(1158, 700, 835), f1=(1176, 690, 820), g1=(1164, 805, 885))      # where the seat begins, and a clean piece of it between the people
CLOTH = dict(f1=1092, g1=1232)                                                      # the middle of Elias' collar: its dark inside is cloth, not hair
def clean(s, p):
    if not P: P.append(cv2.imread(f"{D}/../../03-sino-ang-magmamaneho/frames/rear_plate.png").astype(F))
    y, a, b = RAIL[s.name]; pl = P[0].copy(); m = np.clip((np.arange(pl.shape[0])-y)/6, 0, 1)[:, None, None].astype(F); row = np.median(s.im[:, a:b], 1)[:, None]; pl = pl*(1-m)+row*m
    x0, y0, x1, y1 = p.b; im, pl, g = s.im[y0:y1, x0:x1], pl[y0:y1, x0:x1], s.glass[y0:y1, x0:x1].reshape(y1-y0, x1-x0); dist = lambda m: cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 5)
    part = p.a > .3; who = cv2.GaussianBlur(np.abs(im-pl).max(2), (0, 0), 1) > 9; yy, xx = np.mgrid[y0:y1, x0:x1]; seat = yy > y; who = np.where(seat, np.abs(im-pl).max(2) > 42, who); who = cv2.morphologyEx(who.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3))) > 0; dark = cv2.GaussianBlur(im.max(2), (0, 0), 1) < 105
    near = dist(part); hair = who & ~part & dark & (near < 30); cloth = (yy > 1092) & (abs(xx-CLOTH.get(s.name, -999)) < 150) & ~part; hair &= ~cloth; other = who & ~part & ~hair & (near > 2); other = cv2.morphologyEx(other.astype(np.uint8), cv2.MORPH_OPEN, np.ones((7, 7))) > 0; other |= cloth; back = ~who & ~part & ~cloth
    al = (dist(back) < dist(other)).astype(F)*(1-np.clip(g*1.5, 0, 1))*np.clip((xx-170)/20, 0, 1)**seat*np.clip((y+60-yy)/8, 0, 1); al = cv2.GaussianBlur(al, (0, 0), 1.5); loose = cv2.dilate((hair & ~other).astype(np.uint8), np.ones((9, 9))).astype(F)*al
    p.big = np.maximum(p.big, np.clip(cv2.GaussianBlur(loose, (0, 0), 1.4)*1.2, 0, 1)[..., None]); k = np.zeros(pl.shape[:2], F) if p.bk is None else p.bk[1][..., 0]; al = al[..., None]
    old = 0 if p.bk is None else p.bk[0]; p.bk = [pl*al+old*(1-al), al+k[..., None]*(1-al)]
    h, w = pl.shape[:2]; real = (cv2.GaussianBlur(np.abs(im-pl).max(2), (0, 0), 1) < 9)*(g < .02)*(p.big[..., 0] < .02); p.ref = im.copy(); p.kn = cv2.resize(real.astype(F), (w//4, h//4), interpolation=cv2.INTER_AREA); p.kn[p.kn < .98] = 0    # where the light of the moment is read from
