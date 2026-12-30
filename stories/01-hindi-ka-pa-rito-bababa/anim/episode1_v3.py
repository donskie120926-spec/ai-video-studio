"""Episode 1, version 5: version 2 with real mouth shapes and natural blinks. Only the shots where a mouth is seen are drawn again.
python3 episode1_v3.py still T... (film time) | seg K | join NAME     (story.py parts and episode1.py e1-e3 must be there)"""
import os, sys, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); C = sys.argv[1]
SEGS = [("hook", 0, 93), ("b2", 219, 360), ("c3a", 570, 693), ("c3b", 729, 846), ("c4a", 846, 1017), ("c4c", 1122, 1230), ("c5b", 1338, 1482), ("c6a", 1482, 1620), ("c6b", 1620, 1698)]   # frames of episode1.py (hook) or story.py
import story as st
from engine import Scene, K
import mouth as mo, mialids
OFF = 126; SW = [(w, a, b) for g, e in st.CAPS for w, a, b in g]; who = lambda t: next((v[4] for v in st.VO[::-1] if t >= v[3]-.05), "mia")
TR = {p: mo.track([w for w in SW if who(w[1]) == p], st.openness(p), st.N) for p in ("mia", "tatay")}
CUR = [0, TR]                                  # frame number and mouth tracks in use
sys.path.insert(0, f"{H}/../../mouth_test"); import test as tt
DARK = dict(line=(40, 20, 22), dark=(46, 20, 24), tongue=(112, 50, 50))
def rig(n, s):
    if n in ("B", "hook"):
        s.rig = [(mo.Mouth(s, 266.5, 505.6, 12.5, 19, -17, [(252, 512.5), (252.5, 506), (257, 498), (264, 493.4), (273, 492), (281, 494.5), (287.5, 500), (287.5, 504), (283, 511), (281, 519), (271, 521.5), (263, 520.5), (255, 515)], (268, 533.5, 30), 8.5, dict(DARK, up=(122, 66, 62), low=(136, 76, 70), shade=(104, 72, 64), teeth=(182, 172, 168)), .355, amp=.88), "mia")]
        s.still = n == "B"                         # Mia is cut by the frame here: no blink
        if n == "B": s.rig.append((mo.Mouth(s, 668, 500.2, 32, 28, 5, [(630, 494), (645, 494), (660, 494.6), (672, 496.5), (690, 498.5), (700, 501), (700, 505), (690, 508), (684, 516), (668, 518), (648, 516), (643, 507), (636, 500)], (668, 538, 48), 0, dict(DARK, up=(92, 54, 48), low=(112, 68, 60), shade=(74, 52, 46), teeth=(160, 150, 144)), .70, .62, .68, .10, .50, .6, 4), "tatay"))
    if n == "c3b": s.rig = [(mo.Mouth(s, 296.5, 467.2, 7, 12, 6, [(287.5, 467), (289.5, 463.4), (296, 461), (303, 461.5), (309, 466), (310.5, 471), (307, 476), (298, 478.6), (292, 476), (288.5, 471)], (300, 481.5, 20), 9, dict(DARK, up=(128, 70, 64), low=(138, 78, 70), shade=(112, 72, 62), teeth=(196, 186, 180)), .215, .62, .66, .22, 1.25), "mia")]
    if n == "c5b": s.rig = [(mo.Mouth(s, 288, 563.6, 43, 20, 1, [(242, 566), (246, 561), (258, 558.6), (270, 555), (283, 552.6), (300, 554), (309, 560), (311.5, 566), (305, 573), (302, 580), (300, 590), (285, 593), (266, 592), (257, 582), (249, 573)], (284, 628, 56), 7, dict(DARK, up=(104, 58, 44), low=(136, 82, 62), shade=(98, 62, 46), teeth=(204, 192, 180)), .70, .80, .80, .12, .58, .75, 3), "tatay")]
    if n in ("c3a", "c6a"): s.side = {"c3a": ("mia", .12, 3.3), "c6a": ("tatay", .15, 1.25)}[n]
    if n in mialids.E: mialids.give(n)(s)
    return s
_mk = st.mk; st.mk = tt.mk = lambda n: rig(n, _mk(n)); _frame = Scene.frame
def frame(s, t, *a, **k):
    if hasattr(s, "rig"):
        s.mouth = None; post = k.get("post")
        def p2(im, t):
            for m, w in s.rig: m(im, CUR[1][w][CUR[0]])
            return post(im, t) if post else im
        k["post"] = p2
    if hasattr(s, "side"): w, lo, hi = s.side; k["mouth"] = lo+hi*CUR[1][w][CUR[0]][0]/48        # profile: the painted lips part and close with the syllables
    if getattr(s, 'still', 0): a = list(a); a[2] = [0, 0, *a[2][2:]]
    if getattr(s, 'lids', None):
        a = list(a); b, k['post'] = mialids.use(s, a[2] if len(a) > 2 else k.get('blink', ()), k.get('post'))
        if len(a) > 2: a[2] = b
        else: k['blink'] = b
    return _frame(s, t, *a, **k)
Scene.frame = frame
def draw(seg, i):
    CUR[0] = i
    if seg == "hook":
        if "episode1" not in sys.modules:
            import episode1 as e; e.SC["B"] = rig("hook", e.sc("B")); hw = [(w, a, b) for g, _ in st.CAPS for w, a, b in g]; CUR[1] = dict(mia=mo.track(hw, e.HOP, st.N), tatay=np.zeros((st.N, 5)))
        return sys.modules["episode1"].shot2(i/30, i)
    return tt.shot_new(i/30, i) if seg == "c4a" else st.shot(i/30, i)
if __name__ == "__main__":
    if C == "still":
        o = []
        for x in sys.argv[2:]:
            t = float(x); i = round(t*30); i = i if i < 93 else i+OFF; o.append(np.asarray(draw(next(n for n, a, b in SEGS if (a <= i < b) and (n == "hook") == (t < 3.1)), i).resize((432, 768)))[..., ::-1]); print(t, CUR[1]["mia"][i].round(1), CUR[1]["tatay"][i].round(1))
        import cv2; cv2.imwrite(f"{st.TMP}/v3.png" if len(sys.argv) < 4 or float(sys.argv[2]) > 3 else f"{st.TMP}/v3h.png", np.hstack(o))
    if C == "crop":                            # crop NAME X Y W T... (film time)
        import cv2; X, Y, W = map(int, sys.argv[3:6]); o = []
        for x in sys.argv[6:]: i = round(float(x)*30)+OFF; o.append(cv2.resize(np.asarray(draw(next(n for n, a, b in SEGS[1:] if a <= i < b), i))[Y:Y+W, X:X+W, ::-1], (320, 320), interpolation=cv2.INTER_AREA))
        cv2.imwrite(f"{st.TMP}/{sys.argv[2]}.png", np.hstack(o))
    if C == "faces":                           # close look at one shot: closed, half and widest mouth
        import cv2; n, a, b = SEGS[int(sys.argv[2])]; draw(n, a); w = {"hook": "mia", "b2": "tatay", "c3a": "mia", "c3b": "mia", "c5b": "tatay", "c6a": "tatay"}[n]; q = CUR[1][w][a:b]; v = np.where(q[:, 0] > 1)[0]; z = v[np.argsort(q[v, 0])]; rd = v[np.argmax(q[v, 2]*(q[v, 0] > 6))]
        X, Y, W = dict(hook=(150, 560, 420), b2=(560, 780, 500), c3a=(100, 640, 560), c3b=(300, 560, 260), c5b=(120, 700, 520), c6a=(120, 420, 420))[n]; o = []
        for i in [a+z[0], a+z[len(z)//2], a+z[-1], a+rd]: o.append(cv2.resize(np.asarray(draw(n, i))[Y:Y+W, X:X+W, ::-1], (480, 480), interpolation=cv2.INTER_CUBIC))
        cv2.imwrite(f"{st.TMP}/f_{n}.png", np.hstack(o))
    if C == "seg":
        n, a, b = SEGS[int(sys.argv[2])]; p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "15", "-preset", "veryfast", "-threads", "1", "-pix_fmt", "yuv420p", f"{st.TMP}/v3_{n}.mp4"], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(np.asarray(draw(n, i)).tobytes())
        p.stdin.close(); assert p.wait() == 0
    if C == "join":
        T = st.TMP; ps = sorted(x for x in os.listdir(T) if x.startswith("p") and x.endswith(".mp4")); assert len(ps) == 30; open(f"{T}/l", "w").write("".join(f"file '{T}/{p}'\n" for p in ps))
        inp = ["-f", "concat", "-safe", "0", "-i", f"{T}/l"]; f = []; lab = []; j = 1; keep = []; at = 219
        for n, a, b in SEGS[1:]:
            if a > at: keep.append((at, a))
            at = b
        keep.append((at, 1734)); f.append(f"[0:v]split={len(keep)}"+"".join(f"[k{q}]" for q in range(len(keep)))); order = [("k", q, a) for q, (a, _) in enumerate(keep)]+[("s", n, a) for n, a, _ in SEGS[1:]]
        for q, (a, b) in enumerate(keep): f.append(f"[k{q}]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[x{q}]")
        inp += ["-i", f"{T}/v3_hook.mp4"]; lab = ["[1:v]"]; j = 2
        for kind, n, a in sorted(order, key=lambda z: z[2]):
            if kind == "k": lab.append(f"[x{n}]")
            else: inp += ["-i", f"{T}/v3_{n}.mp4"]; lab.append(f"[{j}:v]"); j += 1
        for k in (1, 2, 3): inp += ["-i", f"{T}/e{k}.mp4"]; lab.append(f"[{j}:v]"); j += 1
        subprocess.run(["ffmpeg", "-y", "-v", "error", *inp, "-i", f"{H}/../out/episode1_v2.mp4", "-filter_complex", ";".join(f)+";"+"".join(lab)+f"concat=n={len(lab)}:v=1[v]", "-map", "[v]", "-map", f"{j}:a", "-r", "30", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", "-t", "60", "-movflags", "+faststart", f"{H}/../out/{sys.argv[2]}.mp4"], check=True)
