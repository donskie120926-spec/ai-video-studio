"""Episode 3, version 7: real acting, and no soft pulls left in the picture (they looked like a magnifying glass).
python3 episode3_v7.py cuts NAME... | still NAME X Y W T... | chunks | chunk J | join NAME"""
import sys; CMD, sys.argv[1:] = sys.argv[1:], ["none"]
import os, subprocess, cv2, numpy as np
import episode3 as e, story as st, talk, perform3 as p3, perform as p4
import episode3_v2 as v2
from engine import Scene, K, poly
F32 = np.float32; T = os.environ.get("OUT3", "/tmp/claude-0/s/336841729364/scratchpad/ep3x"); os.makedirs(T, exist_ok=True); base = Scene.frame; SIDE = p3.p2.SIDE
def lid(s, im, q, b):                      # an eye cut by the edge of the picture gets a mirrored margin first
    if q[0]+q[2]*1.8 < 720: s.paintlid(im, q, b); return
    y0, y1, x0 = int((q[1]-60)*K), int((q[1]+60)*K), int((q[0]-60)*K); pad = lambda a: np.ascontiguousarray(cv2.copyMakeBorder(a, 0, 0, 0, 120, cv2.BORDER_REFLECT)); w = pad(im); o = s.im
    if (q[0], q[1]) not in getattr(s, "tone", {}): s.im = pad(o)
    s.paintlid(w, q, b); s.im = o; im[y0:y1, x0:] = w[y0:y1, x0:im.shape[1]]
def frame(s, t, cam, body=(), blink=(), mouth=1., **k):
    i = talk.CUR[0]; s.name = {"A": "c1a"}.get(s.name, s.name); n = s.name; s.side, s.brows, s.mouth = [], None, None; post = k.pop("post", None)
    if hasattr(s, "run"): s.src0 = s.run.src
    if n == "d3" and not hasattr(s, "hood"): s.hood = 1; s.glass = s.glass*(1-poly(s.im.shape[:2], [(560, 560), (600, 546), (640, 544), (682, 572), (694, 586), (694, 660), (560, 660)], 1.2))[..., None]      # no rain on her hood
    if n == "e3" and not hasattr(s, "two"): s.two = 1; s.rig.extend([(p3.NAN_E3(), "nanay"), (p3.MIA_E3(), "mia")]); s.lids = [(0, p3.LID_E3(s))]+list(s.lids)
    look, act = p4.act(s, t, i, talk.LOUD)
    if n in SIDE and not hasattr(s, "sd"): w, f = SIDE[n]; s.sd = (w, f())
    if n == "c4a" and t > 21.8: blink = [min(float(b), .2) for b in blink]      # she looks down, she is not sleepy
    def p(im, t):
        im = look(im)
        for j, (q, b) in enumerate(zip(s.eyes, blink)):
            own = [l for k, l in getattr(s, "lids", ()) or () if k == j]
            if b > .03:
                for l in own: l(im, float(b))
                if not own: lid(s, im, q, float(b))
        if post: im = post(im, t)
        if hasattr(s, "sd"): im = s.sd[1](im, talk.TR[s.sd[0]][i])
        return act(im)
    return base(s, t, cam, [(0., 0.)]*len(s.wts), blink=(), mouth=1., post=p, **k)
Scene.frame = frame
def draw(i): talk.CUR[0] = i; return e.shot(i/30, i)
C = sorted({round(v*30) for v in e.CUT.values()}); CH = [(a, min(a+45, y)) for x, y in zip(C, C[1:]) for a in range(x, y, 45)]
if __name__ == "__main__":
    c = CMD[0]
    if c == "chunks": print(*range(len(CH)))
    if c == "cuts":
        o = []
        for n in CMD[1:]:
            s = e.scene(n); im = s.im.copy(); m = np.zeros(im.shape[:2], F32)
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
        open(f"{T}/l", "w").write("".join(f"file '{T}/n{j:02d}.mp4'\n" for j in range(len(CH)))); O = f"{e.H}/../out"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{T}/l", "-i", f"{O}/episode3_v6.mp4", "-map", "0:v", "-map", "1:a", "-r", "30", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", "-t", "60", "-movflags", "+faststart", f"{O}/{CMD[1]}.mp4"], check=True)
