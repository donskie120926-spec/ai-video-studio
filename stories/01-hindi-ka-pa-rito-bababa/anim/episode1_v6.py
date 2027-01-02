"""Episode 1, version 6: real acting, and no soft pulls left in the picture (they looked like a magnifying glass).
python3 episode1_v6.py cuts NAME... | still NAME X Y W T... (film time, output pixels) | chunks | chunk J | join NAME"""
import sys; CMD, sys.argv[1:] = sys.argv[1:], ["none"]
import os, subprocess, cv2, numpy as np
import episode1_v3 as e1, story as st, perform1, perform as p4
from engine import Scene, K
from plastic import Sheet
PLASTIC = dict(c1b=lambda s: [Sheet(s, [(274, 270), (300, 254), (340, 236), (393, 207), (421, 195), (470, 167), (540, 136), (600, 108), (636, 95), (680, 97), (720, 103)], [(274, 445), (720, 520)], 13)])
F32 = np.float32; OFF = e1.OFF; T = os.environ.get("OUT1", "/tmp/claude-0/s/336841729364/scratchpad/ep1"); os.makedirs(T, exist_ok=True)
LOUD = {p: st.openness(p) for p in ("mia", "tatay", "lola")}; base = e1._frame; paint = Scene.paintlid
_init = Scene.__init__
def init(s, name, *a, **k): s.name = name; _init(s, name, *a, **k)
Scene.__init__ = init
def lines(s, im, t):                       # the little marks around the fist are seen only when it hits
    if not hasattr(s, "marks"):
        x0, y0, x1, y1 = [int(v*K) for v in (185, 312, 292, 356)]; p = s.im[y0:y1, x0:x1].astype(np.uint8); g = p.max(2).astype(int); m = ((g-cv2.medianBlur(p, 31).max(2).astype(int)) > 14).astype(np.uint8)
        cv2.fillPoly(m, [np.round(np.array([(208, 372), (208, 341), (218, 334), (241, 333), (250, 346), (250, 372)])*K-[x0, y0]).astype(np.int32)], 0); m = cv2.dilate(m, np.ones((7, 7))); s.marks = (y0, y1, x0, x1, cv2.inpaint(p, m, 7, cv2.INPAINT_TELEA).astype(F32), cv2.GaussianBlur(m.astype(F32), (0, 0), 1.2)[..., None])
    y0, y1, x0, x1, q, m = s.marks; h = max(np.clip((t-a+.05)/.04, 0, 1)*np.clip((a+.24-t)/.12, 0, 1) for a in perform1.HITS); m = m*F32(1-h); im[y0:y1, x0:x1] = im[y0:y1, x0:x1]*(1-m)+q*m; return im
def lid(s, im, e, b):                      # an eye cut by the edge of the picture gets a mirrored margin first
    if e[0]+e[2]*1.8 < 720: s.paintlid(im, e, b); return
    y0, y1, x0 = int((e[1]-60)*K), int((e[1]+60)*K), int((e[0]-60)*K); pad = lambda a: np.ascontiguousarray(cv2.copyMakeBorder(a, 0, 0, 0, 120, cv2.BORDER_REFLECT)); q = pad(im); o = s.im
    if (e[0], e[1]) not in getattr(s, "tone", {}): s.im = pad(o)
    s.paintlid(q, e, b); s.im = o; im[y0:y1, x0:] = q[y0:y1, x0:im.shape[1]]
def frame(s, t, cam, body=(), blink=(), mouth=1., **k):
    n, i, post = s.name, e1.CUR[0], k.pop("post", None); s.mouth = None; look, act = p4.act(s, t, i, LOUD)
    if n in perform1.SIDE and not hasattr(s, "sd"): w, f = perform1.SIDE[n]; s.sd = (w, f())
    if not hasattr(s, 'sheets'): s.sheets = PLASTIC[n](s) if n in PLASTIC else []
    def p(im, t):
        for q in s.sheets: im = q(im, t)
        im = look(im)
        for e, b in zip(s.eyes, blink):
            if b > .03: lid(s, im, e, float(b))
        if n == "c3b": im = lines(s, im, t)
        if post: im = post(im, t)
        if hasattr(s, "sd"): im = s.sd[1](im, e1.CUR[1][s.sd[0]][i])
        return act(im)
    return base(s, t, cam, (), (), 1., post=p, **k)
e1._frame = frame
def draw(f):                               # f = film frame
    if 93 <= f < 1608: return e1.draw("c4a" if 846 <= f+OFF < 1017 else "story", f+OFF)
    if "episode1" not in sys.modules:
        e1.draw("hook", 0); import episode1 as e; e.widen = lambda *a: None; Scene.lid = e._lid; LOUD.update(mia=e.HOP if f < 93 else e.HOP*0, tatay=e.HOP*0)
    return e1.draw("hook", f)
CH = [(a, min(a+45, y)) for x, y in ((0, 93), (93, 1608), (1608, 1800)) for a in range(x, y, 45)]
if __name__ == "__main__":
    c = CMD[0]
    if c == "chunks": print(*range(len(CH)))
    if c == "cuts":
        o = []
        for n in CMD[1:]:
            s = st.mk(dict(c1b="B", c1a="A").get(n, n)); im = s.im.copy(); m = np.zeros(im.shape[:2], F32)
            for q in p4.PARTS(s, n).values(): x0, y0, x1, y1 = q.b; m[y0:y1, x0:x1] = np.maximum(m[y0:y1, x0:x1], q.a*(.3+.7*q.w)*(1-q.fr[..., 0]))
            o.append(cv2.resize(np.clip(im*(.25+.75*m[..., None])+np.array([140, 0, 140])*(1-m[..., None]), 0, 255).astype(np.uint8)[:2200], (560, 802), interpolation=cv2.INTER_AREA))
        cv2.imwrite(f"{T}/cuts_{CMD[1]}.png", np.hstack(o))
    if c == "still":
        X, Y, W = map(int, CMD[2:5]); o = [cv2.resize(np.asarray(draw(round(float(x)*30)))[Y:Y+W, X:X+W, ::-1], (400, 400), interpolation=cv2.INTER_AREA) for x in CMD[5:]]; cv2.imwrite(f"{T}/{CMD[1]}.png", np.hstack(o))
    if c == "chunk":
        j = int(CMD[1]); a, b = CH[j]; p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "15", "-preset", "veryfast", "-threads", "1", "-pix_fmt", "yuv420p", f"{T}/n{j:02d}.mp4"], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(np.asarray(draw(f)).tobytes())
        p.stdin.close(); assert p.wait() == 0
    if c == "join":
        open(f"{T}/l", "w").write("".join(f"file '{T}/n{j:02d}.mp4'\n" for j in range(len(CH)))); O = f"{e1.H}/../out"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{T}/l", "-i", f"{O}/episode1_v5.mp4", "-map", "0:v", "-map", "1:a", "-r", "30", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", "-t", "60", "-movflags", "+faststart", f"{O}/{CMD[1]}.mp4"], check=True)
