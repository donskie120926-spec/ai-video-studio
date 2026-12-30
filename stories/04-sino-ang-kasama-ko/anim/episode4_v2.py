"""Episode 4, version 2: version 1 with real mouth shapes, natural blinks, and the characters act (perform.py) (see talk.py for the commands)."""
import episode4 as e, story as st
from talk import *
import mialids
from rigs4 import RIGS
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
