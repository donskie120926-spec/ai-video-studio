"""Episode 2, version 5: version 2 with real mouth shapes, solid wheel and natural blinks (see talk.py for the commands)."""
import episode2 as e, story as st
from talk import *
from sideface import NANAY_D3, MIA_D3
RIGS = dict(d1=[M("mia", 447.5, 444.3, 7.5, 20, 12, [(440.3, 440.4), (445, 439.6), (452, 439.8), (460, 442.6), (469, 446.6), (468, 452), (464, 457), (456, 458.5), (449.5, 456), (446, 450), (443.5, 445.5)], (463, 468, 25), 3, dict(DARK, up=(116, 66, 58), low=(142, 84, 74), shade=(122, 80, 66), teeth=(196, 186, 178)), .31, .9, .9, .22, .95, .9, 1)],
    d3=[lambda s: s.rig.extend([(NANAY_D3(), "nanay"), (MIA_D3(), "mia")])])
import runlayers
def solid(s):                          # outside the jeep Mia is a cut-out that moves as one body: nothing is stretched like a lens any more
    s.run = runlayers.Run(s.im); s.mouth = None; s.wts = [a*q for a, q in zip(s.wts, (0, 0, .5, 0))]
RIGS["d2"] = [solid]; e.noteeth = lambda im, a: im; _fr = Scene.frame
def fr2(s, t, cam, *a, **k):
    if hasattr(s, "run"):
        o = TR["mia"][CUR[0]][0]/32; rr = 1-e.sm(6.7, 7.5, t); s.im = s.plate = s.run(min(.92, .36+.03*np.sin(t*4.2)+.56*o), .55*np.sin(t*8.5)*rr+.16*np.sin(t*1.9)+.25*o, 1.6*abs(np.sin(t*8.5))*rr).astype(F32); s.mouth = None
    if getattr(s, "name", 0) == "d5": a = ([(.35*a[0][0][0], 0), (0, 0), (0, 0)], *a[1:])
    a = list(a); b = a[1] if len(a) > 1 else k.get("blink", ()); b, k["post"] = mialids.use(s, b, k.get("post"))
    if len(a) > 1: a[1] = b
    elif b: k["blink"] = b
    return _fr(s, t, cam, *a, **k)
Scene.frame = fr2
import wheel, mialids; WH = []
for n in mialids.E: RIGS[n] = list(RIGS.get(n, COMMON.get(n, [])))+[mialids.give(n)]
def steer(im, a):                      # the wheel and its towel turn as one solid piece
    if not WH: WH.append(wheel.Wheel(e.scene("d5").im))
    return WH[0](im, .7*a)
e.steer = steer
_op = e.op; e.op = lambda w, i: TR["mia"][i][0]/48*1.0 if w == "mia" and e.CUT["run"] <= i/30 < e.CUT["mir"] else _op(w, i)     # the shout in profile follows the syllables
c = e.CUT; f = lambda a, b: (round(c[a]*30), round(c[b]*30))
run(e, st, [f("hook", "fog"), f("run", "mir"), f("seat", "wheelman"), f("ask", "stop"), f("glass", "memo"), f("turn", "door"), f("hold", "empty"), f("empty", "end")], RIGS)
