"""Draws a finished Episode 3, 4 or 5 again (after the pictures changed) exactly as it was put together, with the old sound.
python3 rerender.py N list | N chunk A B face|plain FILE | N join FOLDER OLD NEW | N cmp face|plain OLD T..."""
import sys; ARG, sys.argv[1:] = sys.argv[1:], ["none"]
import glob, importlib, os, subprocess, numpy as np
N, CMD, *X = ARG; R = os.path.abspath(os.path.dirname(os.path.abspath(__file__))+"/../.."); DIR = glob.glob(f"{R}/0{N}-*")[0]
sys.path[:0] = [f"{DIR}/anim", f"{R}/01-hindi-ka-pa-rito-bababa/tools"]+glob.glob(f"{R}/0[1-5]-*/anim")
import talk; RG = []; _run = talk.run
def run(m, st, ranges, rigs, *a): RG[:] = ranges; _run(m, st, ranges, rigs, *a)
talk.run = run
def face(): m = importlib.import_module(f"episode{N}"); importlib.import_module(f"episode{N}_v2"); return m
def drawer(kind):
    m = face() if kind == "face" else importlib.import_module(f"episode{N}")
    def d(i): talk.CUR[0] = i; return np.asarray(m.shot(i/30, i))
    return d
if CMD == "list":
    face(); at = 0; seg = []
    for a, b in sorted(RG)+[(1800, 1800)]:
        if a > at: seg.append((at, a, "plain"))
        if b > a: seg.append((a, b, "face"))
        at = max(at, b)
    for a, b, k in seg:
        for x in range(a, b, 45): print(x, min(x+45, b), k)
if CMD == "chunk":
    a, b, k, f = int(X[0]), int(X[1]), X[2], X[3]; d = drawer(k); p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "15", "-preset", "veryfast", "-threads", "1", "-pix_fmt", "yuv420p", f], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(d(i).tobytes())
    p.stdin.close(); assert p.wait() == 0
if CMD == "join":
    F, old, new = X; fs = sorted(glob.glob(f"{F}/n*.mp4")); open(f"{F}/l", "w").write("".join(f"file '{f}'\n" for f in fs)); O = f"{DIR}/out"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{F}/l", "-i", f"{O}/{old}.mp4", "-map", "0:v", "-map", "1:a", "-r", "30", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", "-t", "60", "-movflags", "+faststart", f"{O}/{new}.mp4"], check=True)
if CMD == "cmp":
    import cv2; kind, old, *T = X; d = drawer(kind)
    for t in map(float, T):
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t-.002):.3f}", "-i", f"{DIR}/out/{old}.mp4", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout; a = np.frombuffer(r, np.uint8).reshape(1920, 1080, 3).astype(float); q = cv2.blur(np.abs(a-d(round(t*30))).mean(2), (9, 9)); m = cv2.dilate((q > 14).astype(np.uint8), np.ones((41, 41))); n, _, st, _ = cv2.connectedComponentsWithStats(m); print(N, t, kind, "mean %.2f" % q.mean(), [tuple(int(v) for v in s[:4]) for s in st[1:]], flush=True)
