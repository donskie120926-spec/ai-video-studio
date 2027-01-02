import cv2,numpy as np,sys
F=np.float32; R='/home/user/ai-video-studio/stories/'; S=3.072; H,W=2720,1536
sys.path.insert(0,R+'01-hindi-ka-pa-rito-bababa/tools'); from curtains import GLASS
p=cv2.imread('plate.png').astype(F)
c=lambda q:np.array([(230+a*.69,480+b*.6889) for a,b in q],F)
src=c([(262,590),(718,590),(803,764),(198,764)])
for q in ([(346,296),(638,296),(672,404),(318,404)],[(310,426),(686,426),(726,568),(262,568)]):
    q=c(q); M=cv2.getPerspectiveTransform(src,q); t=cv2.warpPerspective(p,M,(1152,2048),flags=cv2.INTER_AREA); g=cv2.GaussianBlur(p,(0,0),14); tb=cv2.GaussianBlur(cv2.warpPerspective(p,M,(1152,2048),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE),(0,0),10)
    m=cv2.fillConvexPoly(np.zeros(p.shape[:2],np.uint8),np.int32(q),255); low=cv2.GaussianBlur(p*(m[...,None]/255.),(0,0),16)/cv2.GaussianBlur((m/255.).astype(F),(0,0),16).clip(1e-3)[...,None]
    low=low*np.array([.97,1.,1.04],F); m=cv2.GaussianBlur((m/255.).astype(F),(0,0),.8)[...,None]; p=p*(1-m)+np.clip(low*(t/tb.clip(1)).clip(.5,1.7),0,255)*m
P=cv2.resize(p.astype(F),(W,2731),interpolation=cv2.INTER_CUBIC)[5:2725].clip(0,255)
e=cv2.imread(R+'03-sino-ang-magmamaneho/frames/final/e1.png').astype(F)
# the new empty jeep is laid exactly over the old one
gr=lambda x:cv2.cvtColor(x.astype(np.uint8),cv2.COLOR_BGR2GRAY)
mk=np.zeros((H,W),np.uint8); mk[330:1000]=255; mk[:820,620:950]=0; mk[680:,480:]=0; mk[680:900,1130:]=255; mk[420:900,1130:]=255
for g in GLASS: cv2.fillPoly(mk,[np.int32(np.array(g)*W/500. if 0 else np.array(g)*K0)],0) if (K0:=W/720) else 0
A,B=gr(e),gr(P); q=cv2.goodFeaturesToTrack(A,900,.004,9,mask=mk); r,st,_=cv2.calcOpticalFlowPyrLK(A,B,q,None,winSize=(61,61),maxLevel=3); bk,s2,_=cv2.calcOpticalFlowPyrLK(B,A,r,None,winSize=(61,61),maxLevel=3)
ok=(st[:,0]>0)&(s2[:,0]>0)&(np.hypot(*(bk-q)[:,0].T)<1.5); wp,inl=cv2.findHomography(q[ok],r[ok],cv2.RANSAC,2.5); dd=(r-q)[ok][:,0]; print(len(q),ok.sum(),inl.sum(),np.median(dd,0),dd.std(0)); print(wp)
Q=cv2.warpPerspective(P,wp,(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE).clip(0,255)
cv2.imwrite('Q.png',Q)
d=np.hstack([cv2.resize(x[600:1400],(1536,800)) for x in (Q,e)]); cv2.imwrite('v.png',cv2.resize(d,None,fx=.7,fy=.7,interpolation=3))
