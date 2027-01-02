import cv2,numpy as np
R='/home/user/ai-video-studio/stories/'; G=lambda m,s:cv2.GaussianBlur(m.astype(np.float32),(0,0),s)[...,None]
H,W=2720,1536; rng=np.random.default_rng(1)
# c2b: the one-bag Lola from the film's picture
a=cv2.imread(R+'01-hindi-ka-pa-rito-bababa/frames/final/c2b.png').astype(np.float32); w=cv2.imread('c2b_al.png').astype(np.float32)
m=np.zeros((H,W)); m[700:1490,560:900]=1; m=G(m,16); cv2.imwrite('c2b_f.png',w*(1-m)+a*m)
# c6a: no steel end frames on the far benches
w=cv2.imread('c6a_al.png').astype(np.float32); f=w.copy(); m=np.zeros((H,W),np.uint8)
for p in ([(440,1036),(610,1036),(645,1060),(645,1292),(630,1284),(545,1284),(536,1150),(533,1078),(455,1092),(446,1066)],[(1050,1036),(950,1036),(912,1070),(908,1292),(930,1286),(1040,1292),(1046,1200),(1058,1092),(1064,1080),(1052,1050)]): cv2.fillPoly(m,[np.int32(p)],255)
c=np.stack([cv2.GaussianBlur(w[:,x:x+w0].mean(1),(1,0),0) if 0 else w[:,x:x+w0].mean(1) for x,w0 in ((655,22),(880,14))]) ; c[:,1235:]=c[:,1205:1235].mean(1,keepdims=True); c=np.stack([cv2.GaussianBlur(k,(1,61),0) for k in c])
X=np.arange(W)[None,:,None]; fill=np.where(X<770,c[0][:,None],c[1][:,None])+rng.normal(0,1.6,(H,W,1))
m=G(m/255.,2.2); cv2.imwrite('c6a_f.png',f*(1-m)+fill*m)
# c5b: the front passenger seat faces forward: its plain back goes down over the cushion
w=cv2.imread('c5b_al.png').astype(np.float32); n=w.copy()
L=w[2230:2640,1005:1030].mean((1,2)); n[2215:2620,1028:1075]=w[2215:2620,985:1032][:,::-1]
y=np.arange(2150,2585); src=np.clip(1800+(y-2150),0,2149); lay=w[src][:,np.clip(np.arange(W)+16,0,W-1)]; e=1078
al=np.zeros((H,W)); al[2178:2570,e-12:]=1
k=34; cv2.circle(al,(e-12+k,2570-k),k,1,-1); yy,xx=np.mgrid[0:H,0:W]; al[(xx<e-12+k)&(yy>2570-k)&((xx-(e-12+k))**2+(yy-(2570-k))**2>k*k)]=0
al=G(al,1.4)*np.clip((yy-2178)/40,0,1)[...,None]; full=n.copy(); full[2150:2585]=lay*(1-.28*np.clip((y-2380)/200,0,1))[:,None,None]
ed=G(((yy>2560)&(yy<2572)&(xx>e+10)).astype(float),2); full=full*(1-.6*ed); n=n*(1-al)+full*al; cv2.imwrite('c5b_f.png',n)
for q in ('c1a','d3','e1'): cv2.imwrite(q+'_f.png',cv2.imread(q+'_al.png'))
T=[cv2.imread(q+'_f.png') for q in ('c2b','c6a','c5b')]
cv2.imwrite('sheet.png',np.hstack([cv2.resize(t,(640,1133),interpolation=cv2.INTER_AREA) for t in T]))
