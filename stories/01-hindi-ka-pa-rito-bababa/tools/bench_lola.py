import cv2,numpy as np
H,W=2720,1536; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); w=cv2.imread('c2b_f0.png')
# a bench seen in depth looks the same when scaled about its vanishing point: the nearest cushion, scaled, is the next cushion
def grow(w,v,k,poly,n):
    v=np.float32(v); P=np.float32(poly)
    for i in range(n):
        s=cv2.remap(w,v[0]+(xx-v[0])/k,v[1]+(yy-v[1])/k,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        m=np.zeros((H,W),np.float32); cv2.fillPoly(m,[np.int32(P)],1); m=cv2.GaussianBlur(m,(0,0),3)[...,None]; w=(w*(1-m)+s*m).clip(0,255).astype(np.uint8); P=v+(P-v)*k
    return w
w=grow(w,(768,931),1.4,[(1700,1915),(1500,1918),(1385,1924),(1335,1940),(1308,1985),(1300,2040),(1292,2085),(1268,2100),(1272,2300),(1268,2395),(1262,2425),(1300,2460),(1418,2719),(1900,2900),(2400,2400)],2)
w=grow(w,(713,960),1.355,[(-300,1860),(-20,1862),(10,1880),(28,1910),(46,1990),(52,2040),(72,2052),(105,2030),(118,2395),(100,2440),(-10,2700),(-300,3000)],2)
cv2.imwrite('c2b_f.png',w); cv2.imwrite('sheet.png',np.hstack([cv2.resize(w,(886,1570),interpolation=cv2.INTER_AREA),cv2.resize(w[1150:],(1536,1570))]))
