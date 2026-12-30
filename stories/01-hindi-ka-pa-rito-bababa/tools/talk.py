"""Gives finished episodes real mouths: draws again only the shots with a face, joins them with the finished blocks and the old sound.
from talk import *; run(module, story, RANGES, RIGS, finished blocks folder, old film)      still T... | faces RANGE | chunk K | chunks | join NAME"""
import os, sys, subprocess, numpy as np, cv2
import engine; from engine import Scene, K, wob
import mouth as mo
F32 = np.float32; DARK = dict(line=(40, 20, 22), dark=(46, 20, 24), tongue=(112, 50, 50)); CUR = [0]; TR = {}; LOUD = {}
def M(who, *a, **k): return lambda s: s.rig.append((mo.Mouth(s, *a, **k), who))                     # drawn mouth (face seen from the front)
def P(who, m, lo, hi): return lambda s: s.side.append((m, who, lo, hi))                             # painted mouth that parts and closes (face in profile)
def BROWS(who, *b):                                                                                  # brows and head lift on strong words
    def f(s): s.brows = who; y, x = np.mgrid[0:s.H:4, 0:s.W:4].astype(F32)/K; s.nb = len(s.wts); s.wts += [np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2)**1.5) for cx, cy, rx, ry in b]
    return f
MIA_CLOSE = [M("mia", 387, 544, 28, 62, 3, [(349, 536), (354, 524), (366, 518.5), (378, 520.5), (400, 517), (425, 522), (446, 535), (459, 551), (456, 562), (442, 576), (430, 592), (414, 598), (388, 597), (372, 588), (360, 572), (350, 556)], (408, 631, 105), 20,
    dict(up=(116, 66, 60), low=(128, 72, 66), shade=(96, 66, 58), line=(40, 20, 22), dark=(48, 20, 24), tongue=(112, 50, 50), teeth=(172, 163, 158))), BROWS("mia", (304, 339, 44, 24), (478, 331, 66, 24), (400, 470, 170, 230))]
TATAY_TURN = [M("tatay", 288, 563.6, 43, 20, 1, [(242, 566), (246, 561), (258, 558.6), (270, 555), (283, 552.6), (300, 554), (309, 560), (311.5, 566), (305, 573), (302, 580), (300, 590), (285, 593), (266, 592), (257, 582), (249, 573)], (284, 628, 56), 7, dict(DARK, up=(104, 58, 44), low=(136, 82, 62), shade=(98, 62, 46), teeth=(204, 192, 180)), .70, .80, .80, .12, .58, .75, 3)]
COMMON = dict(c4a=MIA_CLOSE, c5b=TATAY_TURN, c3a=[P("mia", (251, 604, 13, -12, 1.6, 3.2, 40), .12, 3.3)], c6a=[P("tatay", (224, 409, 21, 20, 3.5, 6, 38), .15, 1.25)], c4c=[P("mia", (318, 691, 21, -14, 3, 6, 60), .15, 2.0)])
def run(m, st, ranges, rigs, view=(0, 300, 1080)):
    T = st.TMP if False else m.TMP; R = {**COMMON, **rigs}; words = [w for g, _ in st.CAPS for w in g]; who = lambda t: next((v[4] for v in st.VO[::-1] if t >= v[3]-.05), "mia")
    for p in {v[4] for v in st.VO}|{"mia", "tatay"}:
        TR[p] = mo.track([w for w in words if who(w[1]) == p], st.openness(p), st.N); g = np.exp(-(np.arange(-9, 10)/3.2)**2/2); LOUD[p] = np.convolve(st.openness(p), g/g.sum(), 'same')
    def wrap(f):
        def g(n):
            s = f(n)
            if hasattr(s, 'rig'): return s
            s.rig, s.side, s.brows, s.name = [], [], None, n
            for x in R.get(n, ()): x(s)
            return s
        return g
    for q in {id(x): x for x in [m, st]+[z for q, z in sys.modules.items() if q.startswith('episode')]}.values():
        for nm in [z for z in vars(q) if z == "mk" or (z.startswith("mk") and z[2:].isdigit())]:
            if not getattr(getattr(q, nm), "_t", 0): g = wrap(getattr(q, nm)); g._t = 1; setattr(q, nm, g)
    fr, lp = Scene.frame, Scene.lips
    def lips(s, mx, my, e, o):
        if e[0] != "multi": return lp(s, mx, my, e, o)
        for a, w, lo, hi in s.side: lp(s, mx, my, a, lo+hi*TR[w][CUR[0]][0]/48)
    def frame(s, t, cam, body=(), *a, **k):
        i = CUR[0]
        if getattr(s, "rig", None):
            s.mouth = None; post = k.get("post")
            def p2(im, t):
                for q, w in s.rig: q(im, TR[w][i])
                return post(im, t) if post else im
            k["post"] = p2
        if getattr(s, "side", None): s.mouth = ("multi",); k["mouth"] = 0.
        if getattr(s, "brows", None): c = float(LOUD[s.brows][i]); assert len(body) == s.nb; body = list(body)+[(1.2*c, -4*c+.8*wob(t, 61)), (-1.2*c, -3.6*c+.8*wob(t, 62)), (2*wob(t, 63, .7), 4.5*c)]
        return fr(s, t, cam, body, *a, **k)
    Scene.lips, Scene.frame = lips, frame
    def draw(i): CUR[0] = i; return m.shot(i/30, i)
    ch = [(x, min(x+45, b)) for a, b in ranges for x in range(a, b, 45)]; c = sys.argv[1]; enc = lambda f: subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "15", "-preset", "veryfast", "-threads", "1", "-pix_fmt", "yuv420p", f], stdin=subprocess.PIPE)
    if c == "still":                      # still NAME X Y W T T T ...
        x, y, w = map(int, sys.argv[3:6]); cv2.imwrite(f"{T}/{sys.argv[2]}.png", np.hstack([cv2.resize(np.asarray(draw(round(float(t)*30)))[y:y+w, x:x+w, ::-1], (320, 320), interpolation=cv2.INTER_AREA) for t in sys.argv[6:]]))
    if c == "chunks": print(*range(len(ch)))
    if c == "chunk":                      # chunk J M : every M-th chunk from J
        for k in range(int(sys.argv[2]), len(ch), int(sys.argv[3])):
            p = enc(f"{T}/n{k:02d}.mp4")
            for i in range(*ch[k]): p.stdin.write(np.asarray(draw(i)).tobytes())
            p.stdin.close(); assert p.wait() == 0
    if c == "join":                       # join OLD NEW
        O = os.path.join(os.path.dirname(os.path.abspath(m.__file__)), "../out"); open(f"{T}/lo", "w").write("".join(f"file '{T}/p{b:03d}.mp4'\n" for b in range(30))); open(f"{T}/ln", "w").write("".join(f"file '{T}/n{k:02d}.mp4'\n" for k in range(len(ch))))
        seq, at, nw = [], 0, 0
        for a, b in list(ranges)+[(1800, 1800)]:
            if a > at: seq.append((0, at, a))
            if b > a: seq.append((1, nw, nw+b-a)); nw += b-a
            at = b
        cnt = [sum(q[0] == v for q in seq) for v in (0, 1)]; f = [f"[{v}:v]split={cnt[v]}"+"".join(f"[i{v}_{j}]" for j in range(cnt[v])) for v in (0, 1)]; u = [0, 0]
        for z, (v, a, b) in enumerate(seq): f.append(f"[i{v}_{u[v]}]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[x{z}]"); u[v] += 1
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{T}/lo", "-f", "concat", "-safe", "0", "-i", f"{T}/ln", "-i", f"{O}/{sys.argv[2]}.mp4", "-filter_complex", ";".join(f)+";"+"".join(f"[x{z}]" for z in range(len(seq)))+f"concat=n={len(seq)}:v=1[v]", "-map", "[v]", "-map", "2:a", "-r", "30", "-c:v", "libx264", "-crf", "21", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", "-t", "60", "-movflags", "+faststart", f"{O}/{sys.argv[3]}.mp4"], check=True)
