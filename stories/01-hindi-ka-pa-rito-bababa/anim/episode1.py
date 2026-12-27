"""Episode 1, version 2: 3 s hook + the story (7.3-57.8 s of story.py, already rendered blocks) + cliffhanger.
python3 episode1.py [still T... | parts | sound | join NAME]   (story.py part + sound must have run first)"""
import sys, subprocess
import story as st
from story import *
A0, A1, OFF = 3.1, 53.6, 4.2          # story runs in the new film from A0 to A1, story time = t + OFF
EYE, JEEP, HAND, SHOCK, CARD = 2.7, A1, 55.0, 57.0, 58.45
V = "tl_1_mia_bayad_po_A"; HVO = [(V, 2.45, 3.05, .1, "mia"), (V, 3.6, 5.6, .62, "mia")]
st.GROUPS[(V, 2.45)] = [1]; st.GROUPS[(V, 3.6)] = [5]; st.VO = HVO; HV = st.track(); HOP = st.openness("mia"); st.CAPS = st.caps()
SC = {}
def maroon(im):                        # the yellow sleeve becomes Nanay's blouse
    h, s, v = cv2.split(cv2.cvtColor(im.astype(np.uint8), cv2.COLOR_BGR2HSV)); H, W = h.shape; m = ((h > 16) & (h < 36) & (s > 70)).astype(np.uint8)
    m[:, :int(W*.655)] = 0; m[:int(H*.6)] = 0; m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8))
    n, lab, stt, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1+np.argmax(stt[1:, 4])).astype(np.uint8); cs, _ = cv2.findContours(cv2.copyMakeBorder(m, 40, 40, 40, 40, cv2.BORDER_REPLICATE), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); big = np.zeros((H+80, W+80), np.uint8); cv2.drawContours(big, cs, -1, 1, -1); m = big[40:-40, 40:-40]
    near = cv2.dilate(m, np.ones((31, 31), np.uint8)); m = (m | (near & (h > 14) & (h < 40) & (s > 45)).astype(np.uint8)).astype(F32); m = cv2.GaussianBlur(m, (0, 0), 1.6)[..., None]
    l = (im*np.array([.114, .587, .299], F32)).sum(2, keepdims=True)/255; c = np.array([84, 74, 142], F32)*(l*1.38)**1.05+np.array([9, 7, 9], F32); return im*(1-m)+np.clip(c, 0, 255)*m
def sc(n):
    if n not in SC:
        SC[n] = clip1.B() if n == "B" else st.mk(n) if n[0] == "c" else clip1.A()
        if n == "N": SC[n].im = maroon(SC[n].im)
    return SC[n]
def widen(s, mx, my, e, b):            # lifts the upper lid by b of the eye height
    x, y, hw, deg, ht, hb, skin, lash = e; L = s.local(mx, my, x, y, hw, deg, skin+ht)
    if L is None: return
    sl, u, v, c, q = L; k = np.clip(1-(u/hw)**2, 0, 1); vt, vb, v0 = -ht*k, hb*k+.01, -ht*k-skin; vl = vt-b*(ht+hb)*k
    v = np.where((v > v0) & (v < vl), v0+(v-v0)*(vt-v0)/(vl-v0), np.where((v >= vl) & (v < vb), vt+(v-vl)*(vb-vt)/(vb-vl), v)); s.back(mx, my, x, y, sl, u, v, c, q)
WIDE = [0.]
_lid = Scene.lid
Scene.lid = lambda s, mx, my, e, b: widen(s, mx, my, e, WIDE[0]) if b < 0.02 and WIDE[0] > 0 else _lid(s, mx, my, e, b)
bolt = lambda t, a: (t >= a)*(np.exp(-(t-a)*9)+.6*np.exp(-abs(t-a-.16)*26))
def card(im, t):
    p = sm(CARD, CARD+.3, t)
    if p <= 0: return im
    o = im.copy(); d = ImageDraw.Draw(o); F = lambda n: ImageFont.truetype(FONT, n); y = int(14*(1-p))
    d.text((OW/2, 1190+y), "ITUTULOY...", font=F(132), anchor="mm", fill=(255, 205, 60), stroke_width=10, stroke_fill=(12, 14, 22))
    d.text((OW/2, 1325+y), "Episode 2", font=F(62), anchor="mm", fill="white", stroke_width=7, stroke_fill=(12, 14, 22)); d.text((OW/2, 1412+y), "Sino ang Nagbayad?", font=F(78), anchor="mm", fill="white", stroke_width=8, stroke_fill=(12, 14, 22))
    return Image.blend(im, o, float(p))
def shot2(t, i):
    w = lambda s, f=1.: wob(t, s, f); br = lambda p, q=0: np.sin(t*2*np.pi/p+q); lamp = 1+.018*w(21, 2.2)-.05*max(0, w(22, 3)-.75); warm = .4; WIDE[0] = 0.
    if t < EYE:                                   # HOOK: the line that stops the scroll
        s = sc("B"); op = HOP[i]; bl = 0; f = s.frame(t+20, ease([(-.35, (322, 545, 600, 0)), (.3, (328, 520, 520, 0)), (EYE+.3, (318, 482, 424, -.8))], t),
            [(1.2*w(41, .6)-1.2, 1.5*br(3.4)-2.5+2*op), (2.2*np.sin(t*1.9), 0), (2.2*np.sin(t*1.7+1), 0), (.7*w(44, 2), 1.2*w(45, 1.5)), (.5*w(46, .5), 2*br(3.9, 1))], [bl, bl, .3, .3], mouth=.10+1.02*op, gain=lamp*(1+.55*bolt(t, 0.)))
    elif t < A0:                                  # his eyes in the mirror
        s = sc("A"); WIDE[0] = .10*sm(EYE, EYE+.12, t); f = s.frame(t+20, ease([(EYE-.1, (566, 392, 320, 0)), (A0+.1, (566, 386, 288, .4))], t), [(0, 1.2*br(3)), (6*np.sin(t*3), 0), (0, 0)], [0, 0], gain=lamp*(1+.35*bolt(t, EYE)), shake=1.3)
    elif t < HAND:                                # the same jeep, still out there
        s = sc("c6x"); warm = -.25
        def post(im, t):
            hon = np.exp(-((t-JEEP-.42)/.12)**2)+np.exp(-((t-JEEP-.77)/.16)**2)
            for x, y in ((133, 739), (185, 739)): im = glow(im, x, y, 26, (255, 236, 180), .45+.45*hon); im = glow(im, x-20, y+20, 90, (255, 220, 160), .11+.18*hon)
            return im
        f = s.frame(t, ease([(JEEP, (372, 660, 640, 0)), (HAND, (366, 690, 540, 0))], t), shake=.25, post=post); x = np.arange(OW)/OW
        hz = np.interp(np.arange(OH)/OH, [.3, .5, .66, .8], [0, .2, .22, 0])[:, None]*(1+.5*np.sin(6.283*(x*1.1-t*.09))+.3*np.sin(6.283*(x*2.3+t*.06)+1))[None]; f = f+(np.array([205, 190, 176], F32)-f)*(hz*.5)[..., None].astype(F32); f *= F32(.80)
    elif t < SHOCK:                               # CLIFFHANGER: another passenger pays
        s = sc("N"); u = t-HAND; r = 1-sm(.05, 1.0, u); tr_ = np.sin(t*31)*.5
        f = s.frame(t, ease([(HAND, (372, 640, 690, 0)), (SHOCK+.2, (392, 640, 560, .5))], t), [(.5*w(33, .5), 1.7*br(3.4)), (5*np.sin(t*2.6)+2*w(34), .8*w(35)), (150*r+1.6*w(31, 1.4)+tr_, 120*r+2*w(32, 1.6)+tr_)], [blinks(t, (56.0,), .26)]*2, gain=lamp,
            post=lambda im, t: glow(im, 341, 757, 17, (255, 240, 205), .75*np.exp(-((t-56.35)/.15)**2)))
    else:                                         # he sees who it is
        s = sc("c4b"); q = sm(57.32, 57.46, t); WIDE[0] = .42*q; k = 1-.52*sm(CARD-.1, CARD+.35, t); bl = blinks(t, (57.2,), .2)
        f = s.frame(t, ease([(SHOCK, (360, 640, 660, 0)), (57.3, (360, 636, 640, 0)), (57.6, (364, 596, 560, .5)), (60.3, (366, 588, 520, .9))], t), [(6*np.sin(t*3), 1.0*br(1.6))], [bl, bl], gain=lamp*k*(1+.6*bolt(t, 57.34)), shake=1.4); warm = .1
    im = Image.fromarray(grade(f, i, warm)[..., ::-1]); return card(st.caption(im, t) if t < EYE else im, t)
from sfx import SR, rain, engine, coin, hit, rustle, band, add
def sound():
    n = int(D*SR); T = np.arange(n)/SR; old = np.fromfile(f"{TMP}/a.f32", F32).astype(float); o = np.zeros(n); a, b, d = int(A0*SR), int(A1*SR), int(OFF*SR); seg = old[a+d:b+d].copy(); q = int(.05*SR); seg[:q] *= np.linspace(0, 1, q); seg[-q:] *= np.linspace(1, 0, q); o[a:b] = seg
    cur = lambda *k: np.interp(T, *zip(*k)); A = lambda x, at, g: add(o, x, at, g)
    def room(x, d=1.2, w=.3, seed=2):
        h = np.random.default_rng(seed).normal(0, 1, int(d*SR))*np.exp(-np.arange(int(d*SR))/SR*5/d); h /= np.sqrt((h**2).sum()); L = len(x)+len(h); return np.concatenate([x, np.zeros(len(h))])*(1-w)+np.fft.irfft(np.fft.rfft(x, L)*np.fft.rfft(h, L), L)*w
    o += HV+rain(D+1)[:n]*.0125*cur((0, .8), (A0, 1), (A0+.05, 0), (A1-.05, 0), (A1+.3, .55), (HAND, .6), (HAND+.02, 1), (57.3, 1), (57.36, .35), (59.6, .5), (60, .5))+engine(D+1)[:n]*.0105*cur((0, .8), (A0, 1), (A0+.05, 0), (A1-.05, 0), (A1+.3, .8), (57.3, 1), (57.36, .3), (60, .4))
    def thunder(d, seed): t = np.arange(int(d*SR))/SR; return room(band(len(t), 35, 210, seed)*(np.exp(-t*2.2)+.5*np.exp(-abs(t-.55)*5))*np.minimum(t/.012, 1)+.25*band(len(t), 300, 2400, seed+1)*np.exp(-t*16), 1.8, .35)
    A(thunder(1.9, 51), 0., .040); A(hit(1.2), EYE, .095); A(rustle(.4, 11), .05, .012)
    for x, d in ((JEEP+.35, .16), (JEEP+.63, .42)): t = np.arange(int(d*SR))/SR; A(room(sum(np.tanh(1.8*np.sin(6.283*z*t)) for z in (415, 523))*np.minimum(1, np.minimum(t, d-t)/.012), 1.4, .45), x, .046)
    A(rustle(.6, 17), HAND+.1, .020); A(coin(2), 56.3, .026)
    r = band(int(1.3*SR), 250, 3000, 61)*np.linspace(0, 1, int(1.3*SR))**3; A(r, 57.34-1.3, .022); A(thunder(2.6, 55), 57.34, .060); A(hit(2.2), 57.34, .12)
    t = np.arange(int(.32*SR))/SR; th = np.sin(6.283*(62*t-28*t*t))*np.exp(-t*13)*np.minimum(t/.004, 1)
    for x in (55.75, 56.0, 56.65, 56.9, 57.95, 58.2, 58.85, 59.1): A(th, x, .075)
    t = np.arange(int(1.6*SR))/SR; A(room(sum(np.sin(6.283*z*t)*a for z, a in ((110, 1), (164.8, .6), (174.6, .5), (220, .3)))*np.minimum(t/.03, 1)*np.exp(-t*1.5), 1.6, .4), CARD, .018)
    o[-2400:] *= np.linspace(1, 0, 2400); o.astype(F32).tofile(f"{TMP}/e.f32")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", f"{TMP}/e.f32", "-af", "volume=11.0dB,alimiter=limit=0.82:level=disabled:release=80", "-ar", "48000", "-ac", "2", f"{TMP}/e.wav"], check=True)
    print(subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{TMP}/e.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr[-420:])
    s = 24000; print(" ".join(f"{i/2}:{20*np.log10(np.sqrt((o[i*s:(i+1)*s]**2).mean())+1e-9):.0f}" for i in [*range(8), *range(105, 120)]))
def parts():
    def go(name, a, b):
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-threads", "1", "-pix_fmt", "yuv420p", f"{TMP}/{name}.mp4"], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(np.asarray(shot2(i/FPS, i)).tobytes())
        p.stdin.close(); assert p.wait() == 0
    k = int(sys.argv[2]); go(*[("e0", 0, 93), ("e1", 1608, 1672), ("e2", 1672, 1736), ("e3", 1736, 1800)][k])
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "still":
        for t in map(float, sys.argv[2:]): shot2(t, int(round(t*FPS))).save(f"{TMP}/e{t:05.2f}.jpg", quality=92)
    if c == "parts": parts()
    if c == "sound": sound()
    if c == "join":
        ps = sorted(x for x in os.listdir(TMP) if x.startswith("p") and x.endswith(".mp4")); assert len(ps) == 30; open(f"{TMP}/l", "w").write("".join(f"file '{TMP}/{p}'\n" for p in ps))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{TMP}/e0.mp4", "-f", "concat", "-safe", "0", "-i", f"{TMP}/l", *sum([["-i", f"{TMP}/e{k}.mp4"] for k in (1, 2, 3)], []), "-i", f"{TMP}/e.wav", "-filter_complex",
            "[1:v]trim=start_frame=219:end_frame=1734,setpts=PTS-STARTPTS[m];[0:v][m][2:v][3:v][4:v]concat=n=5:v=1[v]", "-map", "[v]", "-map", "5:a", "-r", "30", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", "60", "-movflags", "+faststart", f"{HERE}/../out/{sys.argv[2]}.mp4"], check=True)
