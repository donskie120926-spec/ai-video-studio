"""The steering wheel with the towel as its own cut-out layer: it turns in its own plane, the rim stays on its ellipse, seat and dashboard never bend."""
import cv2, numpy as np
F32 = np.float32; K = 1536/720
RIM = [(66, 740), (138, 641), (255, 605), (300, 611), (340, 627), (400, 702), (398, 730), (380, 767), (340, 806), (300, 829), (250, 845), (200, 849), (160, 843), (142, 838)]
P = dict(towel=[(139, 632), (160, 621), (180, 614), (190, 605), (203, 600), (222, 604), (240, 599), (262, 597), (274, 601), (277, 612), (278, 640), (281, 667), (285, 699), (262, 720), (210, 760), (206, 775), (198, 800), (192, 816), (183, 824), (170, 825), (145, 817), (130, 808), (132, 779), (113, 762), (113, 756), (121, 735), (128, 705), (131, 680), (134, 655)],
    hub=[(195, 730), (199, 715), (215, 703), (240, 697), (265, 697), (279, 703), (287, 716), (288, 735), (285, 748), (276, 760), (262, 766), (240, 771), (212, 775), (200, 762), (194, 745)], right=[(278, 700), (330, 686), (380, 670), (394, 690), (375, 699), (330, 717), (287, 737)], low=[(208, 762), (242, 764), (229, 792), (219, 830), (178, 830), (193, 808), (203, 785)],
    fold=[(326, 687), (332, 665), (341, 650), (351, 639), (363, 636), (376, 641), (386, 652), (396, 666), (400, 680), (392, 700), (350, 700)], outer=[(396, 675), (401, 680), (405, 700), (412, 725), (418, 750), (421, 765), (413, 776), (403, 788), (395, 789), (385, 782), (373, 781), (383, 762), (392, 738), (394, 710)],
    back=[(320, 716), (342, 700), (367, 696), (367, 730), (369, 752), (371, 800), (375, 830), (379, 850), (373, 859), (357, 864), (359, 886), (353, 894), (340, 896), (326, 891), (322, 882), (310, 878), (299, 870), (302, 850), (304, 830), (306, 800), (311, 780), (315, 740)], left=[(139, 836), (216, 843), (216, 886), (213, 893), (200, 890), (187, 882), (175, 874), (162, 870), (149, 868)])
SEAT = [(0, 751), (50, 756), (80, 763), (100, 772), (115, 786), (127, 802), (137, 824), (150, 870), (165, 930), (180, 980), (192, 1020), (0, 1020)]
class Wheel:
    def __init__(s, im):
        x0, y0, x1, y1 = s.b = [int(v*K) for v in (0, 560, 470, 940)]; h, w = y1-y0, x1-x0; p = im[y0:y1, x0:x1].astype(F32); pts = lambda q: np.round((np.array(q)*K-[x0, y0])*16).astype(np.int32)
        def poly(m, q): cv2.fillPoly(m, [pts(q)], 255, cv2.LINE_AA, 4); return m
        (cx, cy), (d1, d2), ang = cv2.fitEllipse(np.array(RIM, F32)); s.c = np.array([cx, cy]); r = np.radians(ang); Q = np.array([[np.cos(r), -np.sin(r)], [np.sin(r), np.cos(r)]]); s.E = Q@np.diag([d1/2, d2/2])@Q.T; Ei = np.linalg.inv(s.E)
        Y, X = np.mgrid[y0:y1, x0:x1].astype(F32)/K; U = Ei[0, 0]*(X-cx)+Ei[0, 1]*(Y-cy); V = Ei[1, 0]*(X-cx)+Ei[1, 1]*(Y-cy); R = np.hypot(U, V); rim = (np.clip((1.012-R)*140, 0, 1)*np.clip((R-.868)*140, 0, 1)*255).astype(np.uint8)
        seat = poly(np.zeros((h, w), np.uint8), SEAT); m = rim.copy()
        for q in P.values(): poly(m, q)
        s.seat = cv2.GaussianBlur(seat.astype(F32)/255, (0, 0), 1.)[..., None]; s.a = cv2.GaussianBlur(m.astype(F32)/255, (0, 0), .9)
        # the arc of the rim that the seat hides: taken from its visible neighbour along the rim
        T = np.degrees(np.arctan2(V, U)); hid = (cv2.dilate(seat, np.ones((9, 9))) > 0) & (rim > 0); t0, t1 = np.percentile(T[hid] % 360, [0, 100]); mid = (t0+t1)/2; T2 = np.where(T % 360 < mid, 2*t0-T % 360-1, 2*t1-T % 360+1); ru, rv = R*np.cos(np.radians(T2)), R*np.sin(np.radians(T2))
        mx = ((s.E[0, 0]*ru+s.E[0, 1]*rv+cx)*K-x0).astype(F32); my = ((s.E[1, 0]*ru+s.E[1, 1]*rv+cy)*K-y0).astype(F32); cp = cv2.remap(p, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); hm = cv2.GaussianBlur(hid.astype(F32), (0, 0), 1.)[..., None]; s.l = (p*(1-hm)+cp*hm); s.a = np.where((seat > 0) & (rim == 0), 0, s.a).astype(F32)
        # what is behind the wheel
        k = 3; g = cv2.dilate(((s.a > .03) & (seat < 128)).astype(np.uint8), np.ones((7, 7))); q = cv2.resize(p, (w//k, h//k), interpolation=cv2.INTER_AREA); gs = cv2.dilate(cv2.resize(np.maximum(g, cv2.dilate((seat > 0).astype(np.uint8), np.ones((15, 15)))), (w//k, h//k), interpolation=cv2.INTER_NEAREST), np.ones((3, 3))); q = cv2.inpaint(np.clip(q, 0, 255).astype(np.uint8), gs, 7, cv2.INPAINT_TELEA).astype(F32)
        s.bg = cv2.resize(q, (w, h), interpolation=cv2.INTER_CUBIC); s.g = cv2.GaussianBlur(g.astype(F32), (0, 0), 1.2)[..., None]
    def __call__(s, im, a):
        x0, y0, x1, y1 = s.b; o = im[y0:y1, x0:x1]; t = np.radians(a); A = s.E@np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])@np.linalg.inv(s.E); c = s.c*K-[x0, y0]; M = np.hstack([A, (c-A@c)[:, None]]); sz = (x1-x0, y1-y0)
        l = cv2.warpAffine(s.l*s.a[..., None], M, sz, flags=cv2.INTER_CUBIC); al = np.clip(cv2.warpAffine(s.a, M, sz, flags=cv2.INTER_LINEAR), 0, 1)[..., None]; b = o*(1-s.g)+s.bg*s.g; r = b*(1-al)+np.maximum(l, 0); im[y0:y1, x0:x1] = r*(1-s.seat)+o*s.seat; return im
