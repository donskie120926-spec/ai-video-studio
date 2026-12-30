"""Episode 2, version 3: version 2 with real mouth shapes (see talk.py for the commands)."""
import episode2 as e, story as st
from talk import *
RIGS = dict(d1=[M("mia", 447.5, 444.3, 7.5, 20, 12, [(440.3, 440.4), (445, 439.6), (452, 439.8), (460, 442.6), (469, 446.6), (468, 452), (464, 457), (456, 458.5), (449.5, 456), (446, 450), (443.5, 445.5)], (463, 468, 25), 3, dict(DARK, up=(116, 66, 58), low=(142, 84, 74), shade=(122, 80, 66), teeth=(196, 186, 178)), .31, .9, .9, .22, .95, .9, 1)],
    d3=[P("nanay", (295, 521, 16, -4, 2, 2.2, 34), .15, 5.0), P("mia", (409, 526, 13, 4, 6, 6, 30), .12, 2.2)])
_op = e.op; e.op = lambda w, i: TR["mia"][i][0]/48*1.0 if w == "mia" and e.CUT["run"] <= i/30 < e.CUT["mir"] else _op(w, i)     # the shout in profile follows the syllables
c = e.CUT; f = lambda a, b: (round(c[a]*30), round(c[b]*30))
run(e, st, [f("hook", "fog"), f("run", "mir"), f("seat", "wheelman"), f("ask", "stop"), f("glass", "memo"), f("turn", "door"), f("hold", "empty")], RIGS)
