"""Episode 5, version 2: version 1 with real mouth shapes, natural blinks and acting (perform5.py). See talk.py for the commands."""
import episode5 as e, story as st
from talk import *
import mialids, perform, perform5
from rigs4 import RIGS as R4
mv = lambda q, dx, dy: [(x+dx, y+dy) for x, y in q]
ELI1 = M("elias", 580.8, 531.6, 21.5, 21.5, -1, mv([(494.5, 530), (499, 526.5), (511, 522.5), (520, 523.5), (528, 522.5), (541.5, 526), (542, 531), (533, 536), (529, 543.8), (510, 543.8), (505, 537), (496, 532.5)], 62.5, 3.6), (581, 565, 36), 0, dict(DARK, up=(120, 66, 54), low=(140, 82, 66), shade=(98, 66, 52), teeth=(204, 194, 184)), .46, .62, .80, .22, .85, .9, .8)
MIA1 = M("mia", 180, 576.4, 14, 9.5, -15, [(163, 581.5), (167, 575), (175, 571), (189, 570), (191.5, 572), (189, 579.5), (185.5, 587), (180, 591.5), (172, 591), (168.5, 585)], (178, 600, 24), 5, dict(DARK, up=(158, 80, 68), low=(172, 94, 80), shade=(146, 98, 80), teeth=(214, 206, 198)), .36, .85, .85, .24, .95, .95, .3)
BATA1 = M("bata", 281.5, 655.4, 11.5, 11.5, 13, [(267, 650.5), (276, 651.5), (286, 655), (295, 656.5), (294, 661), (286, 664), (283, 668.8), (274, 667.5), (271.5, 661)], (287, 684, 28), 4, dict(DARK, up=(158, 100, 70), low=(166, 106, 76), shade=(150, 98, 66), teeth=(226, 218, 210)), .27, .42, .42, .22, 1., .9, -7.6)
BOY2 = M("bata", 330.5, 620, 11, 11, -4, [(317.5, 620.5), (320, 617.3), (330, 616.3), (342.3, 615.8), (343, 621), (339, 628.5), (331, 631), (323, 629), (318, 624.5)], (336, 639, 26), 8, dict(DARK, up=(164, 98, 72), low=(172, 104, 78), shade=(160, 98, 70), teeth=(230, 222, 212)), .27, .42, .42, .16, 1., .9, -8)
TAT3 = M("tatay", 272.5, 553.8, 37, 31, 3.5, [(232, 547.3), (240, 548.8), (255, 549.8), (270, 549.4), (290, 550.8), (306, 551.6), (306, 556), (300, 565), (294, 576), (281, 580.5), (262, 580.5), (252, 572), (243, 562), (234, 551.5)], (276, 610, 56), 0, dict(DARK, up=(122, 64, 44), low=(146, 80, 56), shade=(106, 64, 44), teeth=(214, 200, 184)), .62, .45, .80, .14, .85, .85, -4.4)
MIA4 = M("mia", 211, 666.4, 21, 20, -1, [(187.5, 664), (200, 662), (220, 661), (234.5, 664), (233.5, 670), (227, 682), (223, 691), (212, 695.5), (202, 693), (195, 682), (189, 674)], (214, 704, 40), 15, dict(DARK, up=(172, 90, 76), low=(184, 98, 82), shade=(152, 98, 78), teeth=(228, 220, 210)), .50, .72, .82, .20, 1., 1., -8.4)
ELI4 = M("elias", 496, 726.6, 14.5, 22, 0, [(477.8, 722), (484, 719.3), (492, 718.8), (505, 721), (519.5, 723.5), (520, 729), (508, 732.5), (503, 736), (501, 745), (484, 746), (482, 735), (479, 730.5)], (501, 768, 34), 4, dict(DARK, up=(158, 94, 68), low=(172, 110, 80), shade=(150, 102, 72), teeth=(220, 210, 198)), .42, .62, .80, .22, .75, .9, -3.6)
RIGS = dict(R4, g1=[MIA1, BATA1, ELI1], g2=[BOY2], g3=[TAT3], g4=[MIA4, ELI4])
for n in mialids.E: RIGS[n] = list(RIGS.get(n, COMMON.get(n, [])))+[mialids.give(n)]
e.talk = lambda im, *a, **k: im; _fr = Scene.frame; _gl = e.glow                       # the old stretched mouths are off
def gl5(im, x, y, *a):
    if (x, y) == (222, 465): perform.COIN[:] = [a]; return im
    return _gl(im, x, y, *a)
e.glow = gl5
def fr5(s, t, cam, body=(), *a, **k):
    n = getattr(s, "name", 0)
    if a: k["blink"], a = a[0], a[1:]
    if n == "c4a": k["blink"] = [min(float(b), .2) if 24.98 < t < 26.6 else b for b in k["blink"]]
    if n not in perform5.STILL: body = perform.calm(n, t, body)
    look, act = perform.act(s, t, CUR[0], LOUD); k["blink"], late = mialids.use(s, k.get("blink", ()), k.get("post")); k["blink"] = perform5.lids(n, t, k["blink"])
    k["post"] = lambda im, t: perform.coin(_gl, act(late(look(im), t) if late else look(im)), t); return _fr(s, t, cam, body, *a, **k)
Scene.frame = fr5
_tr = mo.track
def track(words, loud, n, *a, **k):                     # Mia's sob at 22 s and her laugh through tears at 52 s have no words, only breath
    P = _tr(words, loud, n, *a, **k)
    if any(w == "Dalawa" for w, _, _ in words):
        l = np.convolve(loud, np.ones(3)/3, "same"); T = np.arange(n)/30
        for x, y, g, base, form in ((21.98, 22.85, 24, 2, (.90, .3, .4)), (51.95, 52.80, 36, 6, (1.08, 0, 1))):
            b = np.clip((T-x)/.12, 0, 1)*np.clip((y-T)/.12, 0, 1); q = np.minimum(15, base+g*l)*b; P[:, 0] = np.maximum(P[:, 0], q)
            for j, v in enumerate(form): P[:, 1+j] = P[:, 1+j]*(1-b)+v*b
        b = np.clip((T-54.75)/.25, 0, 1)*np.clip((55.3-T)/.1, 0, 1); P[:, 0] = np.maximum(P[:, 0], 7*b); P[:, 3] = np.maximum(P[:, 3], b)          # and she keeps smiling
    return P
mo.track = track
c = e.CUT; run(e, st, [(0, round(c["leave"]*30))], RIGS)
