import cv2,numpy as np
H,W=2720,1536; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); w=cv2.imread('e1_f0.png')
def M(p,s=2): m=np.zeros((H,W),np.float32); cv2.fillPoly(m,[np.int32(p)],1); return cv2.GaussianBlur(m,(0,0),s)[...,None]
def R(mx,my): return cv2.remap(w,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
o=w.astype(np.float32)
# top edge of the front seat: nothing below it changes
top=np.interp(np.arange(W),[0,20,50,100,180,1290,1420,1470,1500,1535],[1226,1206,1194,1186,1182,1172,1176,1190,1206,1236])[None]; keep=np.clip((top-yy)/4,0,1)[...,None]
# cushion tops carried to the front seat
sy=np.where(yy>1122,1122-(yy-1122)*.55,yy)
cl=775-.987*(sy-430)*1.0; cr=766+.94*(sy-429)
m=M([(92,1124),(182,1128),(182,1240),(-20,1240)]); o=o*(1-m*keep)+R(np.clip(xx,cl+14,188),sy)*(1-.25*np.clip((yy-1130)/60,0,1))[...,None]*m*keep
m=M([(1418,1120),(1284,1118),(1284,1240),(1540,1240)]); o=o*(1-m*keep)+R(np.clip(xx,1290,cr-14),sy)*(1-.25*np.clip((yy-1130)/60,0,1))[...,None]*m*keep
# backrests: the last panel scaled about the vanishing point is the next one
for v,k,p in (((775,430),1.18,[(-20,842),(22,842),(50,868),(62,980),(78,1100),(86,1130),(20,1196),(-20,1240)]),((766,429),1.185,[(1470,832),(1560,836),(1560,1260),(1490,1196),(1424,1130),(1438,1000),(1452,890),(1458,860)])):
    m=M(p); o=o*(1-m*keep)+R(v[0]+(xx-v[0])/k,v[1]+(yy-v[1])/k)*m*keep
cv2.imwrite('e1_f.png',o.clip(0,255).astype(np.uint8))
