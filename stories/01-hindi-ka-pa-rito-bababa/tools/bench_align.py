"""Moves the people of a new picture onto their place in the old one (a few pixels, fading out around them), then puts the old sharp faces back."""
import cv2,numpy as np
K=1536/720; H,W=2720,1536; Y,X=np.mgrid[0:H,0:W].astype(np.float32)
o=cv2.SIFT_create(6000,contrastThreshold=.012)
def fit(a,b,bx,e=300,th=4):
    x0,y0,x1,y1=[int(v*K) for v in bx]; m=np.zeros((H,W),np.uint8); m[y0:y1,x0:x1]=255; m2=np.zeros_like(m); m2[max(0,y0-e):y1+e,max(0,x0-e):x1+e]=255
    ka,da=o.detectAndCompute(a,m); kb,db=o.detectAndCompute(b,m2); g=[p for p,q in cv2.BFMatcher().knnMatch(da,db,k=2) if p.distance<.8*q.distance]
    M,i=cv2.estimateAffinePartial2D(np.float32([ka[j.queryIdx].pt for j in g]),np.float32([kb[j.trainIdx].pt for j in g]),ransacReprojThreshold=th); return M
def soft(p,f,er=0):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(np.array(p)*K)],1); d=cv2.distanceTransform(1-m,cv2.DIST_L2,5)/K; q=np.clip(1-d/f,0,1); return (q*q*(3-2*q)).astype(np.float32)
def warp(b,Ms,ws):
    dx=np.zeros((H,W),np.float32); dy=dx.copy()
    for M,w in zip(Ms,ws): dx+=w*(M[0,0]*X+M[0,1]*Y+M[0,2]-X); dy+=w*(M[1,0]*X+M[1,1]*Y+M[1,2]-Y)
    return cv2.remap(b,X+dx.astype(np.float32),Y+dy.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
