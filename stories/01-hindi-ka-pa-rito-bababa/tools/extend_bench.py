import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
w=cv2.imread('c4a_al.png'); H,W=w.shape[:2]; f=w.astype(np.float32)
Y,X=np.mgrid[0:H,0:W].astype(np.float32); y1=np.arange(H)
I=lambda p: np.interp(Y[:,0],[q[1] for q in p],[q[0] for q in p])[:,None].astype(np.float32)
VX,R=460.,.382
back=I([(190,1480),(168,1540),(104,1600),(45,1690),(0,1760),(0,2720)])+16      # wall edge of the left cushion
trim=I([(348,1480),(345,1600),(320,1900),(300,2080),(250,2330),(190,2600),(165,2720)])   # floor trim under it
sx=np.maximum(VX-(X-VX)/R,back)                                                 # the left bench, mirrored about the vanishing line
m=cv2.remap(f,sx,Y,cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); m=cv2.GaussianBlur(m,(0,0),sigmaX=.1,sigmaY=.1)
c=np.clip((back+26-(VX-(X-VX)/R))/30,0,1); c=cv2.GaussianBlur(c,(0,0),4)[...,None]; mb=cv2.GaussianBlur(m,(0,0),sigmaX=6,sigmaY=9); rng=np.random.default_rng(3).normal(0,1,(H,W)).astype(np.float32); rng=cv2.GaussianBlur(rng,(0,0),sigmaX=14,sigmaY=5); rng/=rng.std(); m=m*(1-c)+(mb*(1-.16*np.clip((X-560)/130,0,1))[...,None]+rng[...,None]*1.6)*c
x0=VX+(VX-trim)*R; a=np.clip((X-x0)/7,0,1)*np.clip((Y-1478)/22,0,1)
# what stays in front: jacket (grabcut in a narrow band) + hair strands
P=[(688,1440),(688,1470),(694,1530),(700,1580),(703,1640),(694,1700),(690,1760),(688,1845),(672,1870),(667,1935),(674,1948),(660,1990),(645,2070),(640,2160),(636,2280),(630,2400),(605,2460),(570,2540),(566,2600),(568,2660),(552,2720)]
e=I(P); g=np.full((H,W),cv2.GC_BGD,np.uint8); g[X>e+12]=cv2.GC_FGD; g[abs(X-e)<=12]=cv2.GC_PR_BGD; g[(X>e)&(X<=e+12)]=cv2.GC_PR_FGD
s=np.s_[1440:2720,480:900]; gg=g[s].copy(); cv2.grabCut(w[s].copy(),gg,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK)
J=np.zeros((H,W),np.float32); J[s]=((gg==1)|(gg==3)); J=np.where((Y<1790)&(X>e+1),1,J).astype(np.float32); J=cv2.GaussianBlur(cv2.dilate(J,np.ones((3,3))),(0,0),1.1)
h=np.zeros((H,W),np.uint8)
for q,t in (([(566,1380),(572,1420),(585,1462),(610,1510),(652,1558)],11),([(600,1380),(650,1460),(700,1495),(765,1508)],14),([(650,1612),(690,1605),(740,1560),(765,1530)],13)): cv2.polylines(h,[np.int32(q)],False,255,t,cv2.LINE_AA)
h=cv2.GaussianBlur(h.astype(np.float32)/255,(0,0),2.5)
a=np.where(X>e+13,0,a); a=(a*(1-J))[...,None]; hh=np.minimum(h*1.6,1)[...,None]
n=f*(1-a)+(m*(1-hh)+np.minimum(f,m)*hh)*a
sh=np.clip(1-np.abs(X-x0+18)/46,0,1)*np.clip((Y-1560)/200,0,1)*(1-J)*(X<x0+4)*.38; n*=1-sh[...,None]   # soft shadow on the floor beside it
cv2.imwrite('c4a_ext.png',n.clip(0,255).astype(np.uint8))
k=1536/680; F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',110); t=Image.new('L',(640,300),0); d=ImageDraw.Draw(t)
for i,z in enumerate(('Luhang','Guhit')): d.text((320,80+i*140),z,font=F,fill=255,anchor='mm')
q=np.float32([[262,2180],[520,2180],[530,2335],[238,2335]]); M=cv2.getPerspectiveTransform(np.float32([[0,0],[640,0],[640,300],[0,300]]),q)
b=cv2.GaussianBlur(cv2.warpPerspective(np.array(t),M,(W,H),flags=cv2.INTER_AREA)/255.,(0,0),1.2)[...,None]*.85
n=(n*(1-b)+np.array([84,176,228.])*b*(.55+.6*(n.mean(2,keepdims=True)/110).clip(0,1))).clip(0,255).astype(np.uint8); cv2.imwrite('c4a_b.png',n)
cv2.imwrite('sheet.png',np.hstack([cv2.resize(n,(759,1344),interpolation=cv2.INTER_AREA),n[1376:2720,0:760]]))
