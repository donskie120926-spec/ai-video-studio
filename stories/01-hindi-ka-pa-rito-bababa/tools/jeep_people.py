import cv2,numpy as np,sys,os
F=np.float32; R='/home/user/ai-video-studio/stories/'; H,W=2720,1536; K=W/720; S=3.072
sys.path.insert(0,R+'01-hindi-ka-pa-rito-bababa/tools'); from curtains import GLASS
SC=dict(e1='03-sino-ang-magmamaneho',f1='04-sino-ang-kasama-ko',g1='05-ang-unang-pasahero')
Q=cv2.imread('Q.png').astype(F); yy,xx=np.mgrid[0:H,0:W].astype(F); X=np.arange(W,dtype=F)
ln=np.interp(X/K,[0,62,100,158,172,262,450,534,548,601,640,720],[389,357,341,309,294,292,292,292,301,329,350,387])*K
N=np.clip((yy-ln[None])/5+.5,0,1); g=np.zeros((H,W),np.uint8)
for q in GLASS: cv2.fillPoly(g,[np.int32(np.array(q)*K)],1)
g=cv2.dilate(g,np.ones((7,7))); N*=1-cv2.GaussianBlur(g.astype(F),(0,0),2); N=N[...,None]
seat=np.interp(X,np.array([0,8,18,35,55,125,250,440,465,482,492,499])*S,np.array([420,404,395,389,387.5,387,387,388,390,395,404,420])*S)
RG=dict(e1=[(0,172),(668,872),(1335,1535)],f1=[(0,182),(622,832),(1350,1535)],g1=[(0,92),(508,536),(842,962),(1476,1535)]); MID=dict(e1=(695,775),f1=(690,745),g1=(850,905))
def rail(im,n,hi=300):          # the whole top of the front seat, carried across behind the people
    rg=RG[n]; c0,c1=MID[n]; dy=np.arange(-26,hi,dtype=F)[:,None]; U=cv2.remap(im,np.broadcast_to(X[None],(len(dy),W)).copy(),(seat[None].astype(F)+dy).astype(F),cv2.INTER_LINEAR)
    mid=U[:,c0:c1].mean(1,keepdims=True); RED=np.median(cv2.imread('e1_old.png')[1262:1285,695:775].reshape(-1,3),0).astype(F); q=np.clip((dy-36)/20,0,1)[...,None]; mid=mid*(1-q)+RED*q; low=np.clip((dy-34)/12,0,1)[...,None]; U=U*(1-low)+mid*low
    O=U.copy()
    for (a,b),(c,d) in zip(rg,rg[1:]):
        l=U[:,max(a,b-7):b].mean(1,keepdims=True); r=U[:,c:c+7].mean(1,keepdims=True); t=np.linspace(0,1,c-b,dtype=F)[None,:,None]; O[:,b:c]=l*(1-t)+r*t
    return cv2.remap(O,xx,yy-seat[None].astype(F)+26,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
if __name__=='__main__':
    V=[]
    for n,ep in SC.items():
        p=f'{R}{ep}/frames/final/{n}.png'; bk=f'{n}_old.png'
        if not os.path.exists(bk): open(bk,'wb').write(open(p,'rb').read())
        a=cv2.imread(bk).astype(F); B=a*(1-N)+Q*N; r=rail(a,n); s=np.clip((yy-seat[None]+12)/3,0,1)[...,None]
        B=B*(1-s)+r*s; cv2.imwrite(f'B_{n}.png',B.clip(0,255).astype(np.uint8))
        m=cv2.imread(f'../ben/{n}_m.png',0).astype(F)[...,None]/255; o=B*(1-m)+a*m; cv2.imwrite(f'{n}_new.png',o.clip(0,255).astype(np.uint8)); V+=[B,o]; E1=B if n=='e1' else E1; print(n,np.abs(B-E1).max(2)[150:1400].mean(), (np.abs(B-E1).max(2)[150:1400]>12).mean())
    cv2.imwrite('v.png',np.vstack([np.hstack([cv2.resize(x[560:1500],(700,428),interpolation=3) for x in V[k::2]]) for k in (0,1)]))
