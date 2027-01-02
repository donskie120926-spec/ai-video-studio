import cv2,numpy as np,glob
from PIL import Image,ImageDraw,ImageFont
R='/home/user/ai-video-studio/stories/'; W,H=1536,2720; S=3.072
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',110)
def text(n,q,c=(84,176,228.),o=.88):
    t=Image.new('L',(900,170),0); ImageDraw.Draw(t).text((450,85),'Luhang Guhit',font=F,fill=255,anchor='mm')
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[900,0],[900,170],[0,170]]),np.float32(q)); b=cv2.GaussianBlur(cv2.warpPerspective(np.array(t),M,(W,H),flags=cv2.INTER_AREA)/255.,(0,0),1)[...,None]*o
    n=n.astype(np.float32); return n*(1-b)+np.array(c)*b*(.6+.5*(n.mean(2,keepdims=True)/110).clip(0,1))
def board(n,f,x0,y0,x1,y1):
    a=cv2.imread(R+f); m=np.zeros((H,W),np.float32); cv2.fillPoly(m,[np.int32(np.array([x0,y0[0],x1,y1[0],x1,y1[1],x0,y0[1]]).reshape(4,2)*S)],1); m=cv2.GaussianBlur(m,(0,0),1.5)[...,None]; return n*(1-m)+a*m
I={q:cv2.imread(q+'_f.png') for q in ('c1a','c2b','c5b','c6a','d3','e1','f1','g1')}
I['c1a']=board(I['c1a'],'01-hindi-ka-pa-rito-bababa/frames/final/c1a.png',73,(133,166),292,(120,156))
I['c5b']=board(I['c5b'],'01-hindi-ka-pa-rito-bababa/frames/final/c5b.png',91,(78,127),361,(71,117))
I['c2b']=text(I['c2b'],[(455,1960),(1060,1960),(1085,2075),(430,2075)])
I['c6a']=text(I['c6a'],[(480,160),(1000,160),(1000,255),(480,255)],(38,62,92.),1)
I['d3']=text(I['d3'],[(150,2492),(620,2402),(620,2490),(150,2582)])
for q in ('e1','f1','g1'): I[q]=text(I[q],[(430,2370),(1106,2370),(1106,2500),(430,2500)])
D=dict(c1a='01',c2b='01',c5b='01',c6a='01',d3='02',e1='03',f1='04',g1='05'); V=dict(c1a=4,c2b=2,c5b=4,c6a=2)
N=dict(c1a='Ang barya',c2b='Pagbaba ni Lola',c5b='Paglingon ni Tatay',c6a='Hawak-kamay',d3='Si Nanay at Mia',e1='Nanay ang driver',f1='Elias ang driver',g1='Si Elias at ang bata')
f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',34); T=[]
for q,n in I.items():
    n=np.clip(n,0,255).astype(np.uint8); cv2.imwrite(q+'_b.png',n); d=glob.glob(R+D[q]+'-*')[0]; cv2.imwrite(f'{d}/frames/{q}_v{V.get(q,2)}.png',cv2.imread(q+'_f.png'))
    p=Image.fromarray(cv2.resize(n,(620,1098),interpolation=cv2.INTER_AREA)[...,::-1]); c=Image.new('RGB',(620,1158),(20,20,24)); c.paste(p,(0,60)); ImageDraw.Draw(c).text((310,30),N[q],font=f2,fill=(255,215,70),anchor='mm'); T.append(np.pad(np.array(c)[...,::-1],((6,6),(6,6),(0,0))))
cv2.imwrite('bagong_upuan_8_eksena.png',np.vstack([np.hstack(T[:4]),np.hstack(T[4:])]))
