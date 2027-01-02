"""The clear plastic of a jeep's window, let down against the rain: a thin veil in front of the view with soft folds, light on the creases and a hem on top. It hangs still and breathes a little with the wind."""
import cv2, numpy as np
F = np.float32; K = 1536/720
class Sheet:
    def __init__(s, sc, top, bottom, folds=9, soft=0, seed=1, hem=7.):   # top, bottom = the two edges, as points from left to right
        t, b = np.array(top, float), np.array(bottom, float); x0, x1 = int(t[0, 0]*K), min(sc.W, int(t[-1, 0]*K)); X = np.arange(x0, x1)/K; T = np.interp(X, *t.T); B = np.interp(X, *b.T); y0, y1 = int(T.min()*K), int(B.max()*K); s.b = y0, y1, x0, x1
        Y = (np.arange(y0, y1)/K)[:, None]; v = np.clip((Y-T)/np.maximum(B-T, 1), 0, 1); z = B-T; u = np.cumsum(1/z); u = (u-u[0])/(u[-1]-u[0]); m = np.clip((Y-T)*K/2, 0, 1)*np.clip((B-Y)*K/2, 0, 1); s.m = (m[..., None]*(1 if sc.mode == 'still' else sc.glass[y0:y1, x0:x1])).astype(F)
        r = np.random.default_rng(seed); P = np.zeros(v.shape); C = np.zeros(v.shape)
        for k in range(folds):                                 # each fold starts at the hem and opens downwards
            c = (k+r.uniform(.2, .8))/folds; w = r.uniform(.010, .022)*9/folds; lean = r.uniform(-.25, .25)/folds; a = r.uniform(.5, 1); L = r.uniform(.5, 1.1)
            d = u-(c+lean*v+.12/folds*np.sin(v*3+k)); g = np.exp(-(d/(w*(.5+1.6*v)))**2); fade = np.clip(1-(v/L)**2, 0, 1)*.75+.25; P += a*fade*(g-.7*np.exp(-((d-w*(1+1.6*v))/(w*(.6+1.5*v)))**2)); C += a*fade*np.exp(-(d/(w*.16))**2)*np.clip(1.15-v*1.3, 0, 1)
        N = lambda a, b: cv2.resize(r.normal(0, 1, (a, b)).astype(F), (v.shape[1], v.shape[0]), interpolation=cv2.INTER_CUBIC)
        for k in range(max(3, folds//2)):                      # wide slanted reflections with one hard edge, as on thick clear vinyl
            d = u-((k+r.uniform(.1, .9))/max(3, folds//2)+(.10-.22*v)*(1+.5*np.sin(k*2.1))*4/folds)-.012*N(7, 3); w = r.uniform(.25, .5)/max(3, folds//2); P += .62*np.clip(d/.006, 0, 1)*np.clip(1-d/w, 0, 1)*np.clip(1.2-np.abs(v-r.uniform(.3, .6))*1.5, 0, 1)
        q = np.abs(N(9, 2*folds)); C += .2*np.exp(-(q/.05)**2)*np.clip(.55-v, 0, 1)            # small creases under the hem
        h = (np.clip((hem-(Y-T))/1., 0, 1)*np.clip((Y-T)*K, 0, 1)); s.h = (h*.62)[..., None].astype(F); s.l = np.exp(-((Y-T-hem)/.55)**2)[..., None].astype(F); S = lambda q: cv2.GaussianBlur(q.astype(F), (0, 0), soft*K) if soft else q; P, C = S(P), S(C); s.P, s.C, s.v, s.u = [q.astype(F)[..., None] if q.ndim == 2 else np.broadcast_to(q, v.shape).astype(F)[..., None] for q in (P, C, v, u)]
    def __call__(s, im, t):
        y0, y1, x0, x1 = s.b; p = im[y0:y1, x0:x1]; w = F(1+.22*np.sin(t*1.7))+.18*np.sin(t*2.3+s.u*9+s.v*2); o = cv2.GaussianBlur(p, (0, 0), 1.5); o = o*F(.80)+np.array([128, 116, 104], F)*F(.20)
        o = o+np.array([1.12, 1.04, .94], F)*(s.P*24*w+s.C*62*w); o = o*(1-s.h)+np.array([46, 40, 38], F)*s.h+s.l*np.array([70, 64, 58], F); im[y0:y1, x0:x1] = p*(1-s.m)+np.clip(o, 0, 255)*s.m; return im
