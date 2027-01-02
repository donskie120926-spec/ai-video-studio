"""Season 1 trailer, 26 s, from the finished episodes, re-rendered without their captions. No spoilers after episode 5's hook.
python3 trailer.py seg EP   (EP = 1 1b 2 3 4 5)   |  python3 trailer.py final [T...]"""
import os, sys, glob, pickle, subprocess, importlib, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); TMP = os.environ.get("TOUT", "/tmp/claude-0/s/336841729364/scratchpad/trailer"); os.makedirs(TMP, exist_ok=True)
SEG = [("1", 0, 2.75, 1), ("1", 2.72, .4, 1), ("1b", 12.6, 1.6, 1), ("1b", 16.4, 1.7, 1), ("2", 21.2, 2.4, 1), ("2", 24.4, 1.7, 1), ("3", .15, 2.35, 1), ("4", .3, 2.3, 1), ("5", .72, 1.45, 1),
       ("3", 7.6, .5, 1), ("4", 20.1, .5, 1), ("2", 40.6, .5, 1), ("5", 29.4, .5, 1), (None, 0, .35, 1), ("1b", 45.5, 3.5, 1), ("4", 6.35, 3.8, .355)]
N = [round(s[2]*30) for s in SEG]; AT = np.concatenate([[0], np.cumsum(N)])/30; D = float(AT[-1])
DIRS = {"1": "episode1", "1b": "story", "2": "episode2", "3": "episode3", "4": "episode4", "5": "episode5"}
OUT = f"{H}/out/trailer_season1_v1.mp4"; LABEL = [(432, 822), (512, 802), (516, 818), (436, 838)]
def load(m): sys.path.insert(0, os.path.dirname(glob.glob(f"{H}/../0*/anim/{m}.py")[0])); return importlib.import_module(m)
def seg(ep):
    os.environ["OUT"] = f"{TMP}/w{ep}"; m = load(DIRS[ep]); st = sys.modules["story"]; caps = pickle.loads(pickle.dumps(st.CAPS)); keys = set(st.KEY); v = st.track(); same = lambda im, t: im
    for x in (st, m): x.caption = same; x.card = same
    if ep == "4":                      # the first seconds of episode 4 show only the helmet: a sewn label carries the sign
        mk = m.mk4
        def mk4(n):
            s = mk(n)
            if n == "f0": s.im[:] = np.asarray(m.engine.paint(m.Image.fromarray(s.im.astype(np.uint8)[..., ::-1]), [(x*m.K, y*m.K) for x, y in LABEL], "ink", ink=(206, 212, 176)))[..., ::-1]
            return s
        m.mk4 = mk4
    f = getattr(m, "shot2", None) or m.shot; out = {}
    for k, (e, a, d, z) in enumerate(SEG):
        if e != ep: continue
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-threads", "1", "-pix_fmt", "yuv420p", f"{TMP}/s{k:02d}.mp4"], stdin=subprocess.PIPE)
        for i in range(N[k]): t = a+i/30*z; p.stdin.write(np.asarray(f(t, int(round(t*30)))).tobytes())
        p.stdin.close(); assert p.wait() == 0
        if z == 1 and k != 2: out[k] = (v[int(a*48000):int((a+N[k]/30)*48000)].copy(), [([(w, s-a+AT[k], q-a+AT[k], w in keys) for w, s, q in g], min(end-a+AT[k], AT[k+1])) for g, end in caps if g[0][1] >= a-.05 and g[-1][1] < a+d])
    pickle.dump(out, open(f"{TMP}/v{ep}.pkl", "wb"))
def final(stills=()):
    from PIL import Image, ImageDraw, ImageFont; st = load("story"); sm, FONT = st.sm, st.FONT; INT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"; data = {}
    for p in glob.glob(f"{TMP}/v*.pkl"): data.update(pickle.load(open(p, "rb")))
    caps = [c for k in sorted(data) for c in data[k][1]]; Y = (255, 205, 60); INK = (12, 14, 22)
    TXT = [(3.35, 6.35, ["MAY BAYAD", "ANG BAWAT PAG-UWI"], 1330), (AT[9]+.05, AT[13], ["SINO ANG", "MAGBABAYAD?"], 1330)]
    def cap(im, t):
        d = ImageDraw.Draw(im)
        for g, end in caps:
            if not g[0][1]-.06 <= t < end: continue
            for j, ln in enumerate([g] if len(g) < 4 else [g[:2], g[2:]] if len(g) == 4 or g[0][0] == "Sampung" else [g[:3], g[3:]]):
                m = lambda z: [ImageFont.truetype(FONT, int((100 if k else 84)*z)) for *_, k in ln]; W = lambda fs: sum(d.textlength(w[0], font=f) for w, f in zip(ln, fs))+24*(len(ln)-1); fs = m(min(1, 930/W(m(1)))); x = (1080-W(fs))/2
                for (w, a, b, k), f in zip(ln, fs):
                    if t >= a-.06: d.text((x, 1395+112*j+int(10*(1-sm(a-.06, a+.06, t)))), w, font=f, anchor="ls", fill=Y if k or t < b+.05 and len(g) > 1 else "white", stroke_width=9, stroke_fill=INK)
                    x += d.textlength(w, font=f)+24
        for a, b, ls, y in TXT:
            if a <= t < b:
                o = im.copy(); q = ImageDraw.Draw(o); p = float(sm(a, a+.18, t)*(1-sm(b-.12, b, t)))
                for j, l in enumerate(ls):
                    n = 150
                    while q.textlength(l, font=ImageFont.truetype(INT, n)) > 900: n -= 2
                    q.text((540, y+j*150), l, font=ImageFont.truetype(INT, n), anchor="mm", fill="white" if j == 0 else Y, stroke_width=10, stroke_fill=INK)
                im = Image.blend(im, o, p)
        u = t-AT[15]
        if u > .5:
            o = im.copy(); q = ImageDraw.Draw(o)
            for l, y, n, c in (("LUHANG GUHIT", 215, 50, (255, 226, 140)), ("HINDI KA PA RITO", 330, 104, "white"), ("BABABA", 480, 200, Y), ("Season 1 · 5 Episodes", 640, 62, "white")): q.text((540, y), l, font=ImageFont.truetype(INT, n), anchor="mm", fill=c, stroke_width=9, stroke_fill=INK)
            im = Image.blend(im, o, float(sm(.5, 1., u)))
        if u > 1.7:
            o = im.copy(); q = ImageDraw.Draw(o); f = ImageFont.truetype(INT, 58); l = "PANOORIN ANG EPISODE 1"; w = q.textlength(l, font=f); q.rounded_rectangle((540-w/2-40, 1440, 540+w/2+40, 1550), 22, fill=(178, 34, 30), outline=(240, 196, 92), width=5); q.text((540, 1495), l, font=f, anchor="mm", fill=(255, 226, 140)); im = Image.blend(im, o, float(sm(1.7, 2.1, u)))
        return im
    def frames():
        i = 0
        for k, n in enumerate(N):
            r = None if SEG[k][0] is None else subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"{TMP}/s{k:02d}.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
            for j in range(n):
                b = np.zeros((1920, 1080, 3), np.uint8) if r is None else np.frombuffer(r.stdout.read(1080*1920*3), np.uint8).reshape(1920, 1080, 3)
                if k > 1 and j < 3 and k not in (13, 14, 15): b = np.clip(b*[1.5, 1.25, 1.1][j], 0, 255).astype(np.uint8)      # each cut lands with light
                if k == 14: b = (b*float(sm(0, .5, j/30))).astype(np.uint8)
                if k == 15: b = (b*float(sm(0, .3, j/30)*(1-.9*sm(3.55, 3.8, j/30)))).astype(np.uint8)
                yield i, b; i += 1
    if stills:
        want = {int(float(x)*30): x for x in stills}
        for i, b in frames():
            if i in want: cap(Image.fromarray(b), i/30).resize((360, 640)).save(f"{TMP}/still_{i:04d}.jpg")
        return
    sound({k: d[0] for k, d in data.items()})
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", f"{TMP}/a.wav", "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
    for i, b in frames(): p.stdin.write(np.asarray(cap(Image.fromarray(b), i/30)).tobytes())
    p.stdin.close(); assert p.wait() == 0
def sound(vo):
    from sfx import SR, rain, engine, coin, hit, band, add
    n = int(D*SR); T = np.arange(n)/SR; v = np.zeros(n); f = np.zeros(n); A = lambda x, at, q: add(f, x, at, q); cur = lambda *k: np.interp(T, *zip(*k)); S = lambda d: np.arange(int(d*SR))/SR
    for k, x in vo.items(): i = int(AT[k]*SR); x = x[:n-i].astype(float); q = 480; x[:q] *= np.linspace(0, 1, q); x[-q:] *= np.linspace(1, 0, q); v[i:i+len(x)] += x
    def room(x, d=1.4, w=.35):
        h = np.random.default_rng(2).normal(0, 1, int(d*SR))*np.exp(-S(d)*5/d); h /= np.sqrt((h**2).sum()); L = len(x)+len(h); return np.concatenate([x, np.zeros(len(h))])*(1-w)+np.fft.irfft(np.fft.rfft(x, L)*np.fft.rfft(h, L), L)*w
    pad = lambda fs, d: room(sum(np.sin(6.283*x*(1+.0015*np.sin(S(d)*2+i))*S(d)+i) for i, x in enumerate(fs))*np.sin(np.pi*S(d)/d)**1.2, 1.5, .5); rise = lambda d, s: band(int(d*SR), 250, 3200, s)*np.linspace(0, 1, int(d*SR))**3
    chime = lambda fs, d, q=1.8: room(sum(np.sin(6.283*x*S(d)+i)*np.exp(-S(d)*q)*np.minimum(S(d)/.01, 1)*(S(d) > i*.11)/(1+i*.3) for i, x in enumerate(fs)), 2.2, .55)
    boom = lambda: room(np.sin(6.283*(70*S(1.3)-14*S(1.3)**2))*np.exp(-S(1.3)*3.2)*np.minimum(S(1.3)/.004, 1), 1.8, .4)
    b, t2, e = AT[13], AT[14], AT[15]
    A(hit(2.2), 0., .11); A(hit(1.4), AT[1], .10); A(coin(2), AT[2]+.35, .030); A(chime((988, 1319, 1976), 2.4), AT[2]+.5, .010)
    for k in range(2, 9): A(boom(), AT[k], .10)
    for k in range(9, 13): A(boom(), AT[k], .13)
    th = np.sin(6.283*(62*S(.32)-28*S(.32)**2))*np.exp(-S(.32)*13)*np.minimum(S(.32)/.004, 1); x = AT[4]
    while x < b-.3: A(th, x, .07); A(th, x+.22, .05); x += float(np.interp(x, [AT[4], b], [1.0, .5]))
    A(pad((147, 175, 220, 294), 7.5), 2.9, .006); A(pad((165, 196, 247, 330), 6.5), AT[5], .007); A(rise(2.4, 31), b-2.4, .045); A(hit(2.4), b, .10)
    A(pad((196, 262, 330, 392), 5.), t2, .0070); A(boom(), e+.45, .13); A(pad((262, 330, 392, 523), 4.4), e-.4, .0085); A(chime((1318, 1568, 1976, 2637), 2.6, 1.3), e+.55, .011)
    for x, d in ((e+.6, .18), (e+1.0, .6)): t = S(d); A(room(sum(np.tanh(1.8*np.sin(6.283*z*t)) for z in (415, 523))*np.minimum(1, np.minimum(t, d-t)/.012), 1.5, .45), x, .036)
    r = rain(D+1)[:n]*.0125*cur((0, .9), (b-.02, 1.1), (b, 0), (t2, 0), (t2+.5, .5), (e, .5), (e+.5, .35), (D, .3)); g = engine(D+1)[:n]*.0095*cur((0, .9), (AT[9], 1.), (b-.02, 1.5), (b, 0), (e, 0), (e+.6, .8), (D, .4)); en = np.sqrt(np.convolve(v**2, np.ones(4800)/4800, "same")); duck = np.convolve((en > en.max()*.08).astype(float), np.ones(9600)/9600, "same")
    o = v+(r+g)*(1-.35*duck)+f*(1-.3*duck); o[-7200:] *= np.linspace(1, 0, 7200); o.astype(np.float32).tofile(f"{TMP}/a.f32")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", f"{TMP}/a.f32", "-af", f"volume={os.environ.get('GAIN', '10.5')}dB,alimiter=limit=0.82:level=disabled:release=80", "-ar", "48000", "-ac", "2", f"{TMP}/a.wav"], check=True)
if __name__ == "__main__": seg(sys.argv[2]) if sys.argv[1] == "seg" else final(sys.argv[2:])
