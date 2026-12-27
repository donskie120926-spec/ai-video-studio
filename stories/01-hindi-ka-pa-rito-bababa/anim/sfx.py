"""Sound made in code (no downloads, no credits): rain on a tin roof, jeep engine, coin, hit. 48 kHz mono floats."""
import numpy as np
SR = 48000
def band(n, lo, hi, seed, tilt=0.):
    r = np.random.default_rng(seed); f = np.fft.rfftfreq(n, 1/SR); s = np.fft.rfft(r.normal(0, 1, n)); g = 1/(1+(lo/np.maximum(f, 1))**4)/(1+(f/hi)**4)*np.maximum(f/1000, .02)**tilt
    x = np.fft.irfft(s*g, n); return x/np.sqrt((x**2).mean())
def slow(n, seed, hz=.5): x = band(n//400+8, 0.01, 1, seed)*0; r = np.random.default_rng(seed); k = max(2, int(n/SR*hz)+3); return np.interp(np.arange(n)/n*(k-1), np.arange(k), r.uniform(-1, 1, k))
def rain(d, seed=1):
    n = int(d*SR); x = .55*band(n, 500, 7000, seed, -.35)*(1+.15*slow(n, seed+1, .7))+.35*band(n, 120, 700, seed+2)
    r = np.random.default_rng(seed+3); y = np.zeros(n+4000)                       # drops ticking on the roof
    for i in r.integers(0, n, int(d*85)):
        L = int(r.uniform(300, 1100)); f = r.uniform(900, 3600); y[i:i+L] += np.sin(6.283*f*np.arange(L)/SR)*np.exp(-np.arange(L)/L*7)*r.exponential(.9)
    x = x+y[:n]*.55; return x/np.sqrt((x**2).mean())
def engine(d, seed=5, f0=33.):
    n = int(d*SR); f = f0*(1+.035*slow(n, seed, .6)+.006*slow(n, seed+1, 9)); p = 6.283*np.cumsum(f)/SR; r = np.random.default_rng(seed)
    x = sum(np.sin(p*k+r.uniform(0, 6))*a for k, a in ((1, .5), (2, 1), (3, .55), (4, .7), (6, .35), (8, .25), (10, .13), (12, .1)))
    x = x*(1+.22*np.sin(p/2))+.5*band(n, 60, 260, seed+2)*(1+.4*np.sin(p)); return x/np.sqrt((x**2).mean())
def coin(seed=1, d=.5, bright=1.):
    t = np.arange(int(d*SR))/SR; r = np.random.default_rng(seed); return sum(np.sin(6.283*f*bright*t+r.uniform(0, 6))*a*np.exp(-t*q) for f, a, q in ((3150, .5, 14), (4870, 1, 11), (7420, .7, 15), (9630, .45, 22), (12100, .25, 30)))*np.minimum(t/.0008, 1)
def hit(d=2.2):
    t = np.arange(int(d*SR))/SR; return np.sin(6.283*(38*t+26*(1-np.exp(-t*9))/9*2))*np.exp(-t*2.1)*np.minimum(t/.012, 1)
def rustle(d=.5, seed=8): n = int(d*SR); return band(n, 900, 5200, seed)*np.sin(np.linspace(0, np.pi, n))**2*(1+.6*slow(n, seed, 22))
def add(o, x, at, g):
    i = int(at*SR); x = x[:max(0, len(o)-i)]; o[i:i+len(x)] += x*g
