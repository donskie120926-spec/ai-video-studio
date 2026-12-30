"""Episode 3, version 2: version 1 with real mouth shapes (see talk.py for the commands)."""
import episode3 as e, story as st
from talk import *
from sideface import NANAY_D3, MIA_D3
MIA_E1 = M("mia", 279, 581.5, 16.5, 9, -31, [(260, 592), (262, 585), (268, 577), (276, 573), (284, 571), (288, 570.5), (288.6, 574.5), (285.6, 586), (282.5, 597), (279, 602), (272, 603), (267, 599)], (268, 616, 26), 7, dict(DARK, up=(140, 72, 62), low=(156, 88, 76), shade=(138, 98, 80), teeth=(206, 198, 190)), .40, .85, .85, .24, .95, .95, .3)
NAN_E1 = M("nanay", 525, 559, 28, 25, 0, [(493, 558), (507, 553), (520, 552), (536, 551.5), (552, 556.5), (552, 561.5), (541, 569), (535, 577), (513, 577), (508, 569), (495, 563)], (523, 595, 42), 0, dict(DARK, up=(130, 66, 54), low=(150, 84, 66), shade=(118, 78, 62), teeth=(204, 194, 184)), .56, .84, .84, .22, .85, .9, .8)
BIN = M("binata", 371, 424, 21, 43, -10.6, [(346, 421), (351, 429), (357, 433), (361, 441), (371, 447), (383, 446), (393, 440), (398, 432), (407, 425), (418, 416), (418, 408), (409, 409), (400, 413.5), (378, 414), (357, 417)], (378, 476, 52), 0, dict(DARK, up=(124, 70, 56), low=(136, 82, 68), shade=(102, 72, 54), teeth=(206, 196, 186)), .62, .66, .82, .22, .85, .9, -2.2)
RIGS = dict(e1=[MIA_E1, NAN_E1], e4=[BIN], e3=[P("nanay", (308.5, 519, 12, -39, 3, 3.2, 26), .15, 3.6), P("mia", (409, 436, 9, 2, 2.6, 2.6, 22), .2, 3.2)],
    d3=[lambda s: s.rig.extend([(NANAY_D3(), "nanay"), (MIA_D3(), "mia")])])
e.talk = lambda im, *a, **k: im; _fr = Scene.frame                                    # the old stretched mouths are off
import mialids
for n in mialids.E: RIGS[n] = list(RIGS.get(n, COMMON.get(n, [])))+[mialids.give(n)]
def fr3(s, t, cam, body=(), *a, **k):
    if getattr(s, "name", 0) == "d3":                 # the jolt shakes the whole jeep, faces are not pulled like a lens
        j = np.exp(-(t-3.2)*4)+.7*np.exp(-abs(t-4.6)*7); cam = (cam[0]+13*np.sin(t*7)*j, cam[1]-9*j, cam[2], cam[3]+1.1*np.sin(t*7+.6)*j); body = [(.18*x, .18*y) for x, y in body]
    if getattr(s, "name", 0) == "d5": body = [(.35*body[0][0], 0), (0, 0), (0, 0)]
    if getattr(s, "name", 0) == "c4a": body = [(x, min(y, 4.)) for x, y in body]
    if a: k['blink'], a = a[0], a[1:]
    if getattr(s, 'name', 0) == 'c4a' and t > 21.8: k['blink'] = [min(float(b), .2) for b in k['blink']]       # she looks down, she is not sleepy
    k['blink'], k['post'] = mialids.use(s, k.get('blink', ()), k.get('post'))
    return _fr(s, t, cam, body, *a, **k)
Scene.frame = fr3
import wheel; WH = []
def steer(im, a):                      # the wheel and its towel turn as one solid piece, seat and dashboard stay still
    if not WH: WH.append(wheel.Wheel(e.scene("d5").im))
    return WH[0](im, .62*a)
e.steer = steer
c = e.CUT; f = lambda a, b: (round(c[a]*30), round(c[b]*30))
run(e, st, [f("hook", "jolt"), f("jolt", "towel"), f("towel", "drive"), f("drive", "shed"), f("fade", "coin"), f("turn", "moto"), f("binata", "end")], RIGS)
