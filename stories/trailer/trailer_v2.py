"""Season 1 trailer, version 2: the same cut and sound as version 1, with the new acting, real mouths and the name Luhang Guhit.
python3 trailer_v2.py seg K | still NAME T... | join NAME       (voices and captions of version 1 must be in TOUT)"""
import sys; CMD, sys.argv[1:] = sys.argv[1:], ["none"]
import os, glob, shutil, subprocess, importlib, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, f"{H}/../01-hindi-ka-pa-rito-bababa/tools"]+sorted(glob.glob(f"{H}/../0[1-5]-*/anim"))
import trailer as tr
OLD = tr.TMP; T = OLD+"2"; os.makedirs(T, exist_ok=True)
def drawer(ep):
    if ep in ("1", "1b"):
        m = importlib.import_module("episode1_v6"); f = (lambda t, i: m.draw(min(i, 92))) if ep == "1" else (lambda t, i: m.draw(i-m.OFF))
    elif ep in ("2", "3"): m = importlib.import_module({"2": "episode2_v6", "3": "episode3_v7"}[ep]); f = lambda t, i: m.draw(i)
    else:
        m = importlib.import_module(f"episode{ep}"); importlib.import_module(f"episode{ep}_v2"); import talk
        if ep == "4":                          # the first seconds show only the helmet: a sewn label carries the sign
            mk = m.mk4
            def mk4(n):
                new = n == "f0"; s = mk(n)
                if new and not hasattr(s, "label"): s.label = 1; s.im[:] = np.asarray(m.engine.paint(m.Image.fromarray(s.im.astype(np.uint8)[..., ::-1]), [(x*m.K, y*m.K) for x, y in tr.LABEL], "ink", ink=(206, 212, 176)))[..., ::-1]
                return s
            m.mk4 = mk4
        def f(t, i): talk.CUR[0] = i; return m.shot(t, i)
    same = lambda im, t: im; f(1. if ep != "1b" else 13., 30 if ep != "1b" else 390)       # everything is loaded once, then the captions and cards are taken off
    for q in list(sys.modules.values()):
        if getattr(q, "__file__", None) and "/stories/" in str(q.__file__) and q is not tr:
            for w in ("caption", "card"):
                if callable(getattr(q, w, None)): setattr(q, w, same)
    return f
if __name__ == "__main__":
    c = CMD[0]
    if c == "seg":
        k = int(CMD[1]); ep, a, d, z = tr.SEG[k]; f = drawer(ep); p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-threads", "1", "-pix_fmt", "yuv420p", f"{T}/s{k:02d}.mp4"], stdin=subprocess.PIPE)
        for i in range(tr.N[k]): t = a+i/30*z; p.stdin.write(np.asarray(f(t, int(round(t*30)))).tobytes())
        p.stdin.close(); assert p.wait() == 0
    if c in ("still", "join"):
        for v in glob.glob(f"{OLD}/v*.pkl"): shutil.copy(v, T)
        tr.TMP = T
        if c == "still": tr.final(CMD[1:])
        else:
            shutil.copy(f"{OLD}/a.wav", T); tr.sound = lambda vo: None; tr.OUT = f"{H}/out/{CMD[1]}.silent.mp4"; tr.final()
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tr.OUT, "-i", f"{H}/out/trailer_season1_v1.mp4", "-map", "0:v", "-map", "1:a", "-c", "copy", "-movflags", "+faststart", f"{H}/out/{CMD[1]}.mp4"], check=True); os.remove(tr.OUT)
