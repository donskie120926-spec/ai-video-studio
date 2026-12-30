"""Episode 4, version 2: version 1 with real mouth shapes, natural blinks, and the characters act (perform.py) (see talk.py for the commands)."""
import episode4 as e, story as st
from talk import *
from sideface import ELIAS_F2
import mialids
BIN = M("elias", 371, 424, 21, 43, -10.6, [(346, 421), (351, 429), (357, 433), (361, 441), (371, 447), (383, 446), (393, 440), (398, 432), (407, 425), (418, 416), (418, 408), (409, 409), (400, 413.5), (378, 414), (357, 417)], (378, 476, 52), 0, dict(DARK, up=(124, 70, 56), low=(136, 82, 68), shade=(102, 72, 54), teeth=(206, 196, 186)), .62, .66, .82, .22, .85, .9, -2.2)
ELI = M("elias", 518.5, 528.2, 22.5, 22.5, -1, [(494.5, 530), (499, 526.5), (511, 522.5), (520, 523.5), (528, 522.5), (541.5, 526), (542, 531), (533, 536), (529, 543.5), (510, 543.5), (505, 537), (496, 532.5)], (519, 561, 36), 0, dict(DARK, up=(120, 66, 54), low=(140, 82, 66), shade=(98, 66, 52), teeth=(204, 194, 184)), .47, .62, .80, .22, .85, .9, .8)
MIA1 = M("mia", 255, 563.5, 13.5, 8.5, -31, [(239.5, 571.5), (243, 564), (249, 558), (257, 554), (264.5, 553.5), (265, 558), (262.5, 567), (261, 575), (258, 580), (250, 581), (247, 577), (243, 574.5)], (247, 597, 21), 6, dict(DARK, up=(150, 78, 66), low=(166, 92, 78), shade=(140, 94, 76), teeth=(210, 202, 194)), .34, .85, .85, .24, .95, .95, .3)
MIA3 = M("mia", 257, 414, 16, 11, -4, [(238.5, 417.5), (243, 411), (250, 407.5), (260, 407), (268.5, 409.5), (269.5, 414), (265, 421), (262, 427), (257, 431), (250, 431.5), (245, 428), (240.5, 422)], (250, 441, 22), 8, dict(DARK, up=(172, 92, 78), low=(180, 98, 84), shade=(156, 104, 84), teeth=(222, 214, 206)), .40, .85, .85, .24, .95, .95, .3)
BATA = M("bata", 350.2, 605, 7.4, 7.4, 3, [(342, 606), (343, 602.5), (347, 600.3), (352, 600.5), (357, 603.5), (359, 607), (357, 609.5), (350, 610.5), (344, 609)], (351, 622, 17), 5, dict(DARK, up=(146, 86, 64), low=(156, 92, 70), shade=(140, 86, 62), teeth=(224, 216, 208)), .21, .42, .42, .22, 1., .9, -.6)
RIGS = dict(f0=[BIN], f1=[ELI, MIA1], f2=[lambda s: s.rig.append((ELIAS_F2(), "elias"))], f3=[MIA3], f4=[BATA])
for n in mialids.E: RIGS[n] = list(RIGS.get(n, COMMON.get(n, [])))+[mialids.give(n)]
e.talk = lambda im, *a, **k: im; e.jawopen = lambda im, g: im; _fr = Scene.frame       # the old stretched mouths are off
import perform
_gl = e.glow
def gl4(im, x, y, *a):
    if (x, y) == (222, 465): perform.COIN[:] = [a]; return im
    return _gl(im, x, y, *a)
e.glow = gl4
def fr4(s, t, cam, body=(), *a, **k):
    n = getattr(s, "name", 0)
    if n == "f1" and 56 <= t < 57.2:                  # the brake throws the whole jeep; the heads go forward on their own
        j = np.exp(-max(0, t-56.15)*4.5)*(t >= 56.15); cam = (cam[0]+6*np.sin(t*38)*j, cam[1]-20*j, cam[2]-14*j, cam[3]+1.*np.sin(t*31)*j)
    if a: k["blink"], a = a[0], a[1:]
    if n == "c4a" and t > 33.4: k["blink"] = [min(float(b), .2) if t < 34.95 else b for b in k["blink"]]
    body = perform.calm(n, t, body); look, act = perform.act(s, t, CUR[0], LOUD); k["blink"], late = mialids.use(s, k.get("blink", ()), k.get("post")); k["blink"] = [max(float(b), x) for b, x in zip(k["blink"], perform.lids(n, t, len(k["blink"])))]
    f0 = k["post"] = lambda im, t: perform.coin(_gl, act(late(look(im), t) if late else look(im)), t); return _fr(s, t, cam, body, *a, **k)
Scene.frame = fr4
c = e.CUT; f = lambda a, b: (round(c[a]*30), round(c[b]*30))
run(e, st, [f("hook", "fog"), f("deny", "road"), f("memo", "flash"), f("know", "end")], RIGS)
