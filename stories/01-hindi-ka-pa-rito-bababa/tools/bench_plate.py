import cv2,numpy as np
R='/home/user/ai-video-studio/stories/'; H,W=2720,1536; S=3.072
e=cv2.imread('e1_plate_src.png'); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
pl=lambda q:cv2.fillPoly(np.zeros((H,W),np.uint8),[np.int32(np.array(q)*S)],1)
K=lambda r:cv2.getStructuringElement(2,(2*r+1,2*r+1))
def cut(im,polys,box=(200,425)):
    out=np.zeros((H,W),np.float32)
    for p in polys:
        t=pl(p+[(p[-1][0],430),(p[0][0],430)]); g=np.full((H,W),cv2.GC_BGD,np.uint8); g[cv2.dilate(t,K(13))>0]=cv2.GC_PR_BGD; g[t>0]=cv2.GC_PR_FGD; g[cv2.erode(t,K(17))>0]=cv2.GC_FGD
        x,y,w,h=cv2.boundingRect(t); s=np.s_[max(0,y-60):min(H,y+h+20),max(0,x-60):x+w+60]; a=g[s].copy(); cv2.grabCut(im[s].copy(),a,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
        b=((a==1)|(a==3)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(b); b=(l==1+st[1:,4].argmax()).astype(np.uint8); b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,K(4)); c=im[s].astype(int); rim=b-cv2.erode(b,K(16)); rim[yy[s]>1075]=0; blue=((c[...,0]>c[...,2]+14)&(c.mean(2)>62)).astype(np.uint8); b=np.where((rim>0)&(cv2.dilate(blue,K(1))>0),0,b).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(b); b=(l==1+st[1:,4].argmax()).astype(np.uint8); out[s]=np.maximum(out[s],b)
    return cv2.GaussianBlur(out,(0,0),1.2)
me=[(63,389),(67,338),(84,304),(114,289),(148,289),(182,304),(200,338),(206,389)]
na=[(286,389),(288,364),(299,338),(305,287),(326,258),(360,249),(394,262),(416,291),(418,330),(407,364),(440,389)]
hole=cv2.dilate(pl(me)|pl(na),K(16)); hole[int(382*S):]=0
hole|=cv2.dilate(pl([(200,300),(213,325),(217,345),(214,362),(206,375)]),K(8))|cv2.dilate(pl([(300,290),(284,315),(279,340),(280,360),(290,375)]),K(8)); hole|=cv2.dilate(pl([(418,295),(430,318),(428,350),(414,372)])|pl([(67,335),(58,350),(57,378),(66,386)]),K(5)); hole[int(385*S):]=0
hole|=cv2.dilate(pl([(190,298),(203,304),(205,322),(192,318)])|pl([(303,262),(290,275),(288,300),(300,300)]),K(6))
inp=cv2.resize(cv2.inpaint(cv2.resize(e,(W//4,H//4),interpolation=cv2.INTER_AREA),cv2.resize(hole,(W//4,H//4),interpolation=cv2.INTER_NEAREST),5,cv2.INPAINT_TELEA),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
b0,b1=int(221*S),int(272*S); span=b1-b0; u=np.mod(xx-b0,2*span); u=np.where(u>span,2*span-u,u)+b0
fl=cv2.remap(e,u.astype(np.float32),yy,cv2.INTER_LINEAR).astype(np.float32)
lx,ly=xx/1.6,(yy-500)/1.6; q=np.abs(lx-475)/(ly+30).clip(1); st=lambda t,w=.006:np.clip((q-t)/w+.5,0,1)[...,None]
seam=lambda t,w:np.exp(-((q-t)/w)**2)[...,None]
g=np.clip((ly-150)/260,0,1)[...,None]; rr=cv2.GaussianBlur(np.random.default_rng(2).normal(0,1,(H,W)).astype(np.float32),(0,0),9); rr=(rr/rr.std())[...,None]
ref=e[int(690*1.0)+110:850,520:580].reshape(-1,3).mean(0); br=np.array([46,60,110.]); seatc=(ref*.45+br*.55)*(1-g)+br*.72*g+rr*2; seatc=seatc*(1+.55*seam(.478,.012))
under=np.array([30,26,25.])+rr*1
fill=fl*(1-.45*np.exp(-(np.clip(.31-q,0,1)/.03))[...,None]); t=st(.312); fill=fill*(1-t)+under*t; t=st(.415); fill=fill*(1-t)+np.array([62,62,62.])*t; t=st(.424); fill=fill*(1-t)+seatc*.55*t; t=st(.462); fill=fill*(1-t)+seatc*t
ft=np.clip((q-.72)/.12,0,1)[...,None]; fill=fill*(1-ft)+inp*ft; fill=cv2.GaussianBlur(fill.astype(np.float32),(0,0),1.5)
m=cv2.GaussianBlur(hole.astype(np.float32),(0,0),3)[...,None]; P=e*(1-m)+fill*m; cv2.imwrite('plate.png',P.clip(0,255).astype(np.uint8))
fM=[(66,392),(66,360),(68,340),(72,318),(80,300),(92,285),(108,277),(130,275),(155,280),(175,290),(196,300),(190,305),(198,318),(203,335),(203,350),(204,360),(200,370),(200,392)]
fE=[(272,392),(275,383),(300,365),(318,360),(316,348),(305,340),(301,320),(300,310),(294,299),(293,285),(289,276),(300,262),(305,248),(320,240),(345,228),(372,225),(385,235),(400,240),(410,255),(419,266),(414,275),(418,290),(414,300),(413,322),(405,345),(398,348),(395,360),(415,365),(435,385),(445,392)]
gM=[(30,392),(31,370),(35,340),(40,320),(52,298),(68,284),(90,276),(110,274),(135,280),(150,293),(160,310),(172,317),(165,320),(169,340),(168,355),(170,365),(163,375),(163,392)]
gK=[(172,420),(173,410),(178,395),(190,380),(198,374),(225,374),(245,380),(258,390),(270,400),(274,425)]
gE=[(313,392),(318,384),(340,372),(362,361),(360,350),(350,340),(345,325),(345,313),(337,305),(338,292),(332,281),(342,268),(355,252),(375,243),(400,233),(415,230),(428,240),(440,246),(452,258),(463,270),(458,280),(463,290),(457,300),(456,325),(448,345),(441,350),(440,360),(458,365),(475,385),(490,392)]
nM=[(56,400),(60,380),(63,360),(66,345),(72,325),(82,310),(90,298),(105,288),(125,281),(140,278.5),(160,281.5),(180,291),(196,301),(210,306),(212,318),(216,330),(218,345),(214,352),(216,362),(222,372),(214,378),(213,400)]
nN=[(278,400),(296,388),(287,374),(285,362),(289,353),(284,335),(285,322),(287,312),(288,300),(293,285),(302,270),(315,258),(335,248),(354,244),(375,247),(395,258),(408,270),(418,287),(422,305),(424,325),(423,340),(414,356),(409,372),(402,387),(412,391),(428,402)]
X=np.arange(W); seat=np.interp(X,np.array([0,8,18,35,55,125,250,440,465,482,492,499])*S,np.array([420,404,395,389,387.5,387,387,388,390,395,404,420])*S); edge=np.interp(X,[0,768,1535],[2005,1975,2000])
E1=e.astype(np.float32)
for nme,d,sg in (('e1','',[nM,nN]),('f1','04-sino-ang-kasama-ko',[fM,fE]),('g1','05-ang-unang-pasahero',[gM,gK,gE])):
    a=cv2.imread(f'../oldfinal/{nme}.png'); m=np.maximum(cut(a,sg),np.clip((yy-seat[None]-(6 if nme=='e1' else 0))/5+.5,0,1)); cv2.imwrite(nme+'_m.png',(m*255).astype(np.uint8)); m=m[...,None]
    o=P*(1-m)+a*m; b=np.clip((yy-edge[None])/10,0,1)[...,None]; o=o*(1-b)+E1*b; cv2.imwrite(nme+'_f.png',o.clip(0,255).astype(np.uint8))
cv2.imwrite('sheet.png',np.hstack([cv2.resize(cv2.imread(q+'.png')[500:1650],(960,719),interpolation=cv2.INTER_AREA) for q in ('e1_f','f1_f')]))
