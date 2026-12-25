"""Znaky 18 typů (Milanův obrázek z Gemini) -> pixely hry. assets/typy.png: řádek 0 = 15×15 do štítků (bez zlatého kraje, ať jde znak poznat), řádek 1 = 26×26. Pořadí NLFWEIGASHDPKMBCOT."""
import cv2, numpy as np, sys
from mice68 import stred,km,ul,dopix,zivs
I=cv2.cvtColor(cv2.imread('src/gem_predlohy/typy71.jpg'),cv2.COLOR_BGR2RGB).astype(np.float32); d=np.abs(I-np.array([255,0,255],np.float32)).sum(2); a=np.clip((d-110)/90,0,1)
e=cv2.erode(a,np.ones((5,5),np.uint8)); kr=(a>0)&(e<1); m=np.minimum(I[...,0],I[...,2])-I[...,1]; sp=np.where(kr,np.clip(m,0,None)*.8,0); I[...,0]-=sp; I[...,2]-=sp
n,L,st,ce=cv2.connectedComponentsWithStats((a>.5).astype(np.uint8)); B=sorted([s for s in st[1:] if s[4]>9000],key=lambda s:(round((s[1]-72)/216),s[0])); assert len(B)==18
I0=cv2.cvtColor(cv2.imread('src/gem_predlohy/typy71.jpg'),cv2.COLOR_BGR2RGB).astype(np.float32); yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]
for x,y,w,h,_ in B: q=np.hypot(xx-x-w/2+.5,yy-y-h/2+.5)<min(w,h)/2-5; I[q]=I0[q]; a[q]=1   # uvnitř mince nic neodečítat, jed je sám skoro růžový
T='NLFWEIGASHDPKMBCOT'; V=[(15,.80,14),(26,1,20)]; W=26; O=np.zeros((sum(v[0] for v in V)+2,18*W,4),np.uint8)
def disk(N): y,x=np.mgrid[:N,:N]; return np.hypot(x-(N-1)/2,y-(N-1)/2)<=N/2-.18
for i,(x,y,w,h,_) in enumerate(B):
    c=np.dstack([I,a]); Y=0; cx,cy=x+w/2,y+h/2
    for N,k,nb in V:
        R=min(w,h)*k; C,al=stred(c,0,cx,cy,(N-(0 if k<1 else 1))/R,N); al=al&disk(N) if k<1 else al
        if k<1: C=zivs(C,1.2,1.35)
        P=C[al]; pal=km(P,nb); lum=pal@np.array([.3,.59,.11],np.float32); tm=pal[lum.argmin()]*.55+np.array([10,8,18]); O[Y:Y+N,i*W:i*W+N]=dopix(C,al,pal,tm); Y+=N+2
ul(sys.argv[1]+'/assets/typy.png',O); print(O.shape)
