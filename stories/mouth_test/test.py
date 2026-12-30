"""Mouth test: Mia's close-up of episode 1 with the old and the new mouth.  python3 test.py still T... | part N of M | join"""
import os, sys, glob, subprocess
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, glob.glob(f"{H}/../01*/anim")[0]]
import story as st
from story import *
import mouth as mo
A0, A1 = 28.2, 33.9; TMP = os.environ.get("TOUT", "/tmp/claude-0/s/336841729364/scratchpad/mouth"); os.makedirs(TMP, exist_ok=True)
SC = {}
def new():
    if "n" in SC: return SC["n"]
    s = SC["n"] = mk("c4a"); s.paint = True; s.mouth = None; n = len(s.wts); y, x = np.mgrid[0:s.H:4, 0:s.W:4].astype(F32)/K
    for cx, cy, rx, ry in ((304, 339, 44, 24), (478, 331, 66, 24), (400, 470, 170, 230)): s.wts.append(np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2)**1.5))
    s.m = mo.Mouth(s, 387, 544, 28, 62, 3, [(349, 536), (354, 524), (366, 518.5), (378, 520.5), (400, 517), (425, 522), (446, 535), (459, 551), (456, 562), (442, 576), (430, 592), (414, 598), (388, 597), (372, 588), (360, 572), (350, 556)], (408, 631, 105), 20,
        dict(up=(116, 66, 60), low=(128, 72, 66), shade=(96, 66, 58), line=(40, 20, 22), dark=(48, 20, 24), tongue=(112, 50, 50), teeth=(172, 163, 158)))
    s.words = [(w, a, b) for g, e in st.CAPS for w, a, b in g if A0 <= a < A1]; s.tr = mo.track(s.words, OPN("mia"), N); return s
def shot_new(t, i):
    s = new(); u = t-CUT["c4a"]; k = u/(A1-A0); w = lambda q, f=1.: wob(t, q, f); br = lambda p, q=0: np.sin(t*2*np.pi/p+q); p = s.tr[i]; mia = OPN("mia")[i]; lamp = 1+.018*w(21, 2.2)-.05*max(0, w(22, 3)-.75)
    acc = max([np.exp(-((t-a-.10)/(.13 if t < a+.10 else .26))**2)*q for a, q in ((29.02, .5), (29.70, 1.), (30.86, .7), (31.86, .5), (32.555, 1.2))]); bl = blinks(t, (28.45, 30.55, 31.72, 33.6), .22); tr = .8*np.sin(t*41)*max(0, w(91, 1.3))
    def post(im, t):
        im = s.m(im, p); im = tear(im, [(506, 412), (512, 455), (512, 520), (506, 585), (496, 618)], (t-29.6)/2.6, 3.4); return tear(im, [(322, 412), (318, 460), (322, 520), (344, 582)], (t-31.7)/2.4, 3.2)
    f = s.frame(t, ease([(0, (360, 636, 700, 0)), (1, (362, 620, 640, -.6))], k), [(1.3*w(92, .9)+tr, 2.2*br(2.3)-2*mia+tr), (3.5*np.sin(t*1.7), 0), (0, 3*br(2.3)), (1.5*acc, -4.5*acc+1*w(61)), (-1.5*acc, -4*acc+1*w(62)), (2.5*w(63, .7), 5.5*acc)], [bl, bl], gain=lamp, post=post)
    warm = .5+.5*w(23, .4); return caption(Image.fromarray(grade(f, i, warm)[..., ::-1]), t)
def lab(im, txt, xy, col):
    d = ImageDraw.Draw(im); f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", 54); w = d.textlength(txt, font=f); x, y = xy; d.rounded_rectangle((x, y, x+w+52, y+86), 18, fill=col); d.text((x+26+w/2, y+43), txt, font=f, anchor="mm", fill="white"); return im
def frames(k, m):
    a, b = int(round(A0*FPS)), int(round(A1*FPS)); n = b-a; cap = st.caption
    for i in range(a+n*k//m, a+n*(k+1)//m):
        t = i/FPS; nw = shot_new(t, i); globals()["caption"] = st.caption = lambda im, t: im; c1 = shot_new(t, i); c0 = st.shot(t, i); globals()["caption"] = st.caption = cap
        sp = Image.new("RGB", (OW, OH)); sp.paste(c0.crop((0, 340, OW, 1300)), (0, 0)); sp.paste(c1.crop((0, 340, OW, 1300)), (0, 960)); ImageDraw.Draw(sp).rectangle((0, 955, OW, 965), fill="white"); lab(sp, "LUMA", (40, 40), (90, 90, 98)); lab(sp, "BAGO", (40, 1005), (178, 34, 30)); yield i, nw, sp
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "still":
        o = []
        for t in map(float, sys.argv[2:]): i = int(round(t*FPS)); o.append(np.asarray(shot_new(t, i).crop((140, 300, 940, 1200)).resize((480, 540)))[..., ::-1]); print(t, new().tr[i].round(2))
        cv2.imwrite(f"{TMP}/s.png", np.vstack([np.hstack(o[j:j+4]) for j in range(0, len(o), 4)]))
    if c == "part":
        k, m = int(sys.argv[2]), int(sys.argv[4]); P = [subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-threads", "1", "-pix_fmt", "yuv420p", f"{TMP}/{q}{k}.mp4"], stdin=subprocess.PIPE) for q in "ab"]
        for i, x, y in frames(k, m): P[0].stdin.write(np.asarray(x).tobytes()); P[1].stdin.write(np.asarray(y).tobytes())
        for p in P: p.stdin.close(); assert p.wait() == 0
    if c == "join":
        ep = glob.glob(f"{H}/../01*/out/episode1_v2.mp4")[0]; m = len(glob.glob(f"{TMP}/a?.mp4")); open(f"{TMP}/l", "w").write("".join(f"file '{TMP}/{q}{k}.mp4'\n" for q in "ba" for k in range(m))); d = A1-A0; a = f"atrim={A0-4.2}:{A1-4.2},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={d-.08}:d=0.08"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{TMP}/l", "-i", ep, "-filter_complex", f"[1:a]asplit[x][y];[x]{a}[p];[y]{a}[q];[p][q]concat=n=2:v=0:a=1[a]", "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{H}/out/{sys.argv[2]}.mp4"], check=True)
