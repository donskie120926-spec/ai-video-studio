"""Clip 1, 0-10 s: Ang bayad. python3 clip1.py [masks | still T ... | part N of M | sound | join]"""
import sys, subprocess, json, wave
from engine import *
from PIL import Image, ImageDraw, ImageFont
Z = lambda pts: [(x/1.389, y/1.389+180) for x, y in pts]
D = 10.; CUT = [0, 2.4, 5.95, 7.3, D]; TMP = os.environ.get("OUT", "/tmp/claude-0/s/336841729364/scratchpad/c1"); os.makedirs(TMP, exist_ok=True)
def A(): return Scene("c1a", signs=[([(478, 537), (700, 542), (700, 558), (478, 553)], dict(ink=(214, 164, 80)))], windows=[Z([(178, 380), (178, 150), (200, 112), (235, 104), (1000, 116), (1000, 494), (520, 462), (330, 440)]), Z([(0, 70), (55, 88), (75, 120), (96, 400), (88, 425), (40, 450), (0, 500)])],
    solid=[Z([(586, 90), (600, 66), (870, 78), (889, 100), (884, 168), (866, 184), (612, 178), (593, 160)]), Z([(520, 470), (560, 453), (700, 446), (800, 455), (850, 484), (980, 462), (1000, 470), (1000, 510), (520, 510)]), Z([(0, 285), (55, 288), (70, 310), (72, 350), (100, 420), (100, 450), (60, 415), (0, 420)])],
    occ=[Z([(140, 400), (145, 115), (425, 115), (425, 330), (350, 440), (180, 440)]), Z([(330, 405), (630, 405), (630, 500), (330, 500)]), Z([(672, 176), (792, 176), (792, 350), (672, 350)])],
    vp=(478, 418), speed=.75, hide=[Z([(655, 170), (800, 170), (800, 365), (655, 365)])], blobs=[(170, 520, 190, 260), (531, 385, 42, 55)],
    hand=[(175, 690), (230, 640), (360, 640), (450, 700), (560, 790), (720, 830), (720, 1200), (560, 1040), (490, 940), (330, 890), (250, 780)],
    eyes=[(512.6, 279, 14.5, 2, 3.4, 4.2, 5, .8), (561.5, 279, 14.5, 2, 3.4, 4.2, 5, .8)])
def B(): return Scene("c1b", signs=[([(456, 398), (538, 398), (538, 440), (456, 440)], dict(ink=(214, 164, 80)))], windows=[[(0, 300), (249, 300), (250, 340), (250, 477), (118, 477), (117, 497), (0, 510)],
    [(276, 272), (284, 262), (300, 255), (340, 237), (393, 208), (421, 196), (470, 168), (540, 137), (600, 109), (636, 96), (680, 98), (720, 104), (720, 300), (560, 380), (445, 382), (440, 470), (283, 470)]], solid=[[(393, 190), (421, 185), (421, 480), (393, 480)]],
    occ=[[(120, 312), (300, 306), (350, 380), (345, 432), (440, 432), (440, 480), (130, 480)], [(530, 200), (720, 190), (720, 430), (530, 430)]], vp=(255, 430), flow=-1, speed=.7, hide=[[(330, 425), (440, 425), (440, 480), (330, 480)]],
    blobs=[(265, 470, 150, 240), (172, 545, 34, 70), (334, 540, 30, 70), (262, 830, 95, 80), (640, 520, 170, 330)],
    eyes=[(219, 453, 18.5, -15, 10.2, 12.5, 7, .7), (287.5, 435.5, 18.5, -17, 10.2, 13, 7, .7), (631.4, 417, 20, 12, 3.6, 5.2, 8, 1.5), (709, 423, 16, 10, 3, 5, 8, 1.4)],
    mouth=(269.4, 503.8, 17.5, -13, 5.5, 8.5, 26))
def voice():            # take A, the long pause in the middle shortened
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{HERE}/../audio/takes/tl_1_mia_bayad_po_A.mp3", "-f", "f32le", "-ac", "1", "-ar", "48000", "-"], capture_output=True, check=True).stdout, F32)
    o = np.zeros(int(D*48000), F32)
    for s, e, at in ((0, 1.35, .43), (2.2, 5.48, 2.4)):
        c = a[int(s*48000):int(e*48000)].copy(); n = 960; c[:n] *= np.linspace(0, 1, n); c[-n:] *= np.linspace(1, 0, n); i = int(at*48000); o[i:i+len(c)] += c
    return o
def openness():
    v = voice(); h = 48000//FPS; r = np.array([np.sqrt((v[max(0, i*h-400):i*h+h+400]**2).mean()) for i in range(int(D*FPS))]); r = r/np.percentile(r[r > r.max()*.05], 88)
    r = np.convolve(np.pad(r, 1, "edge"), [.2, .6, .2], "valid"); return np.clip(r, 0, 1.15)**.8
W = [("Bayad", .75, 1.07), ("po.", 1.15, 1.51)], [("Tay?", 2.747, 3.1)], [("Sampung", 3.949, 4.28), ("taon", 4.36, 4.6), ("ka", 4.64, 4.68), ("nang", 4.76, 4.92), ("patay.", 5.04, 5.72)]
FONT = next(f for f in ("/usr/share/fonts/truetype/lato/Lato-Black.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") if os.path.exists(f))
def caption(im, t):
    for g in W:
        if not g[0][1]-.06 <= t < g[-1][2]+.28: continue
        lines = [g] if len(g) < 4 else [g[:2], g[2:]]; y = 1395; d = ImageDraw.Draw(im)
        for ln in lines:
            fs = [ImageFont.truetype(FONT, 104 if w == "patay." else 84) for w, *_ in ln]; ws = [d.textlength(w, font=f) for (w, *_), f in zip(ln, fs)]; x = (OW-sum(ws)-24*(len(ln)-1))/2
            for (w, a, b), f, wd in zip(ln, fs, ws):
                if t >= a-.06: d.text((x, y+int(10*(1-sm(a-.06, a+.06, t)))), w, font=f, anchor="ls", fill=(255, 205, 60) if w == "patay." or a-.06 <= t < b+.05 and len(g) > 1 else "white", stroke_width=9, stroke_fill=(12, 14, 22))
                x += wd+24
            y += 112
    return im
S = {}
def shot(t, i, op):
    a = t < CUT[1] or CUT[2] <= t < CUT[3]; k = "A" if a else "B"
    if k not in S: S[k] = A() if a else B()
    s = S[k]; br = np.sin(t*2*np.pi/3.4); lampg = 1+.018*wob(t, 21, 2.2)-.05*max(0, wob(t, 22, 3)-.75)
    if a:
        reach = 1-sm(-.25, .75, t); h = (46*reach+1.6*wob(t, 31, 1.4), 62*reach+2.0*wob(t, 32, 1.6))
        body = [(.5*wob(t, 33, .5), 1.7*br), (5*np.sin(t*2.6)+2*wob(t, 34), .8*wob(t, 35)), h]
        cam = ease([(0, (364, 636, 690, 0)), (2.5, (382, 606, 600, .5))], t) if t < 3 else ease([(CUT[2], (568, 372, 294, 0)), (CUT[3]+.2, (566, 366, 282, .3))], t)
        def glint(im, t):
            w = np.exp(-((t-1.15)/.13)**2)
            if w > .02:
                x, y = 341*K, 757*K
                for L, th in ((70, 2), (44, 3)):
                    ov = np.zeros((300, 300), np.uint8); cv2.line(ov, (150-L, 150), (150+L, 150), 255, th, cv2.LINE_AA); cv2.line(ov, (150, 150-L), (150, 150+L), 255, th, cv2.LINE_AA)
                    ov = cv2.GaussianBlur(ov, (0, 0), 3).astype(F32)[..., None]*np.array([.75, .93, 1.], F32)*float(w); im[int(y)-150:int(y)+150, int(x)-150:int(x)+150] += ov
            return im
        f = s.frame(t, cam, body, [blinks(t, (1.75, 6.7), .3)]*2, gain=lampg, post=glint)
    else:
        bl = blinks(t, (2.95, 5.55), .22); td = .35+.65*blinks(t, (8.9,), .5) if t > CUT[3] else blinks(t, (4.2,), .3)*.9
        td = td if t < CUT[3] else max(blinks(t, (8.95,), .55), .55*(1-sm(8.2, 8.7, t)))
        shock = sm(2.62, 2.85, t)
        body = [(1.2*wob(t, 41, .6)-1.5*shock, 1.5*br-3*shock+2*op), (2.2*np.sin(t*1.9)+wob(t, 42), 0), (2.2*np.sin(t*1.7+1)+wob(t, 43), 0), (.7*wob(t, 44, 2), 1.2*wob(t, 45, 1.5)+4*sm(7.55, 7.8, t)*(1-sm(7.95, 8.3, t))), (.5*wob(t, 46, .5), 2.1*np.sin(t*2*np.pi/3.9+1))]
        cam = ease([(CUT[1], (262, 540, 485, 0)), (CUT[2]+.1, (270, 488, 400, -.6))], t) if t < CUT[2] else ease([(CUT[3]+.1, (258, 775, 455, 0)), (9.3, (492, 470, 425, .5)), (D+.6, (494, 462, 412, .5))], t)
        f = s.frame(t, cam, body, [bl, bl, td, td], mouth=.10+1.02*op if t < CUT[2] else .22, gain=lampg)
    f = grade(f, i, .5+.5*wob(t, 23, .4))
    return caption(Image.fromarray(f[..., ::-1]), t)
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "masks":
        for n, s in (("A", A()), ("B", B())):
            g = s.im*(1-s.glass)+np.array([255, 0, 255])*s.glass; cv2.imwrite(f"{TMP}/m{n}.jpg", cv2.resize(np.hstack([g, s.plate]).astype(np.uint8), None, fx=.45, fy=.45))
    if c == "still":
        op = openness()
        for t in map(float, sys.argv[2:]): shot(t, int(t*FPS), op[int(t*FPS)]).save(f"{TMP}/s{t:05.2f}.jpg", quality=92)
    if c == "part":
        n, m = int(sys.argv[2]), int(sys.argv[3]); N = int(D*FPS); op = openness(); a, b = N*n//m, N*(n+1)//m
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-threads", "1", "-pix_fmt", "yuv420p", f"{TMP}/p{n:02d}.mp4"], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(np.asarray(shot(i/FPS, i, op[i])).tobytes())
        p.stdin.close(); sys.exit(p.wait())
    if c == "sound":
        from sfx import *
        n = int(D*SR); v = voice().astype(float); e = np.sqrt(np.convolve(v**2, np.ones(4800)/4800, "same")); act = e > e.max()*.12; v *= .11/np.sqrt((v[act]**2).mean())
        duck = np.convolve((e > e.max()*.08).astype(float), np.ones(9600)/9600, "same"); hush = 1-.55*np.array(sm(5.75, 6.0, np.arange(n)/SR))*(1-sm(6.9, 7.5, np.arange(n)/SR))
        bed = (rain(D)*.0125+engine(D)*.0105)*(1-.3*duck)*hush; f = np.zeros(n)
        add(f, rustle(.55), .02, .014); add(f, coin(2), 1.12, .008); add(f, rustle(.4, 11), 2.42, .010); add(f, hit(), 5.93, .11); add(f, coin(3, .3, .82), 7.72, .020); add(f, rustle(.5, 13), 7.6, .014)
        o = v+bed+f; db = lambda x: 20*np.log10(np.sqrt((x**2).mean())); print("voice %.1f  bed %.1f dB" % (db(v[act]), db(bed[act]))); np.tanh(o).astype(F32).tofile(f"{TMP}/a.f32")
        af = "volume=8.8dB,alimiter=limit=0.80:level=disabled:release=80"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", f"{TMP}/a.f32", "-af", af, "-ar", "48000", "-ac", "2", f"{TMP}/a.wav"], check=True)
    if c == "join":
        ps = sorted(f for f in os.listdir(TMP) if f.startswith("p") and f.endswith(".mp4")); open(f"{TMP}/l", "w").write("".join(f"file '{TMP}/{p}'\n" for p in ps)); os.makedirs(f"{HERE}/../out", exist_ok=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{TMP}/l", "-i", f"{TMP}/a.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(D), "-movflags", "+faststart", f"{HERE}/../out/clip1_v1.mp4"], check=True)
